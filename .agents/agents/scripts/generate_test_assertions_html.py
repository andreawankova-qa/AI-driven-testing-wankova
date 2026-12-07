#!/usr/bin/env python3
"""
QA Dashboard & Test Assertions Tracker Generator
=================================================
Deterministický AST analyzátor a generátor dynamického HTML přehledu
(docs/test_assertions_dashboard.html) s auto-refreshem po 10 sekundách.

Generované sekce:
- Hlavička (vždy): datum/čas aktualizace, poslední záznam z docs/run.log, auto-refresh 10 s
- Kvalita testů (jádro): testy, kategorie assertů, prázdné/zbytečné asserty, tvrdá čekání,
  lokátory přímo v testech mimo POM, odolné vs. křehké lokátory — vše se soubor:řádek
- Pokrytí (jádro): User Stories (plně / částečně / chybí test / mimo rozsah), poměr
  pozitivních/negativních testů, kritické byznysové scénáře, konkrétní testy u každé US
- Běh (rozšíření): výsledek posledního běhu (reports/html/report.html) + flaky detekce
- Chyby (rozšíření): chyby z docs/JIRA_BUG_REPORTS.md + produkční úniky (docs/production_bugs.json)
- Projekt (rozšíření): tech stack, testovací soubory, poslední commit, necommitnuté změny, dokumentace
- Agentická vrstva (rozšíření): hooky, skilly, sub-agenti a co který hlídá
"""

from __future__ import annotations

import argparse
import ast
import html
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

# Konstanty a regexy
RE_CANONICAL_TC = re.compile(r"\bTC-(?P<num>\d{2})-(?P<mod>[A-Z]{3,4})\b", re.IGNORECASE)
RE_FUNC_TC = re.compile(r"\btest_tc(?P<num>\d{2})_(?P<mod>[a-z]{3,4})_", re.IGNORECASE)
RE_LEGACY_TC = re.compile(r"\bTC0?(?P<num>\d{1,2})\b", re.IGNORECASE)

RESILIENT_LOCATOR_METHODS = {
    "get_by_test_id",
    "get_by_role",
    "get_by_label",
    "get_by_text",
    "get_by_placeholder",
    "get_by_alt_text",
    "get_by_title",
}

FRAGILE_INDEX_ATTRS = {"first", "last"}
FRAGILE_INDEX_METHODS = {"nth"}

MODULE_NAMES = {
    "AUTH": "Autentizace a správa sezení",
    "CRS": "Katalog kurzů a detail",
    "ENR": "Zápis na kurz a Moje kurzy",
    "LEC": "Lektorská správa kurzů",
    "NAV": "Navigace a integrace stránek",
    "PRF": "Uživatelský profil a nástěnka",
    "SEC": "Bezpečnost a autorizace (RBAC)",
    "OTHER": "Ostatní",
}

NEGATIVE_KEYWORDS = (
    "neplatn",
    "chybn",
    "chyb",
    "selh",
    "blok",
    "zamítn",
    "zamitn",
    "nepřihlášen",
    "neprihlasen",
    "neautoriz",
    "neexist",
    "prázdn",
    "prazdn",
    "duplicit",
    "404",
    "403",
    "401",
    "422",
    "500",
    "invalid",
    "error",
    "fail",
    "deny",
    "denied",
    "unauth",
    "empty",
    "missing",
    "negativ",
    "wrong",
    "expired",
    "blocked",
    "forbidden",
    "overflow",
    "limit",
    "max",
    "min",
    "boundary",
)


def rel_path(path: Path, root: Path) -> str:
    """Vrátí relativní POSIX cestu vůči kořeni projektu."""
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except Exception:
        return path.as_posix()


def safe_unparse(node: ast.AST) -> str:
    """Převede AST uzel zpět na krátký čitelný řetězec."""
    try:
        text = ast.unparse(node)
    except Exception:
        text = "..."
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) > 140:
        return text[:137] + "..."
    return text


def classify_assertion(expr_text: str, kind: str, matcher: str = "") -> str:
    """Zařadí assert do srozumitelné kategorie."""
    low = expr_text.lower()
    m_low = matcher.lower()

    if m_low in ("to_have_url", "to_have_title") or ".url" in low or "current_url" in low:
        return "Navigace / Routing"
    if m_low in ("to_have_text", "to_contain_text", "to_have_value") or "text_content" in low or "inner_text" in low:
        return "Text na stránce"
    if m_low in (
        "to_be_visible",
        "to_be_hidden",
        "not_to_be_visible",
        "to_be_enabled",
        "to_be_disabled",
        "to_be_checked",
        "not_to_be_checked",
        "to_be_editable",
        "to_be_attached",
        "not_to_be_attached",
        "to_have_attribute",
        "to_have_class",
        "to_have_css",
        "to_be_focused",
    ):
        if any(k in low for k in ("logout", "login", "auth", "token", "session", "cookie", "user_menu")):
            return "Byznysové pravidlo / Session"
        return "Viditelnost / UI stav"
    if (
        m_low in ("to_have_count", "to_be_ok")
        or any(
            k in low
            for k in (
                "status",
                "response",
                "count",
                "len(",
                "price",
                "capacity",
                "ico",
                "email",
                "role",
                "course",
                "enroll",
                "logout",
                "session",
                "cookie",
            )
        )
    ):
        return "Byznysové pravidlo / Data & API"
    if kind == "python_assert":
        return "Byznysové pravidlo / Data & API"
    return "Ostatní ověření"


def is_redundant_python_assert(node: ast.Assert) -> str | None:
    """Detekuje zbytečné / prázdné Python asserty (assert True, assert x == x, apod.)."""
    test = node.test
    if isinstance(test, ast.Constant):
        if test.value is True:
            return "Triviální `assert True` nic neověřuje"
        if isinstance(test.value, (str, int, float)) and bool(test.value):
            return f"Konstantní pravdivý výraz `assert {test.value!r}` nic neověřuje"
    if isinstance(test, ast.Compare) and len(test.ops) == 1 and len(test.comparators) == 1:
        op = test.ops[0]
        if isinstance(op, (ast.Eq, ast.Is, ast.In, ast.LtE, ast.GtE)):
            left_s = safe_unparse(test.left)
            right_s = safe_unparse(test.comparators[0])
            if left_s == right_s:
                return f"Porovnání hodnoty se sebou samou (`{left_s}`)"
    return None


def get_expect_matcher(call_node: ast.Call) -> tuple[bool, str, bool]:
    """Zjistí, zda AST Call je Playwright `expect(...).<matcher>(...)` a zda jde o prázdný textový matcher."""
    if not isinstance(call_node.func, ast.Attribute):
        return False, "", False

    matcher = call_node.func.attr
    cur: ast.AST = call_node.func.value
    negated = False

    # Ošetření expect(loc).not_to_be_visible() i expect(loc).not_.to_be_visible()
    if isinstance(cur, ast.Attribute) and cur.attr == "not_":
        negated = True
        cur = cur.value

    if isinstance(cur, ast.Call):
        fn = cur.func
        is_expect = (isinstance(fn, ast.Name) and fn.id == "expect") or (
            isinstance(fn, ast.Attribute) and fn.attr == "expect"
        )
        if is_expect:
            full_matcher = f"not_{matcher}" if negated and not matcher.startswith("not_") else matcher
            is_empty_text = False
            if matcher in ("to_contain_text", "to_have_text", "to_have_value") and call_node.args:
                arg0 = call_node.args[0]
                if isinstance(arg0, ast.Constant) and isinstance(arg0.value, str) and arg0.value.strip() == "":
                    is_empty_text = True
            return True, full_matcher, is_empty_text

    return False, "", False


def classify_css_locator(selector: str) -> tuple[str, str]:
    """Klasifikuje řetězcový selektor v .locator(...) na odolný / střední / křehký."""
    s = selector.strip()
    if s.startswith("xpath=") or s.startswith("//") or s.startswith("(//"):
        return "fragile", "XPath selektor"
    if "data-testid" in s or "data-test-id" in s or "data-cy" in s:
        return "medium", "CSS atribut data-testid (vhodnější get_by_test_id)"
    if any(tok in s for tok in (":nth-child", ":nth-of-type", " >> ", ">")):
        return "fragile", "Vnořený / poziční CSS selektor"
    # Dlouhý CSS selektor (více než 2 části oddělené mezerou nebo 3+ třídy)
    parts = [p for p in re.split(r"\s+", s) if p]
    if len(parts) >= 3 or s.count(".") >= 3 or len(s) > 45:
        return "fragile", "Dlouhý křehký CSS selektor"
    if s.startswith("#") or s.startswith("[name=") or s.startswith("[type=") or s.startswith("[aria-"):
        return "medium", "Atributový / ID CSS selektor"
    return "medium", "Krátký CSS selektor"


def analyze_python_locators(py_file: Path, root: Path, is_test_file: bool) -> dict[str, Any]:
    """Analyzuje lokátory a tvrdá čekání v daném Python souboru pomocí AST."""
    rel = rel_path(py_file, root)
    result = {
        "locators": [],
        "direct_test_locators": [],
        "hard_waits": [],
    }
    try:
        source = py_file.read_text(encoding="utf-8")
        tree = ast.parse(source)
    except Exception:
        return result

    def visit(node: ast.AST, scope: str) -> None:
        if isinstance(node, ast.ClassDef):
            next_scope = f"{scope}.{node.name}" if scope else node.name
            for child in ast.iter_child_nodes(node):
                visit(child, next_scope)
            return
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            next_scope = f"{scope}.{node.name}" if scope else node.name
            for child in ast.iter_child_nodes(node):
                visit(child, next_scope)
            return

        current_scope = scope or "(úroveň modulu)"

        # 1. Tvrdá čekání: time.sleep(...) nebo *.wait_for_timeout(...)
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Attribute):
                attr = node.func.attr
                target_expr = safe_unparse(node.func.value)
                if attr == "sleep" and ("time" in target_expr or target_expr == "asyncio"):
                    result["hard_waits"].append(
                        {
                            "file": rel,
                            "line": node.lineno,
                            "test_name": current_scope,
                            "code": safe_unparse(node),
                            "kind": "time.sleep",
                        }
                    )
                elif attr == "wait_for_timeout":
                    result["hard_waits"].append(
                        {
                            "file": rel,
                            "line": node.lineno,
                            "test_name": current_scope,
                            "code": safe_unparse(node),
                            "kind": "wait_for_timeout",
                        }
                    )

                # 2. Lokátory: get_by_*
                if attr in RESILIENT_LOCATOR_METHODS:
                    loc_entry = {
                        "file": rel,
                        "line": node.lineno,
                        "test_name": current_scope,
                        "method": attr,
                        "tier": "resilient",
                        "reason": f"Odolný Playwright lokátor ({attr})",
                        "code": safe_unparse(node),
                    }
                    result["locators"].append(loc_entry)
                    if is_test_file:
                        result["direct_test_locators"].append(loc_entry)

                # 3. Lokátory: .locator(...), .query_selector(...), .query_selector_all(...)
                elif attr in ("locator", "query_selector", "query_selector_all"):
                    sel_str = ""
                    if node.args and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str):
                        sel_str = node.args[0].value
                    tier, reason = classify_css_locator(sel_str) if sel_str else ("medium", f"Dynamický {attr}(...)")
                    if attr in ("query_selector", "query_selector_all"):
                        tier = "fragile"
                        reason = f"Zastaralé {attr} bez auto-waitingu"
                    loc_entry = {
                        "file": rel,
                        "line": node.lineno,
                        "test_name": current_scope,
                        "method": attr,
                        "tier": tier,
                        "reason": reason,
                        "code": safe_unparse(node),
                    }
                    result["locators"].append(loc_entry)
                    if is_test_file:
                        result["direct_test_locators"].append(loc_entry)

                # 4. Poziční index .nth(...)
                elif attr in FRAGILE_INDEX_METHODS:
                    loc_entry = {
                        "file": rel,
                        "line": node.lineno,
                        "test_name": current_scope,
                        "method": ".nth()",
                        "tier": "fragile",
                        "reason": "Poziční index .nth() je křehký vůči změně pořadí prvků",
                        "code": safe_unparse(node),
                    }
                    result["locators"].append(loc_entry)
                    if is_test_file:
                        result["direct_test_locators"].append(loc_entry)

        # 5. Poziční atributy .first / .last na lokátorech
        if isinstance(node, ast.Attribute) and node.attr in FRAGILE_INDEX_ATTRS:
            val_str = safe_unparse(node.value)
            if any(
                k in val_str
                for k in ("locator", "get_by_", "page.", "_page.", "cards", "items", "rows", "links", "buttons")
            ):
                loc_entry = {
                    "file": rel,
                    "line": node.lineno,
                    "test_name": current_scope,
                    "method": f".{node.attr}",
                    "tier": "fragile",
                    "reason": f"Poziční selektor .{node.attr} je křehký",
                    "code": safe_unparse(node),
                }
                result["locators"].append(loc_entry)
                if is_test_file:
                    result["direct_test_locators"].append(loc_entry)

        for child in ast.iter_child_nodes(node):
            visit(child, scope)

    visit(tree, "")
    return result


def analyze_tests_and_quality(root: Path) -> dict[str, Any]:
    """Provede kompletní AST analýzu všech testů v tests/ a lokátorů v pages/ a tests/."""
    tests_dir = root / "tests"
    pages_dir = root / "pages"

    tests_list: list[dict[str, Any]] = []
    all_assertions: list[dict[str, Any]] = []
    empty_or_useless_assertions: list[dict[str, Any]] = []
    tests_without_assertions: list[dict[str, Any]] = []
    hard_waits: list[dict[str, Any]] = []
    direct_test_locators: list[dict[str, Any]] = []
    all_locators: list[dict[str, Any]] = []
    test_files_summary: list[dict[str, Any]] = []

    if tests_dir.exists():
        for py_file in sorted(tests_dir.rglob("test_*.py")):
            rel = rel_path(py_file, root)
            loc_info = analyze_python_locators(py_file, root, is_test_file=True)
            hard_waits.extend(loc_info["hard_waits"])
            direct_test_locators.extend(loc_info["direct_test_locators"])
            all_locators.extend(loc_info["locators"])

            try:
                source = py_file.read_text(encoding="utf-8")
                tree = ast.parse(source)
            except Exception:
                continue

            file_test_count = 0
            file_assert_count = 0

            for node in ast.walk(tree):
                if not isinstance(node, ast.FunctionDef) or not node.name.startswith("test_"):
                    continue

                file_test_count += 1
                doc = ast.get_docstring(node) or ""
                first_doc_line = doc.splitlines()[0].strip() if doc else ""

                # Extrakce kanonického TC ID
                tc_id = ""
                module_code = "OTHER"
                m_can = RE_CANONICAL_TC.search(doc) or RE_CANONICAL_TC.search(node.name)
                if m_can:
                    tc_id = f"TC-{m_can.group('num')}-{m_can.group('mod').upper()}"
                    module_code = m_can.group("mod").upper()
                else:
                    m_fn = RE_FUNC_TC.search(node.name)
                    if m_fn:
                        tc_id = f"TC-{m_fn.group('num')}-{m_fn.group('mod').upper()}"
                        module_code = m_fn.group("mod").upper()
                    else:
                        m_leg = RE_LEGACY_TC.search(doc)
                        if m_leg:
                            tc_id = f"TC-{int(m_leg.group('num')):02d}"
                        # Zkusit odvodit modul z nadřazené složky
                        parent_dir = py_file.parent.name.lower()
                        dir_map = {
                            "auth": "AUTH",
                            "courses": "CRS",
                            "enrollment": "ENR",
                            "lecturer": "LEC",
                            "navigation": "NAV",
                            "profile": "PRF",
                            "security": "SEC",
                        }
                        module_code = dir_map.get(parent_dir, "OTHER")

                # Markery a xfail
                markers: list[str] = []
                is_xfail = False
                xfail_reason = ""
                is_parametrized = False
                for dec in node.decorator_list:
                    if isinstance(dec, ast.Attribute) and dec.attr:
                        markers.append(dec.attr)
                        if dec.attr == "xfail":
                            is_xfail = True
                    elif isinstance(dec, ast.Call):
                        fn_name = ""
                        if isinstance(dec.func, ast.Attribute):
                            fn_name = dec.func.attr
                        elif isinstance(dec.func, ast.Name):
                            fn_name = dec.func.id
                        if fn_name:
                            markers.append(fn_name)
                        if fn_name == "parametrize":
                            is_parametrized = True
                        if fn_name == "xfail":
                            is_xfail = True
                            for kw in dec.keywords:
                                if kw.arg == "reason" and isinstance(kw.value, ast.Constant):
                                    xfail_reason = str(kw.value.value)

                # Extrakce assertů uvnitř této testovací funkce
                test_assertions: list[dict[str, Any]] = []
                for sub in ast.walk(node):
                    if isinstance(sub, ast.Call):
                        is_exp, matcher, is_empty_text = get_expect_matcher(sub)
                        if is_exp:
                            code_str = safe_unparse(sub)
                            cat = classify_assertion(code_str, "expect", matcher)
                            a_item = {
                                "file": rel,
                                "line": sub.lineno,
                                "test_name": node.name,
                                "tc_id": tc_id or node.name,
                                "kind": "expect",
                                "matcher": matcher,
                                "category": cat,
                                "code": code_str,
                            }
                            test_assertions.append(a_item)
                            all_assertions.append(a_item)
                            if is_empty_text:
                                empty_or_useless_assertions.append(
                                    {
                                        "file": rel,
                                        "line": sub.lineno,
                                        "test_name": node.name,
                                        "code": code_str,
                                        "reason": f"Prázdný textový matcher `.{matcher}('')` nic neověřuje",
                                    }
                                )
                    elif isinstance(sub, ast.Assert):
                        code_str = safe_unparse(sub)
                        cat = classify_assertion(code_str, "python_assert")
                        a_item = {
                            "file": rel,
                            "line": sub.lineno,
                            "test_name": node.name,
                            "tc_id": tc_id or node.name,
                            "kind": "python_assert",
                            "matcher": "assert",
                            "category": cat,
                            "code": code_str,
                        }
                        test_assertions.append(a_item)
                        all_assertions.append(a_item)
                        redundant_reason = is_redundant_python_assert(sub)
                        if redundant_reason:
                            empty_or_useless_assertions.append(
                                {
                                    "file": rel,
                                    "line": sub.lineno,
                                    "test_name": node.name,
                                    "code": code_str,
                                    "reason": redundant_reason,
                                }
                            )

                test_assertions.sort(key=lambda x: x["line"])
                file_assert_count += len(test_assertions)

                if not test_assertions:
                    tests_without_assertions.append(
                        {
                            "file": rel,
                            "line": node.lineno,
                            "test_name": node.name,
                            "tc_id": tc_id or "—",
                            "reason": "Testovací funkce neobsahuje žádný `expect(...)` ani `assert`",
                        }
                    )

                # Pozitivní vs. negativní klasifikace
                combined_text = f"{node.name} {first_doc_line}".lower()
                is_negative = any(kw in combined_text for kw in NEGATIVE_KEYWORDS)

                tests_list.append(
                    {
                        "tc_id": tc_id or "—",
                        "name": node.name,
                        "file": rel,
                        "line": node.lineno,
                        "module": module_code,
                        "module_name": MODULE_NAMES.get(module_code, module_code),
                        "doc": first_doc_line,
                        "markers": sorted(set(markers)),
                        "is_smoke": "smoke" in markers,
                        "is_regression": "regression" in markers,
                        "is_xfail": is_xfail,
                        "xfail_reason": xfail_reason,
                        "is_parametrized": is_parametrized,
                        "polarity": "negative" if is_negative else "positive",
                        "assertions": test_assertions,
                        "assertion_count": len(test_assertions),
                    }
                )

            test_files_summary.append(
                {
                    "file": rel,
                    "test_count": file_test_count,
                    "assertion_count": file_assert_count,
                }
            )

    # Analýza lokátorů v pages/ (POM vrstva)
    if pages_dir.exists():
        for py_file in sorted(pages_dir.rglob("*.py")):
            if py_file.name == "__init__.py":
                continue
            loc_info = analyze_python_locators(py_file, root, is_test_file=False)
            hard_waits.extend(loc_info["hard_waits"])
            all_locators.extend(loc_info["locators"])

    # Agregace kategorií assertů
    assertion_categories: dict[str, int] = {}
    for a in all_assertions:
        cat = a["category"]
        assertion_categories[cat] = assertion_categories.get(cat, 0) + 1

    # Agregace typů lokátorů
    locator_tiers = {"resilient": 0, "medium": 0, "fragile": 0}
    locator_methods: dict[str, int] = {}
    fragile_locators: list[dict[str, Any]] = []
    for loc in all_locators:
        t = loc["tier"]
        locator_tiers[t] = locator_tiers.get(t, 0) + 1
        m = loc["method"]
        locator_methods[m] = locator_methods.get(m, 0) + 1
        if t == "fragile":
            fragile_locators.append(loc)

    tests_list.sort(key=lambda t: (t["module"], t["tc_id"], t["file"], t["line"]))

    return {
        "tests": tests_list,
        "test_files": test_files_summary,
        "total_tests": len(tests_list),
        "total_assertions": len(all_assertions),
        "expect_assertions": sum(1 for a in all_assertions if a["kind"] == "expect"),
        "python_assertions": sum(1 for a in all_assertions if a["kind"] == "python_assert"),
        "xfail_tests": sum(1 for t in tests_list if t["is_xfail"]),
        "positive_tests": sum(1 for t in tests_list if t["polarity"] == "positive"),
        "negative_tests": sum(1 for t in tests_list if t["polarity"] == "negative"),
        "assertion_categories": dict(sorted(assertion_categories.items(), key=lambda kv: -kv[1])),
        "empty_or_useless_assertions": empty_or_useless_assertions,
        "tests_without_assertions": tests_without_assertions,
        "hard_waits": hard_waits,
        "direct_test_locators": direct_test_locators,
        "locator_tiers": locator_tiers,
        "locator_methods": dict(sorted(locator_methods.items(), key=lambda kv: -kv[1])),
        "fragile_locators": fragile_locators,
        "total_locators": len(all_locators),
    }


def analyze_coverage(root: Path, tests_list: list[dict[str, Any]]) -> dict[str, Any]:
    """Analyzuje pokrytí User Stories z docs/požadavky_ust_podle_src.md a docs/TEST_CASES.md."""
    # Najít soubor s User Stories (může obsahovat diakritiku v NFD/NFC)
    us_file = root / "docs" / "požadavky_ust_podle_src.md"
    if not us_file.exists():
        docs_dir = root / "docs"
        if docs_dir.exists():
            for f in docs_dir.iterdir():
                if "ust_podle_src" in f.name and f.suffix == ".md":
                    us_file = f
                    break

    tc_file = root / "docs" / "TEST_CASES.md"

    # Index automatizovaných testů podle TC ID
    at_by_tc: dict[str, list[dict[str, Any]]] = {}
    for t in tests_list:
        if t["tc_id"] and t["tc_id"] != "—":
            at_by_tc.setdefault(t["tc_id"].upper(), []).append(t)

    # 1. Parsování User Stories
    stories: dict[str, dict[str, Any]] = {}
    if us_file.exists():
        content = us_file.read_text(encoding="utf-8")
        header_pattern = re.compile(r"####\s*(?P<us_id>US-\d+):\s*(?P<title>[^\n]+)")
        splits = header_pattern.split(content)
        i = 1
        while i < len(splits):
            us_id = splits[i].strip().upper()
            title = splits[i + 1].strip()
            body = splits[i + 2] if i + 2 < len(splits) else ""
            i += 3

            us_num = int(re.search(r"\d+", us_id).group(0))
            if us_num <= 7:
                mod = "AUTH"
            elif us_num <= 10:
                mod = "CRS"
            elif us_num <= 12:
                mod = "ENR"
            elif us_num <= 15:
                mod = "LEC"
            elif us_num <= 17:
                mod = "PRF"
            elif us_num <= 19:
                mod = "SEC"
            else:
                mod = "NAV"

            out_of_scope = "mimo rozsah" in body.lower() or "out of scope" in body.lower()
            crit_count = 0
            crit_match = re.search(
                r"-\s*\*\*Akceptační kritéria:\*\*(.*?)(?=\n####|\n#{2,3}|\n\s*---\s*(?:\n|\Z)|\Z)",
                body,
                re.DOTALL,
            )
            if crit_match:
                for line in crit_match.group(1).strip().splitlines():
                    clean = re.sub(r"^\s*[-*]\s*", "", line).strip()
                    if clean and not re.match(r"^-{2,}$", clean):
                        crit_count += 1

            stories[us_id] = {
                "us_id": us_id,
                "title": title,
                "module": mod,
                "criteria_count": crit_count,
                "out_of_scope": out_of_scope,
                "test_cases": [],
                "automated_tests": [],
                "status": "mimo rozsah" if out_of_scope else "chybí test",
            }

    # 2. Parsování docs/TEST_CASES.md
    if tc_file.exists():
        lines = tc_file.read_text(encoding="utf-8").splitlines()
        in_table = False
        current_us = ""
        for line in lines:
            lc = line.strip()
            if not lc.startswith("|"):
                if in_table and lc.startswith("##"):
                    in_table = False
                continue
            parts = [p.strip() for p in lc.split("|")[1:-1]]
            if len(parts) < 6:
                continue
            if "Kód testovacího případu" in parts[2] or "---" in parts[2]:
                in_table = True
                continue
            if not in_table:
                continue

            us_m = re.search(r"US-\d+", parts[1], re.IGNORECASE)
            if us_m:
                current_us = us_m.group(0).upper()
            tc_m = re.search(r"TC-\d{2}-[A-Z]{3,4}", parts[2], re.IGNORECASE)
            if not tc_m:
                continue

            tc_id = tc_m.group(0).upper()
            tc_entry = {
                "tc_id": tc_id,
                "title": parts[4],
                "type": parts[5],
                "automated": tc_id in at_by_tc,
            }
            if current_us and current_us in stories:
                stories[current_us]["test_cases"].append(tc_entry)
                for at in at_by_tc.get(tc_id, []):
                    if not any(x["name"] == at["name"] and x["file"] == at["file"] for x in stories[current_us]["automated_tests"]):
                        stories[current_us]["automated_tests"].append(at)

    # 3. Vyhodnocení stavu každé User Story
    status_counts = {"plně": 0, "částečně": 0, "chybí test": 0, "mimo rozsah": 0}
    ordered_stories = sorted(stories.values(), key=lambda s: int(re.search(r"\d+", s["us_id"]).group(0)))

    for s in ordered_stories:
        if s["out_of_scope"]:
            s["status"] = "mimo rozsah"
        else:
            total_tc = len(s["test_cases"])
            auto_tc = sum(1 for tc in s["test_cases"] if tc["automated"])
            if total_tc == 0:
                s["status"] = "plně" if s["automated_tests"] else "chybí test"
            elif auto_tc == 0:
                s["status"] = "chybí test"
            elif auto_tc >= total_tc:
                s["status"] = "plně"
            else:
                s["status"] = "částečně"
        status_counts[s["status"]] = status_counts.get(s["status"], 0) + 1

    # Kritické byznysové scénáře (smoke + klíčové security/auth/enrollment)
    critical_tests = [t for t in tests_list if t["is_smoke"] or t["module"] == "SEC"]

    return {
        "stories": ordered_stories,
        "status_counts": status_counts,
        "total_stories": len(ordered_stories),
        "critical_tests": critical_tests,
    }


def analyze_test_runs(root: Path) -> dict[str, Any]:
    """Parsuje poslední běh z reports/html/report.html a udržuje historii v docs/test_runs_history.json pro flaky detekci."""
    report_html = root / "reports" / "html" / "report.html"
    history_file = root / "docs" / "test_runs_history.json"

    history: list[dict[str, Any]] = []
    if history_file.exists():
        try:
            history = json.loads(history_file.read_text(encoding="utf-8"))
            if not isinstance(history, list):
                history = []
        except Exception:
            history = []

    last_run: dict[str, Any] | None = None

    if report_html.exists():
        try:
            mtime = datetime.fromtimestamp(report_html.stat().st_mtime).strftime("%Y-%m-%d %H:%M:%S")
            raw = report_html.read_text(encoding="utf-8", errors="ignore")
            m = re.search(r'data-jsonblob="([^"]+)"', raw)
            if m:
                blob = json.loads(html.unescape(m.group(1)))
                tests_blob = blob.get("tests") or {}
                counts = {"passed": 0, "failed": 0, "xfailed": 0, "xpassed": 0, "skipped": 0, "error": 0}
                results: dict[str, str] = {}
                for nodeid, entries in tests_blob.items():
                    if not isinstance(entries, list) or not entries:
                        continue
                    outcome = str(entries[-1].get("result", "")).lower()
                    if outcome in counts:
                        counts[outcome] += 1
                    elif "pass" in outcome:
                        counts["passed"] += 1
                    elif "fail" in outcome:
                        counts["failed"] += 1
                    elif "skip" in outcome:
                        counts["skipped"] += 1
                    else:
                        counts["error"] += 1
                    results[nodeid] = outcome

                last_run = {
                    "timestamp": mtime,
                    "source": rel_path(report_html, root),
                    "counts": counts,
                    "total": sum(counts.values()),
                    "results": results,
                }

                # Uložit do historie, pokud jde o nový běh (jiný timestamp)
                if not any(h.get("timestamp") == mtime for h in history):
                    history.append(last_run)
                    history = history[-30:]  # Držet posledních 30 běhů
                    try:
                        history_file.write_text(json.dumps(history, ensure_ascii=False, indent=2), encoding="utf-8")
                    except Exception:
                        pass
        except Exception:
            last_run = None

    # Detekce flaky testů (alespoň 1x passed a alespoň 1x failed/error v historii)
    test_outcomes: dict[str, set[str]] = {}
    for run in history:
        for nodeid, outcome in (run.get("results") or {}).items():
            test_outcomes.setdefault(nodeid, set()).add(outcome)

    flaky_tests = [
        {"test": nodeid, "outcomes": sorted(outcomes)}
        for nodeid, outcomes in sorted(test_outcomes.items())
        if "passed" in outcomes and ("failed" in outcomes or "error" in outcomes)
    ]

    return {
        "last_run": last_run,
        "history_count": len(history),
        "flaky_tests": flaky_tests,
    }


def analyze_bugs(root: Path) -> dict[str, Any]:
    """Parsuje chyby z docs/JIRA_BUG_REPORTS.md a produkční úniky z docs/production_bugs.json."""
    jira_file = root / "docs" / "JIRA_BUG_REPORTS.md"
    prod_file = root / "docs" / "production_bugs.json"

    bugs: list[dict[str, Any]] = []
    severity_counts = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}

    if jira_file.exists():
        for line in jira_file.read_text(encoding="utf-8").splitlines():
            lc = line.strip()
            if not lc.startswith("|"):
                continue
            parts = [p.strip() for p in lc.split("|")[1:-1]]
            if len(parts) < 7:
                continue
            m_br = re.search(r"\b(BR-\d+)\b", parts[0], re.IGNORECASE)
            if not m_br:
                continue
            br_id = m_br.group(1).upper()
            module = parts[1].strip("` ")
            title = parts[2]
            sev = re.sub(r"[*_`]", "", parts[3]).strip()
            prio = re.sub(r"[*_`]", "", parts[4]).strip()
            us_ref = parts[5]
            status = parts[6]

            if sev in severity_counts:
                severity_counts[sev] += 1
            bugs.append(
                {
                    "id": br_id,
                    "module": module,
                    "title": title,
                    "severity": sev,
                    "priority": prio,
                    "us": us_ref,
                    "status": status,
                }
            )

    prod_data = {"last_updated": "—", "note": "", "bugs": []}
    if prod_file.exists():
        try:
            loaded = json.loads(prod_file.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                prod_data["last_updated"] = str(loaded.get("last_updated", "—"))
                prod_data["note"] = str(loaded.get("note", ""))
                prod_data["bugs"] = loaded.get("bugs") if isinstance(loaded.get("bugs"), list) else []
        except Exception:
            pass

    return {
        "bugs": bugs,
        "total_bugs": len(bugs),
        "severity_counts": severity_counts,
        "production": prod_data,
    }


def _run_git(root: Path, args: list[str]) -> str:
    try:
        proc = subprocess.run(
            ["git", *args],
            cwd=str(root),
            capture_output=True,
            text=True,
            timeout=3,
            check=False,
        )
        return proc.stdout.strip() if proc.returncode == 0 else ""
    except Exception:
        return ""


def analyze_project(root: Path) -> dict[str, Any]:
    """Sesbírá tech stack, git info a přehled dokumentace v repozitáři."""
    pyproject = root / "pyproject.toml"
    requires_python = "—"
    dependencies: list[str] = []
    if pyproject.exists():
        text = pyproject.read_text(encoding="utf-8")
        m_py = re.search(r'requires-python\s*=\s*"([^"]+)"', text)
        if m_py:
            requires_python = m_py.group(1)
        m_deps = re.search(r"dependencies\s*=\s*\[(.*?)\]", text, re.DOTALL)
        if m_deps:
            dependencies = re.findall(r'"([^"]+)"', m_deps.group(1))

    last_commit = _run_git(root, ["log", "-1", "--pretty=format:%h | %ad | %an | %s", "--date=short"])
    branch = _run_git(root, ["rev-parse", "--abbrev-ref", "HEAD"])
    status_raw = _run_git(root, ["status", "--short"])
    uncommitted = [line for line in status_raw.splitlines() if line.strip()]

    docs_files: list[dict[str, Any]] = []
    for root_doc in ("README.md", "AGENTS.md"):
        p = root / root_doc
        if p.exists():
            docs_files.append({"path": root_doc, "size_kb": round(p.stat().st_size / 1024, 1)})
    docs_dir = root / "docs"
    if docs_dir.exists():
        for f in sorted(docs_dir.iterdir()):
            if f.is_file() and f.suffix in (".md", ".html", ".json"):
                docs_files.append(
                    {"path": f"docs/{f.name}", "size_kb": round(f.stat().st_size / 1024, 1)}
                )

    return {
        "requires_python": requires_python,
        "dependencies": dependencies,
        "branch": branch or "—",
        "last_commit": last_commit or "Git repozitář není inicializován",
        "uncommitted": uncommitted,
        "docs_files": docs_files,
    }


def _parse_frontmatter(md_text: str) -> dict[str, str]:
    """Jednoduchý parser YAML frontmatteru (name, description, tools)."""
    m = re.match(r"^---\s*\n(.*?)\n---", md_text, re.DOTALL)
    if not m:
        return {}
    block = m.group(1)
    data: dict[str, str] = {}
    current_key = ""
    buf: list[str] = []

    def flush() -> None:
        if current_key:
            data[current_key] = " ".join(x.strip() for x in buf if x.strip()).strip().strip('"').strip("'")

    for line in block.splitlines():
        if re.match(r"^[a-zA-Z0-9_-]+\s*:", line):
            flush()
            key, val = line.split(":", 1)
            current_key = key.strip()
            val = val.strip()
            buf = [] if val in (">-", "|", ">", "|-") else [val]
        elif current_key and (line.startswith(" ") or line.startswith("\t")):
            buf.append(line.strip())
    flush()
    return data


def analyze_agentic_layer(root: Path) -> dict[str, Any]:
    """Načte všechny hooky, skilly a sub-agenty z .agents/."""
    agents_root = root / ".agents"

    # 1. Hooky
    hooks_list: list[dict[str, Any]] = []
    hooks_json = agents_root / "hooks.json"
    if hooks_json.exists():
        try:
            raw_hooks = json.loads(hooks_json.read_text(encoding="utf-8"))
            if isinstance(raw_hooks, dict):
                for hook_name, cfg in raw_hooks.items():
                    if not isinstance(cfg, dict):
                        continue
                    enabled = bool(cfg.get("enabled", True))
                    events = [k for k in cfg.keys() if k != "enabled"]
                    commands: list[str] = []
                    matchers: list[str] = []
                    doc_summary = ""

                    for ev in events:
                        entries = cfg.get(ev) or []
                        if isinstance(entries, list):
                            for entry in entries:
                                if isinstance(entry, dict):
                                    if entry.get("matcher"):
                                        matchers.append(str(entry["matcher"]))
                                    sub_hooks = entry.get("hooks") if "hooks" in entry else [entry]
                                    for sh in sub_hooks or []:
                                        if isinstance(sh, dict) and sh.get("command"):
                                            cmd = str(sh["command"])
                                            commands.append(cmd)
                                            m_py = re.search(r"(\./hooks/[a-zA-Z0-9_.-]+\.py)", cmd)
                                            if m_py and not doc_summary:
                                                script_p = agents_root / m_py.group(1).lstrip("./")
                                                if script_p.exists():
                                                    try:
                                                        t = ast.parse(script_p.read_text(encoding="utf-8"))
                                                        d = ast.get_docstring(t) or ""
                                                        doc_summary = d.splitlines()[0].strip() if d else ""
                                                    except Exception:
                                                        pass

                    hooks_list.append(
                        {
                            "name": hook_name,
                            "enabled": enabled,
                            "events": ", ".join(events),
                            "matcher": ", ".join(matchers) if matchers else "všechny události",
                            "command": "; ".join(commands),
                            "description": doc_summary or "Lifecycle hook",
                        }
                    )
        except Exception:
            pass

    # 2. Skilly
    skills_list: list[dict[str, Any]] = []
    skills_dir = agents_root / "skills"
    if skills_dir.exists():
        for skill_md in sorted(skills_dir.glob("*/SKILL.md")):
            fm = _parse_frontmatter(skill_md.read_text(encoding="utf-8", errors="ignore"))
            skills_list.append(
                {
                    "name": fm.get("name") or skill_md.parent.name,
                    "description": fm.get("description") or "—",
                    "path": rel_path(skill_md, root),
                }
            )

    # 3. Sub-agenti
    subagents_list: list[dict[str, Any]] = []
    subagents_dir = agents_root / "agents"
    if subagents_dir.exists():
        for agent_md in sorted(subagents_dir.glob("*.md")):
            fm = _parse_frontmatter(agent_md.read_text(encoding="utf-8", errors="ignore"))
            subagents_list.append(
                {
                    "name": fm.get("name") or agent_md.stem,
                    "description": fm.get("description") or "—",
                    "tools": fm.get("tools") or "—",
                    "path": rel_path(agent_md, root),
                }
            )

    return {
        "hooks": hooks_list,
        "skills": skills_list,
        "subagents": subagents_list,
    }


def append_run_log(log_file: Path, trigger: str, summary: str) -> str:
    """Zapíše řádek do docs/run.log a vrátí tento poslední záznam."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{now}] trigger={trigger} | {summary}"
    log_file.parent.mkdir(parents=True, exist_ok=True)
    with log_file.open("a", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    return entry


def esc(val: Any) -> str:
    return html.escape(str(val), quote=True)


def render_html(
    generated_at: str,
    last_log_entry: str,
    quality: dict[str, Any],
    coverage: dict[str, Any],
    runs: dict[str, Any],
    bugs: dict[str, Any],
    project: dict[str, Any],
    agentic: dict[str, Any],
) -> str:
    """Vygeneruje kompletní self-contained HTML dashboard s 10s auto-refreshem."""
    total_tests = quality["total_tests"]
    total_assertions = quality["total_assertions"]
    avg_assertions = round(total_assertions / total_tests, 1) if total_tests else 0.0
    pos_pct = round(quality["positive_tests"] / total_tests * 100, 1) if total_tests else 0.0
    neg_pct = round(quality["negative_tests"] / total_tests * 100, 1) if total_tests else 0.0

    loc_total = quality["total_locators"] or 1
    loc_res = quality["locator_tiers"]["resilient"]
    loc_med = quality["locator_tiers"]["medium"]
    loc_frag = quality["locator_tiers"]["fragile"]
    res_pct = round(loc_res / loc_total * 100, 1)
    frag_pct = round(loc_frag / loc_total * 100, 1)

    issues_total = (
        len(quality["empty_or_useless_assertions"])
        + len(quality["tests_without_assertions"])
        + len(quality["hard_waits"])
        + len(quality["direct_test_locators"])
    )

    # JSON data pro klientské filtrování tabulky testů
    tests_json = json.dumps(quality["tests"], ensure_ascii=False).replace("</", "<\\/")

    # Kategorie assertů HTML
    cat_rows = []
    for cat, cnt in quality["assertion_categories"].items():
        pct = round(cnt / (total_assertions or 1) * 100, 1)
        cat_rows.append(
            f'<div class="bar-row"><div class="bar-label"><span>{esc(cat)}</span><strong>{cnt} ({pct}%)</strong></div>'
            f'<div class="bar-track"><div class="bar-fill" style="width:{pct}%"></div></div></div>'
        )
    cat_html = "\n".join(cat_rows) or '<p class="muted">Žádné asserty nenalezeny.</p>'

    # Tabulka nálezů kvality (vše se soubor:řádek + název testu / metody)
    findings_rows = []
    for item in quality["empty_or_useless_assertions"]:
        findings_rows.append(
            f'<tr><td><span class="badge badge-danger">Prázdný / zbytečný assert</span></td>'
            f'<td><code>{esc(item["file"])}:{item["line"]}</code></td>'
            f'<td><strong>{esc(item.get("test_name", "—"))}</strong></td>'
            f'<td>{esc(item["reason"])}<br><code class="code-sm">{esc(item["code"])}</code></td></tr>'
        )
    for item in quality["tests_without_assertions"]:
        findings_rows.append(
            f'<tr><td><span class="badge badge-danger">Test bez ověření</span></td>'
            f'<td><code>{esc(item["file"])}:{item["line"]}</code></td>'
            f'<td><strong>{esc(item.get("test_name", "—"))}</strong></td>'
            f'<td>{esc(item["reason"])}</td></tr>'
        )
    for item in quality["hard_waits"]:
        findings_rows.append(
            f'<tr><td><span class="badge badge-warn">Tvrdé čekání ({esc(item["kind"])})</span></td>'
            f'<td><code>{esc(item["file"])}:{item["line"]}</code></td>'
            f'<td><strong>{esc(item.get("test_name", "—"))}</strong></td>'
            f'<td><code class="code-sm">{esc(item["code"])}</code></td></tr>'
        )
    for item in quality["direct_test_locators"]:
        findings_rows.append(
            f'<tr><td><span class="badge badge-warn">Lokátor mimo POM</span></td>'
            f'<td><code>{esc(item["file"])}:{item["line"]}</code></td>'
            f'<td><strong>{esc(item.get("test_name", "—"))}</strong></td>'
            f'<td>{esc(item["reason"])}<br><code class="code-sm">{esc(item["code"])}</code></td></tr>'
        )
    findings_html = (
        f'<table class="tbl"><thead><tr><th>Typ nálezu</th><th>Soubor : řádek</th><th>Test / Metoda</th><th>Detail</th></tr></thead>'
        f'<tbody>{"".join(findings_rows)}</tbody></table>'
        if findings_rows
        else '<div class="empty-ok">✅ Žádné porušení kvality assertů, tvrdá čekání ani lokátory přímo v testech nebyly nalezeny.</div>'
    )

    # Křehké lokátory HTML
    fragile_rows = []
    for loc in quality["fragile_locators"]:
        fragile_rows.append(
            f'<tr><td><code>{esc(loc["file"])}:{loc["line"]}</code></td>'
            f'<td><strong>{esc(loc.get("test_name", "—"))}</strong></td>'
            f'<td><span class="badge badge-danger">{esc(loc["method"])}</span></td>'
            f'<td>{esc(loc["reason"])}<br><code class="code-sm">{esc(loc["code"])}</code></td></tr>'
        )
    fragile_html = (
        f'<table class="tbl"><thead><tr><th>Soubor : řádek</th><th>Test / Metoda</th><th>Typ</th><th>Detail</th></tr></thead>'
        f'<tbody>{"".join(fragile_rows)}</tbody></table>'
        if fragile_rows
        else '<div class="empty-ok">✅ Žádné křehké lokátory (dlouhé CSS, XPath, .first/.last/.nth) nebyly detekovány.</div>'
    )

    # Metody lokátorů HTML
    loc_method_badges = " ".join(
        f'<span class="pill">{esc(m)}: <strong>{c}</strong></span>'
        for m, c in quality["locator_methods"].items()
    )

    # Sekce Pokrytí (User Stories)
    status_badge_map = {
        "plně": "badge-ok",
        "částečně": "badge-warn",
        "chybí test": "badge-danger",
        "mimo rozsah": "badge-muted",
    }
    us_rows = []
    for s in coverage["stories"]:
        badge_cls = status_badge_map.get(s["status"], "badge-muted")
        tests_items = []
        for t in s["automated_tests"]:
            xf = ' <span class="badge badge-warn">XFAIL</span>' if t["is_xfail"] else ""
            tests_items.append(
                f'<li><code>{esc(t["tc_id"])}</code> — <strong>{esc(t["name"])}</strong> '
                f'<span class="muted">({esc(t["file"])}:{t["line"]})</span>{xf}</li>'
            )
        tests_list_html = f'<ul class="us-tests">{"".join(tests_items)}</ul>' if tests_items else '<span class="muted">Žádný automatizovaný test</span>'
        us_rows.append(
            f'<tr>'
            f'<td><strong>{esc(s["us_id"])}</strong><br><span class="muted">{esc(s["module"])}</span></td>'
            f'<td>{esc(s["title"])}</td>'
            f'<td><span class="badge {badge_cls}">{esc(s["status"])}</span></td>'
            f'<td>{len(s["automated_tests"])} / {len(s["test_cases"])} TC</td>'
            f'<td>{tests_list_html}</td>'
            f'</tr>'
        )
    us_table_html = "\n".join(us_rows) or '<tr><td colspan="5" class="muted">Žádné User Stories nenalezeny.</td></tr>'

    # Kritické byznysové scénáře
    crit_rows = []
    for t in coverage["critical_tests"]:
        xf = '<span class="badge badge-warn">XFAIL</span>' if t["is_xfail"] else '<span class="badge badge-ok">Aktivní</span>'
        crit_rows.append(
            f'<tr><td><code>{esc(t["tc_id"])}</code></td>'
            f'<td>{esc(t["name"])}<br><span class="muted">{esc(t["doc"])}</span></td>'
            f'<td><code>{esc(t["file"])}:{t["line"]}</code></td>'
            f'<td>{t["assertion_count"]}</td>'
            f'<td>{xf}</td></tr>'
        )
    crit_html = "\n".join(crit_rows) or '<tr><td colspan="5" class="muted">Žádné kritické scénáře.</td></tr>'

    # Sekce Běh
    last_run = runs["last_run"]
    if last_run:
        rc = last_run["counts"]
        run_summary_html = (
            f'<div class="kpi-grid">'
            f'<div class="kpi"><div class="kpi-val">{last_run["total"]}</div><div class="kpi-lbl">Celkem spuštěno</div></div>'
            f'<div class="kpi kpi-ok"><div class="kpi-val">{rc["passed"]}</div><div class="kpi-lbl">Prošlo (Passed)</div></div>'
            f'<div class="kpi kpi-danger"><div class="kpi-val">{rc["failed"] + rc["error"]}</div><div class="kpi-lbl">Spadlo (Failed/Error)</div></div>'
            f'<div class="kpi kpi-warn"><div class="kpi-val">{rc["xfailed"]}</div><div class="kpi-lbl">Očekávaně padá (XFAIL)</div></div>'
            f'<div class="kpi"><div class="kpi-val">{rc["skipped"]}</div><div class="kpi-lbl">Přeskočeno</div></div>'
            f'</div>'
            f'<p class="muted">Zdroj: <code>{esc(last_run["source"])}</code> | Čas běhu: <strong>{esc(last_run["timestamp"])}</strong> | Zaznamenaných běhů v historii: <strong>{runs["history_count"]}</strong></p>'
        )
        run_detail_rows = []
        for nodeid, outcome in sorted(last_run["results"].items()):
            bcls = "badge-ok" if outcome == "passed" else ("badge-warn" if "xfail" in outcome or outcome == "skipped" else "badge-danger")
            run_detail_rows.append(f'<tr><td><code>{esc(nodeid)}</code></td><td><span class="badge {bcls}">{esc(outcome)}</span></td></tr>')
        run_detail_html = f'<table class="tbl"><thead><tr><th>Test (Node ID)</th><th>Výsledek</th></tr></thead><tbody>{"".join(run_detail_rows)}</tbody></table>'
    else:
        run_summary_html = '<div class="empty-info">ℹ️ Zatím nebyl nalezen žádný výsledek běhu v <code>reports/html/report.html</code>. Spusťte <code>pytest</code> pro naplnění této sekce.</div>'
        run_detail_html = ""

    if runs["flaky_tests"]:
        flaky_rows = "".join(
            f'<tr><td><code>{esc(ft["test"])}</code></td><td>{esc(", ".join(ft["outcomes"]))}</td></tr>'
            for ft in runs["flaky_tests"]
        )
        flaky_html = f'<table class="tbl"><thead><tr><th>Nestabilní (flaky) test</th><th>Zaznamenané stavy</th></tr></thead><tbody>{flaky_rows}</tbody></table>'
    else:
        flaky_html = '<div class="empty-ok">✅ Žádné náhodně padající (flaky) testy v historii běhů nebyly detekovány.</div>'

    # Sekce Chyby
    sev = bugs["severity_counts"]
    bug_rows = []
    for b in bugs["bugs"]:
        scls = "badge-danger" if b["severity"] in ("Critical", "High") else ("badge-warn" if b["severity"] == "Medium" else "badge-muted")
        bug_rows.append(
            f'<tr><td><strong>{esc(b["id"])}</strong></td><td><code>{esc(b["module"])}</code></td>'
            f'<td>{esc(b["title"])}</td><td><span class="badge {scls}">{esc(b["severity"])}</span></td>'
            f'<td>{esc(b["priority"])}</td><td>{esc(b["us"])}</td><td>{esc(b["status"])}</td></tr>'
        )
    bugs_table_html = "\n".join(bug_rows) or '<tr><td colspan="7" class="muted">Žádné chyby v registru.</td></tr>'

    prod = bugs["production"]
    if prod["bugs"]:
        prod_rows = "".join(
            f'<tr><td>{esc(pb.get("id", "—"))}</td><td>{esc(pb.get("title", "—"))}</td>'
            f'<td>{esc(pb.get("severity", "—"))}</td><td>{esc(pb.get("date", "—"))}</td></tr>'
            for pb in prod["bugs"]
        )
        prod_html = f'<table class="tbl"><thead><tr><th>ID</th><th>Popis</th><th>Závažnost</th><th>Datum</th></tr></thead><tbody>{prod_rows}</tbody></table>'
    else:
        prod_html = '<div class="empty-ok">✅ Žádné evidované chyby uniklé do produkce.</div>'

    # Sekce Projekt
    deps_html = " ".join(f'<span class="pill">{esc(d)}</span>' for d in project["dependencies"]) or "—"
    test_file_rows = "".join(
        f'<tr><td><code>{esc(tf["file"])}</code></td><td>{tf["test_count"]}</td><td>{tf["assertion_count"]}</td></tr>'
        for tf in quality["test_files"]
    )
    uncommitted_html = (
        "<ul class='compact-list'>" + "".join(f"<li><code>{esc(u)}</code></li>" for u in project["uncommitted"]) + "</ul>"
        if project["uncommitted"]
        else '<span class="badge badge-ok">Čistý pracovní strom</span>'
    )
    docs_rows = "".join(
        f'<tr><td><code>{esc(df["path"])}</code></td><td>{df["size_kb"]} KB</td></tr>'
        for df in project["docs_files"]
    )

    # Sekce Agentická vrstva
    hook_rows = "".join(
        f'<tr><td><strong>{esc(h["name"])}</strong></td>'
        f'<td><span class="badge {"badge-ok" if h["enabled"] else "badge-muted"}">{"Aktivní" if h["enabled"] else "Vypnuto"}</span></td>'
        f'<td><code>{esc(h["events"])}</code></td>'
        f'<td><code class="code-sm">{esc(h["matcher"])}</code></td>'
        f'<td>{esc(h["description"])}</td></tr>'
        for h in agentic["hooks"]
    )
    skill_rows = "".join(
        f'<tr><td><strong>{esc(sk["name"])}</strong><br><code class="code-sm">{esc(sk["path"])}</code></td>'
        f'<td>{esc(sk["description"])}</td></tr>'
        for sk in agentic["skills"]
    )
    subagent_rows = "".join(
        f'<tr><td><strong>{esc(sa["name"])}</strong><br><code class="code-sm">{esc(sa["path"])}</code></td>'
        f'<td><code class="code-sm">{esc(sa["tools"])}</code></td>'
        f'<td>{esc(sa["description"])}</td></tr>'
        for sa in agentic["subagents"]
    ) or '<tr><td colspan="3" class="muted">Žádní vlastní sub-agenti v .agents/agents/.</td></tr>'

    return f"""<!DOCTYPE html>
<html lang="cs">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>QA Dashboard — Přehled automatizovaných testů a assertů</title>
<style>
  :root {{
    --bg: #0f172a;
    --surface: #1e293b;
    --surface-2: #0b1220;
    --border: #334155;
    --text: #e2e8f0;
    --muted: #94a3b8;
    --accent: #38bdf8;
    --ok: #22c55e;
    --warn: #f59e0b;
    --danger: #ef4444;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: var(--bg); color: var(--text); line-height: 1.5;
  }}
  .wrap {{ max-width: 1380px; margin: 0 auto; padding: 20px; }}
  header {{
    background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
    padding: 18px 22px; margin-bottom: 18px;
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 14px;
  }}
  header h1 {{ margin: 0 0 4px 0; font-size: 1.45rem; color: #fff; }}
  .meta-line {{ font-size: 0.85rem; color: var(--muted); }}
  .log-pill {{
    margin-top: 8px; padding: 6px 10px; background: var(--surface-2); border: 1px solid var(--border);
    border-radius: 6px; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 0.78rem; color: #cbd5e1;
  }}
  .refresh-box {{
    display: flex; align-items: center; gap: 10px; background: var(--surface-2);
    border: 1px solid var(--border); border-radius: 8px; padding: 8px 12px; font-size: 0.85rem;
  }}
  .btn {{
    background: #0284c7; color: #fff; border: none; border-radius: 6px; padding: 6px 12px;
    cursor: pointer; font-size: 0.82rem; font-weight: 600;
  }}
  .btn:hover {{ background: #0369a1; }}
  .btn-secondary {{ background: #334155; }}
  .btn-secondary:hover {{ background: #475569; }}

  .tabs {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 18px; }}
  .tab-btn {{
    background: var(--surface); color: var(--muted); border: 1px solid var(--border);
    border-radius: 8px; padding: 9px 15px; cursor: pointer; font-weight: 600; font-size: 0.9rem;
  }}
  .tab-btn.active {{ background: #0284c7; color: #fff; border-color: #38bdf8; }}
  .tab-panel {{ display: none; }}
  .tab-panel.active {{ display: block; }}

  .kpi-grid {{
    display: grid; grid-template-columns: repeat(auto-fit, minmax(175px, 1fr)); gap: 12px; margin-bottom: 18px;
  }}
  .kpi {{
    background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 14px 16px;
  }}
  .kpi-val {{ font-size: 1.7rem; font-weight: 700; color: #fff; }}
  .kpi-lbl {{ font-size: 0.82rem; color: var(--muted); margin-top: 2px; }}
  .kpi-ok .kpi-val {{ color: var(--ok); }}
  .kpi-warn .kpi-val {{ color: var(--warn); }}
  .kpi-danger .kpi-val {{ color: var(--danger); }}

  .card {{
    background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
    padding: 18px; margin-bottom: 16px;
  }}
  .card h2 {{ margin: 0 0 12px 0; font-size: 1.1rem; color: #fff; border-bottom: 1px solid var(--border); padding-bottom: 8px; }}
  .grid-2 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(420px, 1fr)); gap: 16px; }}

  .bar-row {{ margin-bottom: 10px; }}
  .bar-label {{ display: flex; justify-content: space-between; font-size: 0.86rem; margin-bottom: 4px; }}
  .bar-track {{ height: 8px; background: var(--surface-2); border-radius: 99px; overflow: hidden; }}
  .bar-fill {{ height: 100%; background: var(--accent); border-radius: 99px; }}

  .tbl {{ width: 100%; border-collapse: collapse; font-size: 0.86rem; }}
  .tbl th, .tbl td {{ border-bottom: 1px solid var(--border); padding: 9px 10px; text-align: left; vertical-align: top; }}
  .tbl th {{ color: var(--muted); font-weight: 600; background: var(--surface-2); }}
  .tbl tr:hover td {{ background: rgba(56, 189, 248, 0.05); }}

  code {{ font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 0.82rem; color: #7dd3fc; }}
  .code-sm {{ font-size: 0.76rem; color: #cbd5e1; word-break: break-all; }}
  .muted {{ color: var(--muted); font-size: 0.82rem; }}

  .badge {{
    display: inline-block; padding: 2px 8px; border-radius: 99px; font-size: 0.74rem; font-weight: 600;
  }}
  .badge-ok {{ background: rgba(34, 197, 94, 0.16); color: #4ade80; border: 1px solid rgba(34, 197, 94, 0.35); }}
  .badge-warn {{ background: rgba(245, 158, 11, 0.16); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.35); }}
  .badge-danger {{ background: rgba(239, 68, 68, 0.16); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.35); }}
  .badge-muted {{ background: rgba(148, 163, 184, 0.16); color: #cbd5e1; border: 1px solid rgba(148, 163, 184, 0.35); }}

  .pill {{
    display: inline-block; margin: 3px 4px 3px 0; padding: 4px 10px; border-radius: 6px;
    background: var(--surface-2); border: 1px solid var(--border); font-size: 0.8rem;
  }}
  .empty-ok {{
    padding: 12px 14px; border-radius: 8px; background: rgba(34, 197, 94, 0.1);
    border: 1px solid rgba(34, 197, 94, 0.3); color: #86efac; font-size: 0.9rem;
  }}
  .empty-info {{
    padding: 12px 14px; border-radius: 8px; background: rgba(56, 189, 248, 0.1);
    border: 1px solid rgba(56, 189, 248, 0.3); color: #bae6fd; font-size: 0.9rem;
  }}

  .filters {{ display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 12px; }}
  .filters input, .filters select {{
    background: var(--surface-2); color: var(--text); border: 1px solid var(--border);
    border-radius: 6px; padding: 7px 10px; font-size: 0.85rem;
  }}
  .filters input {{ min-width: 260px; flex: 1; }}

  details summary {{ cursor: pointer; font-weight: 600; color: #fff; }}
  .assert-list {{ margin: 8px 0 0 0; padding-left: 18px; }}
  .assert-list li {{ margin-bottom: 5px; font-size: 0.82rem; }}
  .us-tests {{ margin: 0; padding-left: 16px; }}
  .us-tests li {{ margin-bottom: 4px; font-size: 0.82rem; }}
  .compact-list {{ margin: 4px 0; padding-left: 18px; font-size: 0.82rem; }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>📊 QA Dashboard — Automatizované testy, asserty &amp; pokrytí</h1>
      <div class="meta-line">Aktualizováno: <strong>{esc(generated_at)}</strong> &nbsp;|&nbsp; Projekt: <code>testovani.kitner.cz</code></div>
      <div class="log-pill">run.log: {esc(last_log_entry)}</div>
    </div>
    <div class="refresh-box">
      <span id="refresh-status">🔄 Auto-refresh za <strong id="countdown">10</strong> s</span>
      <button class="btn btn-secondary" id="toggle-refresh" type="button">Pozastavit</button>
      <button class="btn" id="manual-refresh" type="button">Obnovit teď</button>
    </div>
  </header>

  <nav class="tabs" id="tabs">
    <button class="tab-btn active" data-tab="quality">🧪 Kvalita testů (jádro)</button>
    <button class="tab-btn" data-tab="coverage">🎯 Pokrytí (jádro)</button>
    <button class="tab-btn" data-tab="runs">⚡ Běh</button>
    <button class="tab-btn" data-tab="bugs">🐞 Chyby ({bugs["total_bugs"]})</button>
    <button class="tab-btn" data-tab="project">📁 Projekt</button>
    <button class="tab-btn" data-tab="agentic">🤖 Agentická vrstva</button>
  </nav>

  <!-- 1. KVALITA TESTŮ -->
  <section class="tab-panel active" id="tab-quality">
    <div class="kpi-grid">
      <div class="kpi"><div class="kpi-val">{total_tests}</div><div class="kpi-lbl">Automatizovaných testů</div></div>
      <div class="kpi"><div class="kpi-val">{total_assertions}</div><div class="kpi-lbl">Celkem assertů (Ø {avg_assertions}/test)</div></div>
      <div class="kpi kpi-ok"><div class="kpi-val">{quality["expect_assertions"]}</div><div class="kpi-lbl">Playwright expect()</div></div>
      <div class="kpi"><div class="kpi-val">{quality["python_assertions"]}</div><div class="kpi-lbl">Python assert</div></div>
      <div class="kpi {'kpi-ok' if issues_total == 0 else 'kpi-danger'}"><div class="kpi-val">{issues_total}</div><div class="kpi-lbl">Nálezy kvality (asserty / wait / POM)</div></div>
      <div class="kpi {'kpi-ok' if loc_frag == 0 else 'kpi-warn'}"><div class="kpi-val">{res_pct}% / {frag_pct}%</div><div class="kpi-lbl">Lokátory: odolné / křehké</div></div>
    </div>

    <div class="grid-2">
      <div class="card">
        <h2>Rozdělení assertů podle kategorií</h2>
        {cat_html}
      </div>
      <div class="card">
        <h2>Typy lokátorů (pages/ &amp; tests/)</h2>
        <div class="bar-row">
          <div class="bar-label"><span>✅ Odolné (test-id, role, label, text)</span><strong>{loc_res} ({res_pct}%)</strong></div>
          <div class="bar-track"><div class="bar-fill" style="width:{res_pct}%; background:var(--ok)"></div></div>
        </div>
        <div class="bar-row">
          <div class="bar-label"><span>🟡 Střední (krátké CSS / #id / atributy)</span><strong>{loc_med} ({round(loc_med/loc_total*100,1)}%)</strong></div>
          <div class="bar-track"><div class="bar-fill" style="width:{round(loc_med/loc_total*100,1)}%; background:var(--warn)"></div></div>
        </div>
        <div class="bar-row">
          <div class="bar-label"><span>🔴 Křehké (dlouhé CSS, XPath, .first/.last/.nth)</span><strong>{loc_frag} ({frag_pct}%)</strong></div>
          <div class="bar-track"><div class="bar-fill" style="width:{frag_pct}%; background:var(--danger)"></div></div>
        </div>
        <div style="margin-top:12px">{loc_method_badges}</div>
      </div>
    </div>

    <div class="card">
      <h2>Nálezy kvality — prázdné asserty, testy bez ověření, tvrdá čekání a lokátory mimo POM</h2>
      {findings_html}
    </div>

    <div class="card">
      <h2>Křehké lokátory (soubor : řádek)</h2>
      {fragile_html}
    </div>

    <div class="card">
      <h2>Kompletní evidence automatizovaných testů a jejich assertů</h2>
      <div class="filters">
        <input type="text" id="filter-search" placeholder="Hledat podle TC ID, názvu testu, souboru nebo textu assertu...">
        <select id="filter-module">
          <option value="">Všechny moduly</option>
          <option value="AUTH">AUTH</option>
          <option value="CRS">CRS</option>
          <option value="ENR">ENR</option>
          <option value="LEC">LEC</option>
          <option value="NAV">NAV</option>
          <option value="PRF">PRF</option>
          <option value="SEC">SEC</option>
        </select>
        <select id="filter-priority">
          <option value="">Všechny priority</option>
          <option value="smoke">Smoke</option>
          <option value="regression">Regression</option>
          <option value="xfail">Pouze XFAIL</option>
        </select>
        <select id="filter-polarity">
          <option value="">Pozitivní i negativní</option>
          <option value="positive">Pozitivní</option>
          <option value="negative">Negativní</option>
        </select>
      </div>
      <div id="tests-count-info" class="muted" style="margin-bottom:8px"></div>
      <table class="tbl">
        <thead>
          <tr><th>TC ID / Modul</th><th>Test &amp; Asserty (rozklikni)</th><th>Soubor : řádek</th><th>Markery</th><th>Počet assertů</th></tr>
        </thead>
        <tbody id="tests-tbody"></tbody>
      </table>
    </div>
  </section>

  <!-- 2. POKRYTÍ -->
  <section class="tab-panel" id="tab-coverage">
    <div class="kpi-grid">
      <div class="kpi"><div class="kpi-val">{coverage["total_stories"]}</div><div class="kpi-lbl">Celkem User Stories</div></div>
      <div class="kpi kpi-ok"><div class="kpi-val">{coverage["status_counts"]["plně"]}</div><div class="kpi-lbl">Plně pokryto</div></div>
      <div class="kpi kpi-warn"><div class="kpi-val">{coverage["status_counts"]["částečně"]}</div><div class="kpi-lbl">Částečně pokryto</div></div>
      <div class="kpi kpi-danger"><div class="kpi-val">{coverage["status_counts"]["chybí test"]}</div><div class="kpi-lbl">Chybí test</div></div>
      <div class="kpi"><div class="kpi-val">{coverage["status_counts"]["mimo rozsah"]}</div><div class="kpi-lbl">Mimo rozsah</div></div>
    </div>

    <div class="card">
      <h2>Poměr pozitivních a negativních testů</h2>
      <div class="bar-row">
        <div class="bar-label"><span>✅ Pozitivní (Happy Path)</span><strong>{quality["positive_tests"]} ({pos_pct}%)</strong></div>
        <div class="bar-track"><div class="bar-fill" style="width:{pos_pct}%; background:var(--ok)"></div></div>
      </div>
      <div class="bar-row">
        <div class="bar-label"><span>🛡️ Negativní / hraniční / RBAC zamítnutí</span><strong>{quality["negative_tests"]} ({neg_pct}%)</strong></div>
        <div class="bar-track"><div class="bar-fill" style="width:{neg_pct}%; background:var(--warn)"></div></div>
      </div>
    </div>

    <div class="card">
      <h2>User Stories a navázané automatizované testy</h2>
      <table class="tbl">
        <thead><tr><th>US</th><th>Název</th><th>Stav</th><th>Pokrytí TC</th><th>Konkrétní automatizované testy</th></tr></thead>
        <tbody>{us_table_html}</tbody>
      </table>
    </div>

    <div class="card">
      <h2>Kritické byznysové scénáře (Smoke &amp; Security)</h2>
      <table class="tbl">
        <thead><tr><th>TC ID</th><th>Test</th><th>Soubor : řádek</th><th>Assertů</th><th>Stav</th></tr></thead>
        <tbody>{crit_html}</tbody>
      </table>
    </div>
  </section>

  <!-- 3. BĚH -->
  <section class="tab-panel" id="tab-runs">
    <div class="card">
      <h2>Výsledek posledního běhu testů</h2>
      {run_summary_html}
    </div>
    <div class="card">
      <h2>Náhodně padající testy (Flaky detekce z historie běhů)</h2>
      {flaky_html}
    </div>
    {"<div class='card'><h2>Detail posledního běhu</h2>" + run_detail_html + "</div>" if run_detail_html else ""}
  </section>

  <!-- 4. CHYBY -->
  <section class="tab-panel" id="tab-bugs">
    <div class="kpi-grid">
      <div class="kpi"><div class="kpi-val">{bugs["total_bugs"]}</div><div class="kpi-lbl">Celkem evidovaných chyb</div></div>
      <div class="kpi kpi-danger"><div class="kpi-val">{sev["Critical"]}</div><div class="kpi-lbl">Critical</div></div>
      <div class="kpi kpi-danger"><div class="kpi-val">{sev["High"]}</div><div class="kpi-lbl">High</div></div>
      <div class="kpi kpi-warn"><div class="kpi-val">{sev["Medium"]}</div><div class="kpi-lbl">Medium</div></div>
      <div class="kpi"><div class="kpi-val">{sev["Low"]}</div><div class="kpi-lbl">Low</div></div>
    </div>

    <div class="card">
      <h2>Chyby z registru (docs/JIRA_BUG_REPORTS.md)</h2>
      <table class="tbl">
        <thead><tr><th>ID</th><th>Modul</th><th>Název</th><th>Závažnost</th><th>Priorita</th><th>US</th><th>Stav</th></tr></thead>
        <tbody>{bugs_table_html}</tbody>
      </table>
    </div>

    <div class="card">
      <h2>Chyby uniklé do produkce (ruční vstup: docs/production_bugs.json)</h2>
      <p class="muted">Poslední aktualizace ručního vstupu: <strong>{esc(prod["last_updated"])}</strong></p>
      {prod_html}
    </div>
  </section>

  <!-- 5. PROJEKT -->
  <section class="tab-panel" id="tab-project">
    <div class="grid-2">
      <div class="card">
        <h2>Tech Stack &amp; Git stav</h2>
        <p><strong>Python:</strong> <code>{esc(project["requires_python"])}</code> &nbsp;|&nbsp; <strong>Větev:</strong> <code>{esc(project["branch"])}</code></p>
        <p><strong>Závislosti:</strong><br>{deps_html}</p>
        <p><strong>Poslední commit:</strong><br><code class="code-sm">{esc(project["last_commit"])}</code></p>
        <p><strong>Necommitnuté změny:</strong></p>
        {uncommitted_html}
      </div>
      <div class="card">
        <h2>Dokumentace v repozitáři</h2>
        <table class="tbl">
          <thead><tr><th>Soubor</th><th>Velikost</th></tr></thead>
          <tbody>{docs_rows}</tbody>
        </table>
      </div>
    </div>
    <div class="card">
      <h2>Testovací soubory v tests/</h2>
      <table class="tbl">
        <thead><tr><th>Soubor</th><th>Počet testů</th><th>Počet assertů</th></tr></thead>
        <tbody>{test_file_rows}</tbody>
      </table>
    </div>
  </section>

  <!-- 6. AGENTICKÁ VRSTVA -->
  <section class="tab-panel" id="tab-agentic">
    <div class="card">
      <h2>Lifecycle Hooky (.agents/hooks.json)</h2>
      <table class="tbl">
        <thead><tr><th>Hook</th><th>Stav</th><th>Event</th><th>Matcher</th><th>Co hlídá</th></tr></thead>
        <tbody>{hook_rows}</tbody>
      </table>
    </div>
    <div class="card">
      <h2>Sub-agenti (.agents/agents/*.md)</h2>
      <table class="tbl">
        <thead><tr><th>Sub-agent</th><th>Nástroje</th><th>Co hlídá / účel</th></tr></thead>
        <tbody>{subagent_rows}</tbody>
      </table>
    </div>
    <div class="card">
      <h2>Skilly (.agents/skills/*/SKILL.md)</h2>
      <table class="tbl">
        <thead><tr><th>Skill</th><th>Popis a kdy se aktivuje</th></tr></thead>
        <tbody>{skill_rows}</tbody>
      </table>
    </div>
  </section>
</div>

<script>
const TESTS_DATA = {tests_json};
const STORE_KEY = "qa_dashboard_state_v1";

function loadState() {{
  try {{ return JSON.parse(localStorage.getItem(STORE_KEY) || "{{}}"); }} catch {{ return {{}}; }}
}}
function saveState(patch) {{
  const st = Object.assign(loadState(), patch);
  try {{ localStorage.setItem(STORE_KEY, JSON.stringify(st)); }} catch {{}}
}}

// Záložky
const tabBtns = document.querySelectorAll(".tab-btn");
const tabPanels = document.querySelectorAll(".tab-panel");
function activateTab(tabId) {{
  tabBtns.forEach(b => b.classList.toggle("active", b.dataset.tab === tabId));
  tabPanels.forEach(p => p.classList.toggle("active", p.id === "tab-" + tabId));
  saveState({{ activeTab: tabId }});
}}
tabBtns.forEach(b => b.addEventListener("click", () => activateTab(b.dataset.tab)));

// Filtrování tabulky testů
const fSearch = document.getElementById("filter-search");
const fMod = document.getElementById("filter-module");
const fPrio = document.getElementById("filter-priority");
const fPol = document.getElementById("filter-polarity");
const tbody = document.getElementById("tests-tbody");
const countInfo = document.getElementById("tests-count-info");

function escHtml(s) {{
  return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
}}

function renderTests() {{
  const q = fSearch.value.trim().toLowerCase();
  const mod = fMod.value;
  const prio = fPrio.value;
  const pol = fPol.value;
  saveState({{ q, mod, prio, pol }});

  const filtered = TESTS_DATA.filter(t => {{
    if (mod && t.module !== mod) return false;
    if (prio === "smoke" && !t.is_smoke) return false;
    if (prio === "regression" && !t.is_regression) return false;
    if (prio === "xfail" && !t.is_xfail) return false;
    if (pol && t.polarity !== pol) return false;
    if (q) {{
      const hay = (t.tc_id + " " + t.name + " " + t.file + " " + t.doc + " " + t.assertions.map(a => a.code + " " + a.category).join(" ")).toLowerCase();
      if (!hay.includes(q)) return false;
    }}
    return true;
  }});

  countInfo.textContent = `Zobrazeno ${{filtered.length}} z ${{TESTS_DATA.length}} testů`;
  tbody.innerHTML = filtered.map(t => {{
    const markers = t.markers.map(m => {{
      const cls = m === "xfail" ? "badge-warn" : (m === "smoke" ? "badge-ok" : "badge-muted");
      return `<span class="badge ${{cls}}">${{escHtml(m)}}</span>`;
    }}).join(" ");
    const assertsHtml = t.assertions.length
      ? `<ol class="assert-list">${{t.assertions.map(a => `<li><span class="badge badge-muted">${{escHtml(a.category)}}</span> <code>:${{a.line}}</code> <code class="code-sm">${{escHtml(a.code)}}</code></li>`).join("")}}</ol>`
      : `<div class="muted">Žádné asserty</div>`;
    return `<tr>
      <td><strong>${{escHtml(t.tc_id)}}</strong><br><span class="muted">${{escHtml(t.module)}}</span></td>
      <td><details><summary>${{escHtml(t.name)}}</summary><div class="muted" style="margin-top:4px">${{escHtml(t.doc)}}</div>${{assertsHtml}}</details></td>
      <td><code>${{escHtml(t.file)}}:${{t.line}}</code></td>
      <td>${{markers}}</td>
      <td><strong>${{t.assertion_count}}</strong></td>
    </tr>`;
  }}).join("");
}}

[fSearch, fMod, fPrio, fPol].forEach(el => el.addEventListener("input", renderTests));

// Obnovení uloženého stavu po auto-refreshi
const initial = loadState();
if (initial.activeTab) activateTab(initial.activeTab);
if (initial.q) fSearch.value = initial.q;
if (initial.mod) fMod.value = initial.mod;
if (initial.prio) fPrio.value = initial.prio;
if (initial.pol) fPol.value = initial.pol;
renderTests();

// Auto-refresh po 10 sekundách
let paused = Boolean(initial.paused);
let remaining = 10;
const cdEl = document.getElementById("countdown");
const stEl = document.getElementById("refresh-status");
const toggleBtn = document.getElementById("toggle-refresh");
const manualBtn = document.getElementById("manual-refresh");

function updateRefreshUi() {{
  toggleBtn.textContent = paused ? "Spustit" : "Pozastavit";
  if (paused) {{
    stEl.innerHTML = "⏸️ Auto-refresh pozastaven";
  }} else {{
    stEl.innerHTML = `🔄 Auto-refresh za <strong id="countdown">${{remaining}}</strong> s`;
  }}
}}
toggleBtn.addEventListener("click", () => {{
  paused = !paused;
  remaining = 10;
  saveState({{ paused }});
  updateRefreshUi();
}});
manualBtn.addEventListener("click", () => location.reload());
updateRefreshUi();

setInterval(() => {{
  if (paused) return;
  remaining -= 1;
  if (remaining <= 0) {{
    location.reload();
  }} else {{
    const el = document.getElementById("countdown");
    if (el) el.textContent = String(remaining);
  }}
}}, 1000);
</script>
</body>
</html>
"""


def generate_dashboard(root: Path, output_path: Path, trigger: str = "manual") -> dict[str, Any]:
    """Hlavní vstupní bod pro generování přehledu a zápis do docs/run.log."""
    quality = analyze_tests_and_quality(root)
    coverage = analyze_coverage(root, quality["tests"])
    runs = analyze_test_runs(root)
    bugs = analyze_bugs(root)
    project = analyze_project(root)
    agentic = analyze_agentic_layer(root)

    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    summary = (
        f"tests={quality['total_tests']} asserts={quality['total_assertions']} "
        f"us={coverage['status_counts']['plně']}/{coverage['total_stories']}_full "
        f"bugs={bugs['total_bugs']} status=OK"
    )
    last_log = append_run_log(root / "docs" / "run.log", trigger=trigger, summary=summary)

    html_content = render_html(
        generated_at=generated_at,
        last_log_entry=last_log,
        quality=quality,
        coverage=coverage,
        runs=runs,
        bugs=bugs,
        project=project,
        agentic=agentic,
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html_content, encoding="utf-8")

    return {
        "output": str(output_path),
        "tests": quality["total_tests"],
        "assertions": quality["total_assertions"],
        "stories_full": coverage["status_counts"]["plně"],
        "stories_total": coverage["total_stories"],
        "bugs": bugs["total_bugs"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Generátor dynamického QA HTML přehledu.")
    parser.add_argument("--root", default="", help="Kořenový adresář projektu (výchozí: automaticky).")
    parser.add_argument("--output", default="docs/test_assertions_dashboard.html", help="Výstupní HTML soubor.")
    parser.add_argument("--trigger", default="manual", help="Spouštěč běhu pro zápis do docs/run.log.")
    parser.add_argument("--quiet", action="store_true", help="Nevypisovat shrnutí na stdout.")
    args = parser.parse_args()

    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parents[3]
    out = Path(args.output)
    if not out.is_absolute():
        out = root / out

    info = generate_dashboard(root, out, trigger=args.trigger)
    if not args.quiet:
        print(
            f"[test_assertions_dashboard] Vygenerováno {info['output']} "
            f"(testů: {info['tests']}, assertů: {info['assertions']}, "
            f"US plně: {info['stories_full']}/{info['stories_total']}, chyb: {info['bugs']})"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
