#!/usr/bin/env python3
"""
QA Dashboard & Test Assertions Tracker Generator
=================================================
Deterministický AST analyzátor a generátor dynamického HTML přehledu
(docs/test_assertions_dashboard.html) s auto-refreshem po 10 sekundách.

Generované sekce (5 přehledných záložek splňujících jádro i rozšíření):
- Hlavička: název, datum/čas aktualizace, projekt, nenápadný rozklik run.log,
  auto-refresh 10 s a rozcestník na detailní reporty
- 1. Přehled: Executive Summary KPI, matice zdraví podle modulů, trend úspěšnosti
  v čase a sbalitelný diff oproti minulému běhu
- 2. Běh & Chyby: výsledek posledního běhu, flaky detekce, filtrovatelný detail běhu
  (vč. řazení od nejpomalejších a vazby Failed test -> BR-xx), KPI & registr bugů
  s filtry a sbalitelné chyby uniklé do produkce
- 3. Kvalita testů (jádro): KPI (US, TC, AT, % pokrytí, expect vs assert),
  typy lokátorů (odolné/střední/křehké + metody), rozklikávací nálezy kvality
  a křehké lokátory se soubor:řádek, sbalitelné rozdělení assertů a katalog testů
- 4. Pokrytí & Trasovatelnost (jádro): KPI pokrytí US/TC, poměr pozitivních/negativních
  testů, sbalitelná trasovatelnost US -> TC -> automatizované testy a kritické scénáře
- 5. Projekt & Agent (rozšíření / obhajoba): run.log, agentická vrstva (hooky, skilly,
  sub-agenti), tech stack & Git stav, testovací soubory a dokumentace
"""

from __future__ import annotations

import argparse
import ast
import html
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

# Konstanty a regexy (podpora 2ciferných i 3ciferných TC ID, např. TC-01-AUTH i TC-114-SEC)
RE_CANONICAL_TC = re.compile(r"\bTC-(?P<num>\d{2,3})-(?P<mod>[A-Z]{3,4})\b", re.IGNORECASE)
RE_FUNC_TC = re.compile(r"\btest_tc(?P<num>\d{2,3})_(?P<mod>[a-z]{3,4})_", re.IGNORECASE)
RE_LEGACY_TC = re.compile(r"\bTC0?(?P<num>\d{1,3})\b", re.IGNORECASE)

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

MODULE_ORDER = ["AUTH", "CRS", "ENR", "LEC", "NAV", "PRF", "SEC"]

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

DIR_TO_MODULE = {
    "auth": "AUTH",
    "courses": "CRS",
    "enrollment": "ENR",
    "lecturer": "LEC",
    "navigation": "NAV",
    "profile": "PRF",
    "security": "SEC",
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


def infer_module_from_path(file_path: str) -> str:
    """Odvozuje doménový modul ze složky souboru v tests/."""
    parts = file_path.replace("\\", "/").split("/")
    for p in parts:
        mod = DIR_TO_MODULE.get(p.lower())
        if mod:
            return mod
    return "OTHER"


def parse_duration_seconds(raw_dur: Any) -> float:
    """Převede textovou dobu trvání z pytest-html ('00:00:02', '988 ms', '1.4 s') na sekundy."""
    if raw_dur is None:
        return 0.0
    if isinstance(raw_dur, (int, float)):
        return float(raw_dur)
    s = str(raw_dur).strip().lower()
    if not s:
        return 0.0
    m_ms = re.match(r"^([\d.]+)\s*ms$", s)
    if m_ms:
        return round(float(m_ms.group(1)) / 1000.0, 3)
    m_s = re.match(r"^([\d.]+)\s*s$", s)
    if m_s:
        return round(float(m_s.group(1)), 3)
    m_hms = re.match(r"^(\d+):(\d+):([\d.]+)$", s)
    if m_hms:
        h, m, sec = int(m_hms.group(1)), int(m_hms.group(2)), float(m_hms.group(3))
        return round(h * 3600 + m * 60 + sec, 3)
    try:
        return round(float(s), 3)
    except Exception:
        return 0.0


def format_duration(sec: float) -> str:
    """Naformátuje sekundy do čitelné podoby (např. '0.95 s', '12.4 s', '1m 14s')."""
    if sec <= 0:
        return "—"
    if sec < 60:
        return f"{sec:.2f} s" if sec < 10 else f"{sec:.1f} s"
    mins = int(sec // 60)
    rem = int(round(sec % 60))
    return f"{mins}m {rem:02d}s"


def extract_error_summary(raw_log: Any) -> str:
    """Vytáhne z pytest-html logu kompaktní 2-4řádkový důvod pádu (AssertionError / TimeoutError)."""
    if not raw_log:
        return ""
    text = re.sub(r"\x1b\[[0-9;]*m", "", str(raw_log))
    lines = [ln.rstrip() for ln in text.splitlines() if ln.strip()]
    e_lines = [re.sub(r"^E\s+", "", ln.strip()) for ln in lines if re.match(r"^E\s+", ln.strip())]
    picked = e_lines[:4] if e_lines else lines[-3:]
    summary = "\n".join(picked).strip()
    if len(summary) > 380:
        summary = summary[:377] + "..."
    return summary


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
            # to_have_value('') je legitimní ověření prázdného inputu; prázdné to_contain_text/to_have_text neověřuje text
            if matcher in ("to_contain_text", "to_have_text") and call_node.args:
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
                        module_code = infer_module_from_path(rel)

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

    if pages_dir.exists():
        for py_file in sorted(pages_dir.rglob("*.py")):
            if py_file.name == "__init__.py":
                continue
            loc_info = analyze_python_locators(py_file, root, is_test_file=False)
            hard_waits.extend(loc_info["hard_waits"])
            all_locators.extend(loc_info["locators"])

    assertion_categories: dict[str, int] = {}
    for a in all_assertions:
        cat = a["category"]
        assertion_categories[cat] = assertion_categories.get(cat, 0) + 1

    locator_tiers = {"resilient": 0, "medium": 0, "fragile": 0}
    locator_methods: dict[str, int] = {}
    fragile_locators: list[dict[str, Any]] = []
    medium_locators: list[dict[str, Any]] = []
    for loc in all_locators:
        t = loc["tier"]
        locator_tiers[t] = locator_tiers.get(t, 0) + 1
        m = loc["method"]
        locator_methods[m] = locator_methods.get(m, 0) + 1
        if t == "fragile":
            fragile_locators.append(loc)
        elif t == "medium":
            medium_locators.append(loc)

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
        "medium_locators": medium_locators,
        "total_locators": len(all_locators),
    }


def analyze_coverage(root: Path, tests_list: list[dict[str, Any]]) -> dict[str, Any]:
    """Analyzuje pokrytí User Stories z docs/požadavky_ust_podle_src.md a docs/TEST_CASES.md."""
    us_file = root / "docs" / "požadavky_ust_podle_src.md"
    if not us_file.exists():
        docs_dir = root / "docs"
        if docs_dir.exists():
            for f in docs_dir.iterdir():
                if "ust_podle_src" in f.name and f.suffix == ".md":
                    us_file = f
                    break

    tc_file = root / "docs" / "TEST_CASES.md"

    at_by_tc: dict[str, list[dict[str, Any]]] = {}
    for t in tests_list:
        if t["tc_id"] and t["tc_id"] != "—":
            at_by_tc.setdefault(t["tc_id"].upper(), []).append(t)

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

    total_tcs = 0
    automated_tcs = 0
    tc_to_us: dict[str, str] = {}
    if tc_file.exists():
        lines = tc_file.read_text(encoding="utf-8").splitlines()
        in_table = False
        current_us = ""
        seen_tcs: set[str] = set()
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
            tc_m = re.search(r"TC-\d{2,3}-[A-Z]{3,4}", parts[2], re.IGNORECASE)
            if not tc_m:
                continue

            tc_id = tc_m.group(0).upper()
            if current_us and tc_id not in tc_to_us:
                tc_to_us[tc_id] = current_us
            linked_tests = at_by_tc.get(tc_id, [])
            is_auto = len(linked_tests) > 0
            if tc_id not in seen_tcs:
                seen_tcs.add(tc_id)
                total_tcs += 1
                if is_auto:
                    automated_tcs += 1

            tc_entry = {
                "tc_id": tc_id,
                "title": parts[4],
                "type": parts[5],
                "automated": is_auto,
                "tests": [
                    {"name": at["name"], "file": at["file"], "line": at["line"], "is_xfail": at["is_xfail"]}
                    for at in linked_tests
                ],
            }
            if current_us and current_us in stories:
                stories[current_us]["test_cases"].append(tc_entry)
                for at in linked_tests:
                    if not any(x["name"] == at["name"] and x["file"] == at["file"] for x in stories[current_us]["automated_tests"]):
                        stories[current_us]["automated_tests"].append(at)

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

    in_scope = len(ordered_stories) - status_counts["mimo rozsah"]
    us_coverage_pct = round(status_counts["plně"] / in_scope * 100, 1) if in_scope else 0.0
    tc_coverage_pct = round(automated_tcs / total_tcs * 100, 1) if total_tcs else 0.0

    critical_tests = [t for t in tests_list if t["is_smoke"] or t["module"] == "SEC"]

    return {
        "stories": ordered_stories,
        "status_counts": status_counts,
        "total_stories": len(ordered_stories),
        "total_tcs": total_tcs,
        "automated_tcs": automated_tcs,
        "us_coverage_pct": us_coverage_pct,
        "tc_coverage_pct": tc_coverage_pct,
        "tc_to_us": tc_to_us,
        "critical_tests": critical_tests,
    }


def analyze_bugs(root: Path) -> dict[str, Any]:
    """Parsuje chyby z docs/JIRA_BUG_REPORTS.md (vč. vazeb na TC/testy) a produkční úniky."""
    jira_file = root / "docs" / "JIRA_BUG_REPORTS.md"
    prod_file = root / "docs" / "production_bugs.json"

    bugs: list[dict[str, Any]] = []
    severity_counts = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}
    br_to_tcs: dict[str, set[str]] = {}
    br_to_funcs: dict[str, set[str]] = {}

    if jira_file.exists():
        full_text = jira_file.read_text(encoding="utf-8")

        sections = re.split(r"(?=^###\s+[^\n]*BR-\d+)", full_text, flags=re.MULTILINE)
        for sec in sections:
            first_line = sec.splitlines()[0] if sec.splitlines() else ""
            m_head = re.search(r"\b(BR-\d+)\b", first_line, re.IGNORECASE)
            if not m_head:
                continue
            br_id = m_head.group(1).upper()
            tcs = {m.upper() for m in re.findall(r"\bTC-\d{2,3}-[A-Z]{3,4}\b", sec, re.IGNORECASE)}
            funcs = {m.lower() for m in re.findall(r"\btest_tc\d{2,3}_[a-z0-9_]+\b", sec, re.IGNORECASE)}
            br_to_tcs[br_id] = tcs
            br_to_funcs[br_id] = funcs

        for line in full_text.splitlines():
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
                    "tc_ids": sorted(br_to_tcs.get(br_id, set())),
                    "test_funcs": sorted(br_to_funcs.get(br_id, set())),
                }
            )

    func_to_bugs: dict[str, list[dict[str, str]]] = {}
    tc_to_bugs: dict[str, list[dict[str, str]]] = {}
    for b in bugs:
        b_ref = {"id": b["id"], "title": b["title"], "severity": b["severity"], "status": b["status"]}
        for fn in b["test_funcs"]:
            func_to_bugs.setdefault(fn, []).append(b_ref)
        for tc in b["tc_ids"]:
            tc_to_bugs.setdefault(tc, []).append(b_ref)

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
        "func_to_bugs": func_to_bugs,
        "tc_to_bugs": tc_to_bugs,
    }


def analyze_test_runs(root: Path, bugs_data: dict[str, Any]) -> dict[str, Any]:
    """Parsuje poslední běh z reports/html/report.html, časy, trend, diff a vazbu na BR-xx."""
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
    durations: dict[str, float] = {}
    error_logs: dict[str, str] = {}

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
                    last_entry = entries[-1]
                    outcome = str(last_entry.get("result", "")).lower()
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
                    durations[nodeid] = parse_duration_seconds(last_entry.get("duration"))
                    if outcome in ("failed", "error"):
                        error_logs[nodeid] = extract_error_summary(last_entry.get("log"))

                last_run = {
                    "timestamp": mtime,
                    "source": rel_path(report_html, root),
                    "counts": counts,
                    "total": sum(counts.values()),
                    "results": results,
                    "total_duration_sec": round(sum(durations.values()), 2),
                }

                if not any(h.get("timestamp") == mtime for h in history):
                    history.append(
                        {
                            "timestamp": mtime,
                            "source": last_run["source"],
                            "counts": counts,
                            "total": last_run["total"],
                            "results": results,
                        }
                    )
                    history = history[-30:]
                    try:
                        history_file.write_text(json.dumps(history, ensure_ascii=False, indent=2), encoding="utf-8")
                    except Exception:
                        pass
        except Exception:
            last_run = None

    test_outcomes: dict[str, set[str]] = {}
    for run in history:
        for nodeid, outcome in (run.get("results") or {}).items():
            test_outcomes.setdefault(nodeid, set()).add(outcome)

    flaky_set = {
        nodeid
        for nodeid, outcomes in test_outcomes.items()
        if "passed" in outcomes and ("failed" in outcomes or "error" in outcomes)
    }
    flaky_tests = [
        {"test": nodeid, "outcomes": sorted(test_outcomes[nodeid])}
        for nodeid in sorted(flaky_set)
    ]

    trend: list[dict[str, Any]] = []
    for run in history:
        tot = int(run.get("total") or 0)
        if tot <= 0:
            continue
        rc = run.get("counts") or {}
        passed = int(rc.get("passed") or 0)
        failed = int(rc.get("failed") or 0) + int(rc.get("error") or 0)
        ts = str(run.get("timestamp") or "")
        short_ts = ts[5:16] if len(ts) >= 16 else ts
        trend.append(
            {
                "timestamp": ts,
                "label": short_ts,
                "total": tot,
                "passed": passed,
                "failed": failed,
                "pass_rate": round(passed / tot * 100, 1),
            }
        )
    trend = trend[-14:]

    diff = {"prev_timestamp": "", "newly_failed": [], "newly_passed": [], "compared_count": 0}
    if last_run and len(history) >= 2:
        prev_candidates = [
            h for h in history
            if h.get("timestamp") != last_run["timestamp"] and int(h.get("total") or 0) > 0
        ]
        best_prev = None
        last_keys = set(last_run["results"].keys())
        for cand in reversed(prev_candidates):
            overlap = len(last_keys & set((cand.get("results") or {}).keys()))
            if overlap > 0:
                best_prev = cand
                if overlap >= min(10, len(last_keys)):
                    break
        if best_prev:
            prev_res = best_prev.get("results") or {}
            diff["prev_timestamp"] = str(best_prev.get("timestamp") or "")
            for nodeid, cur_out in sorted(last_run["results"].items()):
                if nodeid not in prev_res:
                    continue
                diff["compared_count"] += 1
                prev_out = prev_res[nodeid]
                if prev_out == "passed" and cur_out in ("failed", "error"):
                    diff["newly_failed"].append(nodeid)
                elif prev_out in ("failed", "error") and cur_out == "passed":
                    diff["newly_passed"].append(nodeid)

    func_to_bugs = bugs_data.get("func_to_bugs") or {}
    tc_to_bugs = bugs_data.get("tc_to_bugs") or {}
    run_items: list[dict[str, Any]] = []
    failed_with_bug = 0
    failed_without_bug = 0
    failed_action_needed = 0
    failed_flaky_no_bug = 0

    if last_run:
        for nodeid, outcome in sorted(last_run["results"].items()):
            file_part = nodeid.split("::")[0]
            func_raw = nodeid.split("::")[-1]
            func_base = func_raw.split("[")[0]
            module = infer_module_from_path(file_part)

            tc_id = "—"
            m_fn = RE_FUNC_TC.search(func_base)
            if m_fn:
                tc_id = f"TC-{m_fn.group('num')}-{m_fn.group('mod').upper()}"
                module = m_fn.group("mod").upper()

            matched_bugs: list[dict[str, str]] = []
            seen_br: set[str] = set()
            for b in func_to_bugs.get(func_base.lower(), []):
                if b["id"] not in seen_br:
                    seen_br.add(b["id"])
                    matched_bugs.append(b)
            if not matched_bugs and tc_id != "—":
                for b in tc_to_bugs.get(tc_id.upper(), []):
                    if b["id"] not in seen_br:
                        seen_br.add(b["id"])
                        matched_bugs.append(b)

            is_flaky = nodeid in flaky_set
            is_failed = outcome in ("failed", "error")
            if is_failed:
                if matched_bugs:
                    failed_with_bug += 1
                else:
                    failed_without_bug += 1
                    if is_flaky:
                        failed_flaky_no_bug += 1
                    else:
                        failed_action_needed += 1

            dur_s = durations.get(nodeid, 0.0)
            run_items.append(
                {
                    "nodeid": nodeid,
                    "func_name": func_raw,
                    "func_base": func_base,
                    "file": file_part,
                    "tc_id": tc_id,
                    "module": module,
                    "outcome": outcome,
                    "duration_sec": dur_s,
                    "duration_fmt": format_duration(dur_s),
                    "is_flaky": is_flaky,
                    "bugs": matched_bugs,
                    "error_summary": error_logs.get(nodeid, ""),
                }
            )

    return {
        "last_run": last_run,
        "items": run_items,
        "failed_with_bug": failed_with_bug,
        "failed_without_bug": failed_without_bug,
        "failed_action_needed": failed_action_needed,
        "failed_flaky_no_bug": failed_flaky_no_bug,
        "history_count": len(history),
        "flaky_tests": flaky_tests,
        "trend": trend,
        "diff": diff,
    }


def build_module_matrix(
    quality: dict[str, Any],
    coverage: dict[str, Any],
    runs: dict[str, Any],
    bugs: dict[str, Any],
) -> list[dict[str, Any]]:
    """Sestaví matici zdraví podle 7 doménových modulů."""
    matrix: dict[str, dict[str, Any]] = {}
    for mod in MODULE_ORDER:
        matrix[mod] = {
            "module": mod,
            "name": MODULE_NAMES.get(mod, mod),
            "us_total": 0,
            "us_full": 0,
            "tc_total": 0,
            "tests_total": 0,
            "assertions_total": 0,
            "run_total": 0,
            "run_passed": 0,
            "run_failed": 0,
            "pass_rate": None,
            "bugs_total": 0,
            "bugs_crit_high": 0,
            "findings": 0,
        }

    for s in coverage["stories"]:
        mod = s["module"]
        if mod in matrix:
            matrix[mod]["us_total"] += 1
            if s["status"] == "plně":
                matrix[mod]["us_full"] += 1
            matrix[mod]["tc_total"] += len(s["test_cases"])

    for t in quality["tests"]:
        mod = t["module"]
        if mod in matrix:
            matrix[mod]["tests_total"] += 1
            matrix[mod]["assertions_total"] += t["assertion_count"]

    for item in runs["items"]:
        mod = item["module"]
        if mod in matrix:
            matrix[mod]["run_total"] += 1
            if item["outcome"] == "passed":
                matrix[mod]["run_passed"] += 1
            elif item["outcome"] in ("failed", "error"):
                matrix[mod]["run_failed"] += 1

    for b in bugs["bugs"]:
        mod_str = b["module"].upper()
        matched_mods = [m for m in MODULE_ORDER if re.search(rf"\b{m}\b", mod_str)]
        if not matched_mods and "RBAC" in mod_str:
            matched_mods = ["SEC"]
        for mod in matched_mods:
            matrix[mod]["bugs_total"] += 1
            if b["severity"] in ("Critical", "High"):
                matrix[mod]["bugs_crit_high"] += 1

    all_findings = (
        quality["empty_or_useless_assertions"]
        + quality["tests_without_assertions"]
        + quality["hard_waits"]
        + quality["direct_test_locators"]
        + quality["fragile_locators"]
    )
    for f in all_findings:
        mod = infer_module_from_path(f.get("file", ""))
        if mod in matrix:
            matrix[mod]["findings"] += 1

    out: list[dict[str, Any]] = []
    for mod in MODULE_ORDER:
        row = matrix[mod]
        if row["run_total"] > 0:
            row["pass_rate"] = round(row["run_passed"] / row["run_total"] * 100, 1)
        out.append(row)
    return out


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


def append_run_log(log_file: Path, trigger: str, summary: str) -> tuple[str, list[str]]:
    """Zapíše řádek do docs/run.log a vrátí poslední záznam + posledních 10 řádků."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{now}] trigger={trigger} | {summary}"
    log_file.parent.mkdir(parents=True, exist_ok=True)
    with log_file.open("a", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    try:
        recent = [ln for ln in log_file.read_text(encoding="utf-8").splitlines() if ln.strip()][-10:]
    except Exception:
        recent = [entry]
    return entry, list(reversed(recent))


def esc(val: Any) -> str:
    return html.escape(str(val), quote=True)


def render_html(
    generated_at: str,
    last_log_entry: str,
    recent_logs: list[str],
    quality: dict[str, Any],
    coverage: dict[str, Any],
    runs: dict[str, Any],
    bugs: dict[str, Any],
    module_matrix: list[dict[str, Any]],
    project: dict[str, Any],
    agentic: dict[str, Any],
) -> str:
    """Vygeneruje čistý, přehledný 5záložkový QA Dashboard s rozbalovacími detaily a filtry."""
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
    med_pct = round(loc_med / loc_total * 100, 1)
    frag_pct = round(loc_frag / loc_total * 100, 1)

    issues_total = (
        len(quality["empty_or_useless_assertions"])
        + len(quality["tests_without_assertions"])
        + len(quality["hard_waits"])
        + len(quality["direct_test_locators"])
        + len(quality["fragile_locators"])
    )

    last_run = runs["last_run"]
    if last_run and last_run["total"] > 0:
        rc = last_run["counts"]
        run_passed = rc["passed"]
        run_failed = rc["failed"] + rc["error"]
        run_total = last_run["total"]
        pass_rate = round(run_passed / run_total * 100, 1)
        pass_rate_cls = "kpi-ok" if pass_rate >= 90 else ("kpi-warn" if pass_rate >= 65 else "kpi-danger")
    else:
        run_passed = run_failed = run_total = 0
        pass_rate = None
        pass_rate_cls = ""

    sev = bugs["severity_counts"]
    crit_high_bugs = sev["Critical"] + sev["High"]

    # Dynamické US volby pro filtr v Registru bugů (jen US s alespoň 1 bugem)
    bug_us_counts: dict[str, int] = {}
    for b in bugs["bugs"]:
        for us_m in set(re.findall(r"US-\d+", b["us"], re.IGNORECASE)):
            us_k = us_m.upper()
            bug_us_counts[us_k] = bug_us_counts.get(us_k, 0) + 1
    bug_us_options_html = "\n".join(
        f'<option value="{esc(us_k)}">{esc(us_k)} ({cnt})</option>'
        for us_k, cnt in sorted(bug_us_counts.items(), key=lambda kv: int(re.search(r"\d+", kv[0]).group(0)))
    )

    # Akční banner pro nové pády bez BR-xx (ne-flaky k prověření + flaky bez BR)
    act_cnt = runs.get("failed_action_needed", 0)
    flaky_no_br = runs.get("failed_flaky_no_bug", 0)
    if act_cnt > 0 or flaky_no_br > 0:
        parts_msg = []
        btns = []
        if act_cnt > 0:
            parts_msg.append(f'<strong>{act_cnt}× nový pád bez BR-xx (ne-flaky)</strong> — zkontroluj, zda jde o nový bug v aplikaci nebo chybu v testu')
            btns.append('<button class="btn btn-danger" type="button" onclick="openActionFailures(\'failed_action\')">🚨 Zobrazit k prověření</button>')
        if flaky_no_br > 0:
            parts_msg.append(f'<strong>{flaky_no_br}× flaky pád bez BR-xx</strong>')
            btns.append('<button class="btn btn-secondary" type="button" onclick="openActionFailures(\'failed_no_bug\')">⚠️ Zobrazit vše bez BR-xx</button>')
        action_banner_html = (
            f'<div class="action-banner">'
            f'<div><div class="action-title">🔔 Vyžaduje pozornost testera</div>'
            f'<div class="action-desc">{" &nbsp;|&nbsp; ".join(parts_msg)}</div></div>'
            f'<div class="action-btns">{"".join(btns)}</div>'
            f'</div>'
        )
    else:
        action_banner_html = ""

    # Quality Gate (GO / PODMÍNĚNÉ GO / NO-GO)
    crit_ids = [b["id"] for b in bugs["bugs"] if b["severity"] == "Critical"]
    qg_blockers: list[str] = []
    qg_warnings: list[str] = []
    qg_ok_points: list[str] = []

    if crit_ids:
        qg_blockers.append(f"{len(crit_ids)}× Critical bug ({', '.join(crit_ids[:4])})")
    if act_cnt > 0:
        qg_blockers.append(f"{act_cnt}× neprověřený pád bez BR-xx")
    if issues_total > 0:
        qg_blockers.append(f"{issues_total}× nález kvality kódu")

    if sev["High"] > 0:
        qg_warnings.append(f"{sev['High']}× High bug")
    if len(runs["flaky_tests"]) > 0:
        qg_warnings.append(f"{len(runs['flaky_tests'])}× flaky test")
    if coverage["us_coverage_pct"] < 100:
        qg_warnings.append(f"pokrytí US {coverage['us_coverage_pct']}%")

    if coverage["us_coverage_pct"] >= 100:
        qg_ok_points.append("100% pokrytí US")
    if issues_total == 0:
        qg_ok_points.append("0 nálezů kvality kódu")
    if loc_frag == 0:
        qg_ok_points.append("0 křehkých lokátorů")

    if qg_blockers:
        qg_status = "NO-GO"
        qg_icon = "🔴"
        qg_cls = "qg-nogo"
        qg_detail = f"<strong>Blokuje:</strong> {', '.join(qg_blockers)}"
    elif qg_warnings:
        qg_status = "GO s výhradou"
        qg_icon = "🟡"
        qg_cls = "qg-warn"
        qg_detail = f"<strong>Výhrady:</strong> {', '.join(qg_warnings)}"
    else:
        qg_status = "GO — Připraveno"
        qg_icon = "🟢"
        qg_cls = "qg-go"
        qg_detail = "<strong>Všechna pravidla splněna</strong>"

    qg_ok_str = f' &nbsp;|&nbsp; <span class="muted"><strong>Splněno:</strong> {esc(", ".join(qg_ok_points))}</span>' if qg_ok_points else ""
    quality_gate_html = (
        f'<div class="qg-bar {qg_cls}">'
        f'<div class="qg-badge">{qg_icon} Quality Gate: <strong>{qg_status}</strong></div>'
        f'<div class="qg-text">{qg_detail}{qg_ok_str}</div>'
        f'</div>'
    )

    # Textový QA souhrn pro tlačítko "Kopírovat QA souhrn"
    qa_summary_lines = [
        f"QA Souhrn — testovani.kitner.cz ({generated_at})",
        f"Quality Gate: {qg_icon} {qg_status}" + (f" (Blokuje: {', '.join(qg_blockers)})" if qg_blockers else ""),
        f"Poslední běh: {f'{pass_rate}%' if pass_rate is not None else '—'} ({run_passed}/{run_total} passed, {run_failed} failed: {runs['failed_with_bug']} známo BR-xx, {act_cnt} k prověření, {flaky_no_br} flaky bez BR)",
        f"Pokrytí: {coverage['us_coverage_pct']}% US ({coverage['status_counts']['plně']}/{coverage['total_stories']}), {coverage['automated_tcs']}/{coverage['total_tcs']} TC, {total_tests} AT ({total_assertions} assertů)",
        f"Bugy: {bugs['total_bugs']} celkem ({sev['Critical']} Critical, {sev['High']} High, {sev['Medium']} Medium, {sev['Low']} Low)",
        f"Kvalita kódu: {issues_total} nálezů, {res_pct}% odolných lokátorů (křehké: {loc_frag})",
    ]
    qa_summary_json = json.dumps("\n".join(qa_summary_lines), ensure_ascii=False).replace("</", "<\\/")

    tc_to_us = coverage.get("tc_to_us") or {}
    for t in quality["tests"]:
        t["us_id"] = tc_to_us.get(t["tc_id"].upper(), "")
    for item in runs["items"]:
        item["us_id"] = tc_to_us.get(item["tc_id"].upper(), "")

    tests_json = json.dumps(quality["tests"], ensure_ascii=False).replace("</", "<\\/")
    runs_json = json.dumps(runs["items"], ensure_ascii=False).replace("</", "<\\/")
    bugs_json = json.dumps(bugs["bugs"], ensure_ascii=False).replace("</", "<\\/")
    module_names_json = json.dumps(MODULE_NAMES, ensure_ascii=False).replace("</", "<\\/")

    func_last_status: dict[str, str] = {}
    for item in runs["items"]:
        fn = item["func_base"]
        prev = func_last_status.get(fn)
        if prev != "failed":
            func_last_status[fn] = item["outcome"]

    # --- 1. PŘEHLED: Matice zdraví podle modulů ---
    matrix_rows = []
    for m in module_matrix:
        if m["pass_rate"] is None:
            pr_html = '<span class="muted">—</span>'
        else:
            pcls = "badge-ok" if m["pass_rate"] >= 90 else ("badge-warn" if m["pass_rate"] >= 65 else "badge-danger")
            pr_html = f'<span class="badge {pcls}">{m["pass_rate"]}%</span> <span class="muted">({m["run_passed"]}/{m["run_total"]})</span>'
        bug_cls = "badge-danger" if m["bugs_crit_high"] > 0 else ("badge-warn" if m["bugs_total"] > 0 else "badge-ok")
        bug_html = f'<span class="badge {bug_cls}">{m["bugs_total"]}</span>' + (
            f' <span class="muted">({m["bugs_crit_high"]} Crit/High)</span>' if m["bugs_crit_high"] else ""
        )
        fnd_html = (
            f'<span class="badge badge-danger">{m["findings"]}</span>'
            if m["findings"] > 0
            else '<span class="badge badge-ok">0</span>'
        )
        matrix_rows.append(
            f'<tr class="row-clickable" onclick="jumpToModuleRuns(\'{m["module"]}\')" title="Kliknutím zobrazíš běh modulu {m["module"]}">'
            f'<td><strong>{m["module"]}</strong><br><span class="muted">{esc(m["name"])}</span></td>'
            f'<td>{m["us_full"]}/{m["us_total"]} US</td>'
            f'<td>{m["tc_total"]} TC / <strong>{m["tests_total"]}</strong> AT</td>'
            f'<td>{pr_html}</td>'
            f'<td>{bug_html}</td>'
            f'<td>{fnd_html}</td>'
            f'</tr>'
        )
    matrix_html = "\n".join(matrix_rows)

    # --- 1. PŘEHLED: Trend úspěšnosti v čase ---
    if runs["trend"]:
        trend_bars = []
        for pt in runs["trend"]:
            h_pct = max(6, int(pt["pass_rate"]))
            color = "var(--ok)" if pt["pass_rate"] >= 90 else ("var(--warn)" if pt["pass_rate"] >= 65 else "var(--danger)")
            title = f"{pt['timestamp']}: {pt['passed']}/{pt['total']} passed ({pt['pass_rate']}%)"
            trend_bars.append(
                f'<div class="trend-col" title="{esc(title)}">'
                f'<div class="trend-val">{pt["pass_rate"]:.0f}%</div>'
                f'<div class="trend-track"><div class="trend-bar" style="height:{h_pct}%; background:{color}"></div></div>'
                f'<div class="trend-lbl">{esc(pt["label"][:5])}<br><span class="muted">n={pt["total"]}</span></div>'
                f'</div>'
            )
        trend_html = f'<div class="trend-chart">{"".join(trend_bars)}</div>'
    else:
        trend_html = '<div class="empty-info">ℹ️ Zatím chybí historie běhů pro vykreslení trendu.</div>'

    # --- 1. PŘEHLED: Diff oproti minulému běhu ---
    diff = runs["diff"]
    if diff["prev_timestamp"]:
        nf = diff["newly_failed"]
        np = diff["newly_passed"]
        nf_list = (
            "<ul class='compact-list'>" + "".join(f"<li><code>{esc(x)}</code></li>" for x in nf) + "</ul>"
            if nf else '<div class="muted">Žádné nové pády oproti předchozímu běhu.</div>'
        )
        np_list = (
            "<ul class='compact-list'>" + "".join(f"<li><code>{esc(x)}</code></li>" for x in np) + "</ul>"
            if np else '<div class="muted">Žádné nově opravené testy.</div>'
        )
        diff_html = f"""
        <p class="muted" style="margin-top:0">Porovnání s předchozím během: <strong>{esc(diff["prev_timestamp"])}</strong> (společných testů: {diff["compared_count"]})</p>
        <div class="diff-pills">
          <span class="badge {'badge-danger' if nf else 'badge-ok'}">🔴 Nově spadlo (regrese): {len(nf)}</span>
          <span class="badge {'badge-ok' if np else 'badge-muted'}">🟢 Nově prošlo (opraveno): {len(np)}</span>
        </div>
        <details class="sub-details" data-persist="diff-newly-failed" style="margin-top:10px">
          <summary>🔴 Zobrazit nově spadlé testy ({len(nf)})</summary>
          <div style="margin-top:8px">{nf_list}</div>
        </details>
        <details class="sub-details" data-persist="diff-newly-passed" style="margin-top:8px">
          <summary>🟢 Zobrazit nově prošlé testy ({len(np)})</summary>
          <div style="margin-top:8px">{np_list}</div>
        </details>
        """
    else:
        diff_html = '<div class="empty-info">ℹ️ Pro porovnání (diff) jsou potřeba alespoň 2 běhy se společnými testy v historii.</div>'

    # --- 2. BĚH & CHYBY: KPI běhu + Flaky + Produkce ---
    if last_run:
        rc = last_run["counts"]
        run_kpi_html = (
            f'<div class="kpi-grid">'
            f'<div class="kpi"><div class="kpi-val">{last_run["total"]}</div><div class="kpi-lbl">Spuštěno celkem</div></div>'
            f'<div class="kpi kpi-ok"><div class="kpi-val">{rc["passed"]}</div><div class="kpi-lbl">Prošlo (Passed)</div></div>'
            f'<div class="kpi kpi-danger"><div class="kpi-val">{run_failed}</div><div class="kpi-lbl">Spadlo (Failed/Error)</div></div>'
            f'<div class="kpi kpi-warn"><div class="kpi-val">{runs["failed_with_bug"]}</div><div class="kpi-lbl">Spadlé se známým BR-xx</div></div>'
            f'<div class="kpi {"kpi-danger" if runs["failed_without_bug"] else "kpi-ok"}"><div class="kpi-val">{runs["failed_without_bug"]}</div><div class="kpi-lbl">Nové pády bez BR-xx</div></div>'
            f'<div class="kpi"><div class="kpi-val">{format_duration(last_run.get("total_duration_sec", 0.0))}</div><div class="kpi-lbl">Součet časů testů</div></div>'
            f'</div>'
            f'<p class="muted" style="margin:0 0 12px 0">Zdroj: <code>{esc(last_run["source"])}</code> &nbsp;|&nbsp; Čas běhu: <strong>{esc(last_run["timestamp"])}</strong> &nbsp;|&nbsp; Běhů v historii: <strong>{runs["history_count"]}</strong></p>'
        )
    else:
        run_kpi_html = '<div class="empty-info">ℹ️ Zatím nebyl nalezen žádný výsledek běhu v <code>reports/html/report.html</code>.</div>'

    if runs["flaky_tests"]:
        flaky_rows = "".join(
            f'<tr><td><code>{esc(ft["test"])}</code></td><td>{esc(", ".join(ft["outcomes"]))}</td></tr>'
            for ft in runs["flaky_tests"]
        )
        flaky_html = f'<table class="tbl"><thead><tr><th>Nestabilní (flaky) test</th><th>Zaznamenané stavy</th></tr></thead><tbody>{flaky_rows}</tbody></table>'
    else:
        flaky_html = '<div class="empty-ok">✅ Žádné náhodně padající (flaky) testy v historii běhů nebyly detekovány.</div>'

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

    # --- 3. KVALITA TESTŮ ---
    cat_rows = []
    for cat, cnt in quality["assertion_categories"].items():
        pct = round(cnt / (total_assertions or 1) * 100, 1)
        cat_rows.append(
            f'<div class="bar-row"><div class="bar-label"><span>{esc(cat)}</span><strong>{cnt} ({pct}%)</strong></div>'
            f'<div class="bar-track"><div class="bar-fill" style="width:{pct}%"></div></div></div>'
        )
    cat_html = "\n".join(cat_rows) or '<p class="muted">Žádné asserty nenalezeny.</p>'

    loc_method_badges = " ".join(
        f'<span class="pill">{esc(m)}: <strong>{c}</strong></span>'
        for m, c in quality["locator_methods"].items()
    )

    medium_locs = quality.get("medium_locators") or []
    if medium_locs:
        med_rows = "".join(
            f'<tr><td><code>{esc(loc["file"])}:{loc["line"]}</code></td>'
            f'<td><strong>{esc(loc.get("test_name", "—"))}</strong></td>'
            f'<td>{esc(loc["reason"])}<br><code class="code-sm">{esc(loc["code"])}</code></td></tr>'
            for loc in medium_locs
        )
        medium_loc_html = (
            f'<details class="sub-details" data-persist="qual-medium-locators" style="margin-top:12px">'
            f'<summary>🟡 Střední lokátory ke zvážení ({len(medium_locs)}) — <span class="muted" style="font-weight:400">klikni pro přesná místa soubor:řádek</span></summary>'
            f'<div style="margin-top:10px"><table class="tbl"><thead><tr><th>Soubor : řádek</th><th>Test / Metoda</th><th>Detail</th></tr></thead>'
            f'<tbody>{med_rows}</tbody></table></div></details>'
        )
    else:
        medium_loc_html = ""

    def _render_finding_group(title: str, explanation: str, items: list[dict[str, Any]], badge_cls: str) -> str:
        cnt = len(items)
        if cnt == 0:
            return (
                f'<div class="finding-row">'
                f'<span>✅ <strong>{esc(title)}</strong> — <span class="muted">{esc(explanation)}</span></span>'
                f'<span class="badge badge-ok">0 nálezů</span>'
                f'</div>'
            )
        rows = []
        for it in items:
            code_part = f'<br><code class="code-sm">{esc(it.get("code", ""))}</code>' if it.get("code") else ""
            reason = it.get("reason") or it.get("kind") or ""
            rows.append(
                f'<tr><td><code>{esc(it["file"])}:{it["line"]}</code></td>'
                f'<td><strong>{esc(it.get("test_name", "—"))}</strong></td>'
                f'<td>{esc(reason)}{code_part}</td></tr>'
            )
        return (
            f'<details class="sub-details finding-details" data-persist="finding-{esc(title)}" {"open" if cnt <= 5 else ""}>'
            f'<summary><span class="badge {badge_cls}" style="margin-right:8px">{cnt}</span>'
            f'{esc(title)} <span class="muted" style="font-weight:400">— {esc(explanation)}</span></summary>'
            f'<div style="margin-top:10px"><table class="tbl"><thead><tr><th>Soubor : řádek</th><th>Test / Metoda</th><th>Detail</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>'
            f'</details>'
        )

    findings_groups_html = "\n".join(
        [
            _render_finding_group(
                "Prázdné / zbytečné asserty",
                "kontroly, které nic reálně neověřují (např. assert True, x == x, prázdný text)",
                quality["empty_or_useless_assertions"],
                "badge-danger",
            ),
            _render_finding_group(
                "Testy bez ověření",
                "testovací funkce bez jediného expect() nebo assert",
                quality["tests_without_assertions"],
                "badge-danger",
            ),
            _render_finding_group(
                "Tvrdá čekání (sleep / wait_for_timeout)",
                "pevná časová čekání, která zpomalují běh a zvyšují nestabilitu",
                quality["hard_waits"],
                "badge-warn",
            ),
            _render_finding_group(
                "Lokátory přímo v testech mimo POM",
                "selektory patří do Page Objectů (pages/), ne přímo do tests/",
                quality["direct_test_locators"],
                "badge-warn",
            ),
            _render_finding_group(
                "Křehké lokátory",
                "dlouhé CSS, XPath nebo poziční .first/.last/.nth() v pages/ i tests/",
                quality["fragile_locators"],
                "badge-danger",
            ),
        ]
    )

    # --- 4. POKRYTÍ & TRASOVATELNOST ---
    status_badge_map = {
        "plně": "badge-ok",
        "částečně": "badge-warn",
        "chybí test": "badge-danger",
        "mimo rozsah": "badge-muted",
    }
    us_cards = []
    for s in coverage["stories"]:
        badge_cls = status_badge_map.get(s["status"], "badge-muted")
        auto_tc_cnt = sum(1 for tc in s["test_cases"] if tc["automated"])
        total_tc_cnt = len(s["test_cases"])
        tc_blocks = []
        for tc in s["test_cases"]:
            tc_badge = '<span class="badge badge-ok">Automatizováno</span>' if tc["automated"] else '<span class="badge badge-danger">Chybí AT</span>'
            at_items = []
            for at in tc["tests"]:
                st = func_last_status.get(at["name"])
                st_badge = ""
                if st == "passed":
                    st_badge = ' <span class="badge badge-ok">passed</span>'
                elif st in ("failed", "error"):
                    st_badge = ' <span class="badge badge-danger">failed</span>'
                xf = ' <span class="badge badge-warn">XFAIL</span>' if at["is_xfail"] else ""
                at_items.append(
                    f'<li><strong>{esc(at["name"])}</strong> <code class="code-sm">({esc(at["file"])}:{at["line"]})</code>{st_badge}{xf}</li>'
                )
            at_html = f'<ul class="us-tests">{"".join(at_items)}</ul>' if at_items else '<div class="muted" style="margin-left:14px">Zatím nemá automatizovaný test</div>'
            tc_blocks.append(
                f'<div class="tc-node">'
                f'<div><code>{esc(tc["tc_id"])}</code> {tc_badge} <span class="muted">[{esc(tc["type"])}]</span> — {esc(tc["title"])}</div>'
                f'{at_html}'
                f'</div>'
            )
        body_html = "".join(tc_blocks) if tc_blocks else '<div class="muted">Žádné napárované Test Casy.</div>'
        search_text = f"{s['us_id']} {s['module']} {s['title']} " + " ".join(tc["tc_id"] for tc in s["test_cases"])
        us_cards.append(
            f'<details class="us-accordion" id="us-card-{esc(s["us_id"])}" data-persist="us-{esc(s["us_id"])}" data-module="{esc(s["module"])}" data-search="{esc(search_text.lower())}">'
            f'<summary>'
            f'<span class="us-sum-left"><strong>{esc(s["us_id"])}</strong> <span class="badge badge-muted">{esc(s["module"])}</span> {esc(s["title"])}</span>'
            f'<span class="us-sum-right"><span class="muted">{auto_tc_cnt}/{total_tc_cnt} TC · {len(s["automated_tests"])} testů</span> <span class="badge {badge_cls}">{esc(s["status"])}</span></span>'
            f'</summary>'
            f'<div class="us-body">{body_html}</div>'
            f'</details>'
        )
    us_accordion_html = "\n".join(us_cards) or '<p class="muted">Žádné User Stories nenalezeny.</p>'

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

    # --- 5. PROJEKT & AGENT ---
    recent_logs_html = "\n".join(f'<li><code class="code-sm">{esc(ln)}</code></li>' for ln in recent_logs)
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
    hook_rows = "".join(
        f'<tr><td><strong>{esc(h["name"])}</strong></td>'
        f'<td><span class="badge {"badge-ok" if h["enabled"] else "badge-muted"}">{"Aktivní" if h["enabled"] else "Vypnuto"}</span></td>'
        f'<td><code>{esc(h["events"])}</code></td>'
        f'<td>{esc(h["description"])}</td></tr>'
        for h in agentic["hooks"]
    )
    skill_rows = "".join(
        f'<tr><td><strong>{esc(sk["name"])}</strong><br><code class="code-sm">{esc(sk["path"])}</code></td>'
        f'<td><details><summary class="muted">Zobrazit popis skillu</summary><div style="margin-top:6px; font-size:0.82rem">{esc(sk["description"])}</div></details></td></tr>'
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
<title>QA Dashboard — Přehled automatizovaných testů</title>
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
  a {{ color: var(--accent); text-decoration: none; }}
  a:hover {{ text-decoration: underline; }}
  .wrap {{ max-width: 1380px; margin: 0 auto; padding: 18px 20px 36px; }}

  header {{
    background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
    padding: 16px 20px; margin-bottom: 12px;
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 14px;
  }}
  header h1 {{ margin: 0 0 4px 0; font-size: 1.38rem; color: #fff; }}
  .meta-line {{ font-size: 0.85rem; color: var(--muted); display: flex; flex-wrap: wrap; align-items: center; gap: 10px; }}
  .refresh-box {{
    display: flex; align-items: center; gap: 8px; background: var(--surface-2);
    border: 1px solid var(--border); border-radius: 8px; padding: 7px 11px; font-size: 0.83rem;
  }}
  .btn {{
    background: #0284c7; color: #fff; border: none; border-radius: 6px; padding: 6px 11px;
    cursor: pointer; font-size: 0.8rem; font-weight: 600;
  }}
  .btn:hover {{ background: #0369a1; }}
  .btn-secondary {{ background: #334155; }}
  .btn-secondary:hover {{ background: #475569; }}
  .btn-danger {{ background: #dc2626; }}
  .btn-danger:hover {{ background: #b91c1c; }}
  .btn-ghost {{
    background: transparent; color: var(--muted); border: 1px solid var(--border);
    border-radius: 6px; padding: 2px 8px; cursor: pointer; font-size: 0.76rem;
  }}
  .btn-ghost:hover {{ color: #fff; border-color: var(--accent); }}

  .action-banner {{
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px;
    background: rgba(239, 68, 68, 0.12); border: 1px solid rgba(239, 68, 68, 0.45);
    border-left: 4px solid var(--danger); border-radius: 10px; padding: 12px 16px; margin-bottom: 16px;
  }}
  .action-title {{ font-weight: 700; color: #fca5a5; font-size: 0.94rem; }}
  .action-desc {{ font-size: 0.83rem; color: var(--text); margin-top: 2px; }}
  .action-btns {{ display: flex; flex-wrap: wrap; gap: 8px; }}

  .qg-bar {{
    display: flex; flex-wrap: wrap; align-items: center; gap: 12px;
    border-radius: 10px; padding: 11px 16px; margin-bottom: 14px; font-size: 0.86rem;
    border: 1px solid var(--border);
  }}
  .qg-nogo {{ background: rgba(239, 68, 68, 0.1); border-color: rgba(239, 68, 68, 0.45); }}
  .qg-warn {{ background: rgba(245, 158, 11, 0.1); border-color: rgba(245, 158, 11, 0.45); }}
  .qg-go {{ background: rgba(34, 197, 94, 0.1); border-color: rgba(34, 197, 94, 0.45); }}
  .qg-badge {{ font-size: 0.92rem; color: #fff; white-space: nowrap; }}
  .qg-text {{ color: var(--text); flex: 1; }}

  .err-details {{ margin-top: 5px; }}
  .err-details summary {{ font-size: 0.76rem; color: #fca5a5; font-weight: 600; }}
  .err-pre {{
    margin: 5px 0 0 0; padding: 8px 10px; background: var(--surface-2);
    border: 1px solid rgba(239, 68, 68, 0.35); border-radius: 6px;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 0.74rem;
    color: #fecaca; white-space: pre-wrap; word-break: break-word; max-width: 680px;
  }}

  .badge-btn {{
    cursor: pointer; transition: transform 0.1s ease, filter 0.15s ease;
  }}
  .badge-btn:hover {{ filter: brightness(1.25); transform: translateY(-1px); }}
  @keyframes rowFlash {{
    0% {{ background: rgba(56, 189, 248, 0.45); }}
    15% {{ background: rgba(56, 189, 248, 0.28); }}
    85% {{ background: rgba(56, 189, 248, 0.24); }}
    100% {{ background: rgba(56, 189, 248, 0.14); }}
  }}
  .row-highlight td {{
    animation: rowFlash 15s ease-out forwards;
    background: rgba(56, 189, 248, 0.24) !important;
  }}
  .row-highlight td:first-child {{
    box-shadow: inset 4px 0 0 var(--accent);
  }}
  .us-highlight {{
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.35), inset 4px 0 0 var(--accent);
  }}
  .badge-link {{
    background: rgba(56, 189, 248, 0.14); color: #7dd3fc; border: 1px solid rgba(56, 189, 248, 0.35);
    cursor: pointer; font-size: 0.72rem; padding: 1px 7px; border-radius: 99px; font-weight: 600;
  }}
  .badge-link:hover {{ background: rgba(56, 189, 248, 0.28); color: #fff; }}

  .runlog-drawer {{
    display: none; margin-bottom: 12px; padding: 10px 14px; background: var(--surface-2);
    border: 1px solid var(--border); border-radius: 8px; font-size: 0.8rem;
  }}
  .runlog-drawer.open {{ display: block; }}

  .quick-links {{
    display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin-bottom: 14px;
    font-size: 0.82rem; color: var(--muted);
  }}
  .qlink {{
    display: inline-flex; align-items: center; gap: 5px; padding: 5px 11px;
    background: var(--surface); border: 1px solid var(--border); border-radius: 99px;
    color: var(--text); font-weight: 500;
  }}
  .qlink:hover {{ border-color: var(--accent); color: #fff; text-decoration: none; }}

  .tabs {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 18px; }}
  .tab-btn {{
    background: var(--surface); color: var(--muted); border: 1px solid var(--border);
    border-radius: 8px; padding: 9px 15px; cursor: pointer; font-weight: 600; font-size: 0.88rem;
  }}
  .tab-btn:hover {{ color: #fff; border-color: #475569; }}
  .tab-btn.active {{ background: #0284c7; color: #fff; border-color: #38bdf8; }}
  .tab-panel {{ display: none; }}
  .tab-panel.active {{ display: block; }}

  .kpi-grid {{
    display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 12px; margin-bottom: 16px;
  }}
  .kpi {{
    background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 13px 15px;
  }}
  .kpi-val {{ font-size: 1.55rem; font-weight: 700; color: #fff; line-height: 1.2; }}
  .kpi-lbl {{ font-size: 0.8rem; color: var(--muted); margin-top: 3px; }}
  .kpi-sub {{ font-size: 0.74rem; color: #cbd5e1; margin-top: 4px; }}
  .kpi-ok .kpi-val {{ color: var(--ok); }}
  .kpi-warn .kpi-val {{ color: var(--warn); }}
  .kpi-danger .kpi-val {{ color: var(--danger); }}

  .card {{
    background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
    padding: 16px 18px; margin-bottom: 16px;
  }}
  .card h2 {{
    margin: 0 0 12px 0; font-size: 1.05rem; color: #fff;
    border-bottom: 1px solid var(--border); padding-bottom: 8px;
    display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;
  }}
  .grid-2 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(420px, 1fr)); gap: 16px; }}

  .bar-row {{ margin-bottom: 10px; }}
  .bar-label {{ display: flex; justify-content: space-between; font-size: 0.84rem; margin-bottom: 4px; }}
  .bar-track {{ height: 8px; background: var(--surface-2); border-radius: 99px; overflow: hidden; }}
  .bar-fill {{ height: 100%; background: var(--accent); border-radius: 99px; }}

  .tbl {{ width: 100%; border-collapse: collapse; font-size: 0.84rem; }}
  .tbl th, .tbl td {{ border-bottom: 1px solid var(--border); padding: 8px 10px; text-align: left; vertical-align: top; }}
  .tbl th {{ color: var(--muted); font-weight: 600; background: var(--surface-2); }}
  .tbl tr:hover td {{ background: rgba(56, 189, 248, 0.05); }}
  .row-clickable {{ cursor: pointer; }}

  code {{ font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 0.8rem; color: #7dd3fc; }}
  .code-sm {{ font-size: 0.75rem; color: #cbd5e1; word-break: break-all; }}
  .muted {{ color: var(--muted); font-size: 0.8rem; }}

  .badge {{
    display: inline-block; padding: 2px 8px; border-radius: 99px; font-size: 0.73rem; font-weight: 600; white-space: nowrap;
  }}
  .badge-ok {{ background: rgba(34, 197, 94, 0.16); color: #4ade80; border: 1px solid rgba(34, 197, 94, 0.35); }}
  .badge-warn {{ background: rgba(245, 158, 11, 0.16); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.35); }}
  .badge-danger {{ background: rgba(239, 68, 68, 0.16); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.35); }}
  .badge-muted {{ background: rgba(148, 163, 184, 0.16); color: #cbd5e1; border: 1px solid rgba(148, 163, 184, 0.35); }}

  .pill {{
    display: inline-block; margin: 3px 4px 3px 0; padding: 4px 10px; border-radius: 6px;
    background: var(--surface-2); border: 1px solid var(--border); font-size: 0.78rem;
  }}
  .empty-ok {{
    padding: 11px 14px; border-radius: 8px; background: rgba(34, 197, 94, 0.1);
    border: 1px solid rgba(34, 197, 94, 0.3); color: #86efac; font-size: 0.86rem;
  }}
  .empty-info {{
    padding: 11px 14px; border-radius: 8px; background: rgba(56, 189, 248, 0.1);
    border: 1px solid rgba(56, 189, 248, 0.3); color: #bae6fd; font-size: 0.86rem;
  }}

  .filters {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 12px; align-items: center; }}
  .filters input, .filters select {{
    background: var(--surface-2); color: var(--text); border: 1px solid var(--border);
    border-radius: 6px; padding: 7px 10px; font-size: 0.83rem;
  }}
  .search-wrap {{
    position: relative; display: flex; align-items: center; flex: 1; min-width: 230px;
  }}
  .search-wrap input {{ width: 100%; padding-right: 30px; }}
  .search-clear {{
    position: absolute; right: 6px; background: transparent; border: none; color: var(--muted);
    cursor: pointer; font-size: 1rem; line-height: 1; padding: 2px 6px; border-radius: 4px;
    display: none;
  }}
  .search-clear:hover {{ color: #fff; background: rgba(148, 163, 184, 0.2); }}
  .search-clear.visible {{ display: inline-flex; align-items: center; justify-content: center; }}
  .filter-active {{
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 1px rgba(56, 189, 248, 0.35);
  }}
  .btn-reset-filters {{
    background: rgba(239, 68, 68, 0.14); color: #fca5a5; border: 1px solid rgba(239, 68, 68, 0.4);
    border-radius: 6px; padding: 6px 10px; cursor: pointer; font-size: 0.8rem; font-weight: 600;
    display: none; white-space: nowrap;
  }}
  .btn-reset-filters:hover {{ background: rgba(239, 68, 68, 0.26); color: #fff; }}
  .btn-reset-filters.visible {{ display: inline-flex; align-items: center; gap: 4px; }}

  details summary {{ cursor: pointer; font-weight: 600; color: #fff; user-select: none; }}
  .card-details > summary {{
    font-size: 1.04rem; list-style: none; display: flex; align-items: center; gap: 10px;
    padding: 4px 6px; margin: -4px -6px; border-radius: 6px;
  }}
  .card-details > summary:hover {{ background: rgba(56, 189, 248, 0.08); }}
  .card-details > summary::-webkit-details-marker {{ display: none; }}
  .card-details > summary::before {{
    content: "▸"; color: var(--accent); font-size: 1.1rem; transition: transform 0.15s ease; display: inline-block; flex-shrink: 0;
  }}
  .card-details[open] > summary::before {{ transform: rotate(90deg); }}
  .card-details > summary::after {{
    content: "Rozbalit"; margin-left: auto; font-size: 0.75rem; font-weight: 500;
    color: var(--muted); border: 1px solid var(--border); border-radius: 6px; padding: 2px 8px;
  }}
  .card-details[open] > summary::after {{ content: "Sbalit"; }}
  .sub-details {{
    background: var(--surface-2); border: 1px solid var(--border); border-radius: 8px; padding: 9px 12px;
  }}
  .sub-details > summary {{
    list-style: none; display: flex; align-items: center; gap: 8px;
  }}
  .sub-details > summary::-webkit-details-marker {{ display: none; }}
  .sub-details > summary::before {{
    content: "▸"; color: var(--accent); font-size: 0.95rem; transition: transform 0.15s ease; display: inline-block; flex-shrink: 0;
  }}
  .sub-details[open] > summary::before {{ transform: rotate(90deg); }}
  .finding-row {{
    display: flex; justify-content: space-between; align-items: center; gap: 10px;
    background: var(--surface-2); border: 1px solid var(--border); border-radius: 8px;
    padding: 9px 12px; margin-bottom: 8px; font-size: 0.84rem;
  }}
  .finding-details {{ margin-bottom: 8px; }}

  .trend-chart {{
    display: flex; align-items: flex-end; gap: 8px; height: 150px; padding-top: 10px; overflow-x: auto;
  }}
  .trend-col {{
    flex: 1; min-width: 44px; display: flex; flex-direction: column; align-items: center; height: 100%;
  }}
  .trend-val {{ font-size: 0.72rem; font-weight: 600; margin-bottom: 4px; color: #cbd5e1; }}
  .trend-track {{
    width: 100%; max-width: 28px; flex: 1; background: var(--surface-2); border-radius: 6px;
    display: flex; align-items: flex-end; overflow: hidden; border: 1px solid var(--border);
  }}
  .trend-bar {{ width: 100%; border-radius: 4px 4px 0 0; }}
  .trend-lbl {{ font-size: 0.68rem; color: var(--muted); margin-top: 5px; text-align: center; line-height: 1.2; }}

  .diff-pills {{ display: flex; flex-wrap: wrap; gap: 8px; }}

  .us-accordion {{
    border: 1px solid var(--border); border-radius: 8px; background: var(--surface-2);
    margin-bottom: 8px; overflow: hidden;
  }}
  .us-accordion summary {{
    padding: 10px 13px; display: flex; justify-content: space-between; align-items: center;
    gap: 10px; flex-wrap: wrap; font-size: 0.86rem; list-style: none;
  }}
  .us-accordion summary::-webkit-details-marker {{ display: none; }}
  .us-accordion summary .us-sum-left::before {{
    content: "▸"; color: var(--accent); font-size: 0.95rem; margin-right: 4px;
    transition: transform 0.15s ease; display: inline-block;
  }}
  .us-accordion[open] > summary .us-sum-left::before {{ transform: rotate(90deg); }}
  .us-accordion summary:hover {{ background: rgba(56, 189, 248, 0.08); }}
  .us-sum-left {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
  .us-sum-right {{ display: flex; align-items: center; gap: 8px; }}
  .us-body {{ padding: 10px 14px 12px; border-top: 1px solid var(--border); background: rgba(15, 23, 42, 0.45); }}
  .tc-node {{ margin-bottom: 10px; padding-bottom: 8px; border-bottom: 1px dashed var(--border); font-size: 0.83rem; }}
  .tc-node:last-child {{ border-bottom: none; margin-bottom: 0; padding-bottom: 0; }}

  .assert-list {{ margin: 8px 0 0 0; padding-left: 18px; }}
  .assert-list li {{ margin-bottom: 4px; font-size: 0.8rem; }}
  .us-tests {{ margin: 5px 0 0 0; padding-left: 18px; }}
  .us-tests li {{ margin-bottom: 3px; font-size: 0.8rem; }}
  .compact-list {{ margin: 4px 0; padding-left: 18px; font-size: 0.8rem; }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>📊 QA Dashboard — Automatizované testy</h1>
      <div class="meta-line">
        <span>Aktualizováno: <strong>{esc(generated_at)}</strong></span>
        <span>|</span>
        <span>Projekt: <code>testovani.kitner.cz</code></span>
        <button class="btn-ghost" id="toggle-runlog" type="button" title="Zobrazit poslední záznam z docs/run.log">📋 run.log</button>
        <button class="btn-ghost" id="copy-qa-summary" type="button" title="Zkopírovat stručný QA souhrn do schránky (pro Slack / Teams / e-mail)">📤 Kopírovat QA souhrn</button>
      </div>
    </div>
    <div class="refresh-box">
      <span id="refresh-status">🔄 Auto-refresh za <strong id="countdown">10</strong> s</span>
      <button class="btn btn-secondary" id="toggle-refresh" type="button">Pozastavit</button>
      <button class="btn" id="manual-refresh" type="button">Obnovit teď</button>
    </div>
  </header>

  <div class="runlog-drawer" id="runlog-drawer">
    <strong>Poslední záznam (<code>docs/run.log</code>):</strong>
    <code class="code-sm" style="margin-left:6px">{esc(last_log_entry)}</code>
    <span class="muted" style="margin-left:10px">(kompletní historie v záložce ⚙️ Projekt &amp; Agent)</span>
  </div>

  <div class="quick-links">
    <span>Detailní reporty:</span>
    <a class="qlink" href="bug_reports.html" target="_blank">🐞 Registr bugů (HTML)</a>
    <a class="qlink" href="story_coverage.html" target="_blank">🎯 Pokrytí User Stories</a>
    <a class="qlink" href="../reports/html/report.html" target="_blank">⚡ Pytest HTML report</a>
  </div>

  <nav class="tabs" id="tabs">
    <button class="tab-btn active" data-tab="overview">🏠 Přehled</button>
    <button class="tab-btn" data-tab="runs">⚡ Běh &amp; Chyby ({run_failed} pádů / {bugs["total_bugs"]} bugů)</button>
    <button class="tab-btn" data-tab="quality">🧪 Kvalita testů</button>
    <button class="tab-btn" data-tab="coverage">🎯 Pokrytí &amp; Trasovatelnost</button>
    <button class="tab-btn" data-tab="project">⚙️ Projekt &amp; Agent</button>
  </nav>

  <!-- 1. PŘEHLED (EXECUTIVE SUMMARY) -->
  <section class="tab-panel active" id="tab-overview">
    {quality_gate_html}
    {action_banner_html}
    <div class="kpi-grid">
      <div class="kpi {pass_rate_cls}">
        <div class="kpi-val">{f"{pass_rate}%" if pass_rate is not None else "—"}</div>
        <div class="kpi-lbl">Pass Rate posledního běhu</div>
        <div class="kpi-sub">{run_passed} prošlo / {run_total} celkem</div>
      </div>
      <div class="kpi {'kpi-ok' if run_failed == 0 else 'kpi-danger'}">
        <div class="kpi-val">{run_failed}</div>
        <div class="kpi-lbl">Spadlé testy</div>
        <div class="kpi-sub">{runs["failed_with_bug"]} známo (BR-xx) · {runs["failed_without_bug"]} bez BR</div>
      </div>
      <div class="kpi {'kpi-ok' if coverage['us_coverage_pct'] >= 95 else 'kpi-warn'}">
        <div class="kpi-val">{coverage["us_coverage_pct"]}%</div>
        <div class="kpi-lbl">Pokrytí User Stories</div>
        <div class="kpi-sub">{coverage["status_counts"]["plně"]}/{coverage["total_stories"]} US · {coverage["automated_tcs"]}/{coverage["total_tcs"]} TC · {total_tests} AT</div>
      </div>
      <div class="kpi {'kpi-danger' if crit_high_bugs > 0 else 'kpi-ok'}">
        <div class="kpi-val">{bugs["total_bugs"]}</div>
        <div class="kpi-lbl">Evidované chyby (BR)</div>
        <div class="kpi-sub">{sev["Critical"]} Critical · {sev["High"]} High · {sev["Medium"]} Med</div>
      </div>
      <div class="kpi {'kpi-ok' if issues_total == 0 else 'kpi-warn'}">
        <div class="kpi-val">{issues_total}</div>
        <div class="kpi-lbl">Nálezy kvality kódu</div>
        <div class="kpi-sub">Odolné lokátory: {res_pct}% (křehké: {loc_frag})</div>
      </div>
      <div class="kpi">
        <div class="kpi-val">{total_assertions}</div>
        <div class="kpi-lbl">Asserty celkem (Ø {avg_assertions}/test)</div>
        <div class="kpi-sub">{quality["expect_assertions"]} expect() · {quality["python_assertions"]} assert</div>
      </div>
    </div>

    <div class="card">
      <h2>
        <span>Matice zdraví podle modulů</span>
        <span class="muted" style="font-weight:400">Kliknutím na řádek zobrazíš výsledky běhu daného modulu</span>
      </h2>
      <table class="tbl">
        <thead>
          <tr><th>Modul</th><th>Pokrytí US</th><th>TC / Automaty</th><th>Poslední běh</th><th>Otevřené bugy</th><th>Nálezy kvality</th></tr>
        </thead>
        <tbody>{matrix_html}</tbody>
      </table>
    </div>

    <div class="grid-2">
      <div class="card">
        <h2>Trend úspěšnosti v čase (poslední běhy)</h2>
        {trend_html}
      </div>
      <div class="card">
        <h2>Diff oproti minulému běhu</h2>
        {diff_html}
      </div>
    </div>
  </section>

  <!-- 2. BĚH & CHYBY -->
  <section class="tab-panel" id="tab-runs">
    {action_banner_html}
    <div class="card">
      <h2>Výsledek posledního běhu</h2>
      {run_kpi_html}
      <details class="sub-details" data-persist="runs-flaky">
        <summary>⚠️ Náhodně padající (Flaky) testy z historie ({len(runs["flaky_tests"])})</summary>
        <div style="margin-top:10px">{flaky_html}</div>
      </details>
    </div>

    <div class="card">
      <details class="card-details" id="runs-detail-card" data-persist="runs-detail-card" open>
        <summary><span>Detail posledního běhu &amp; vazba na bugy (BR-xx)</span></summary>
        <div style="margin-top:14px">
          <div class="filters">
            <div class="search-wrap">
              <input type="text" id="run-search" placeholder="Hledat podle názvu testu, TC ID nebo BR-xx...">
              <button type="button" class="search-clear" data-clear="run-search" title="Vymazat hledaný text">×</button>
            </div>
            <select id="run-status">
              <option value="all">Všechny výsledky</option>
              <option value="failed_action">🚨 K prověření (ne-flaky, bez BR-xx)</option>
              <option value="failed_no_bug">🔴 Všechny pády bez BR-xx</option>
              <option value="failed">🔴 Jen spadlé (Failed/Error)</option>
              <option value="failed_with_bug">🐞 Spadlé se známým BR-xx</option>
              <option value="passed">✅ Jen prošlé (Passed)</option>
              <option value="flaky">⚠️ Jen flaky testy</option>
            </select>
            <select id="run-module">
              <option value="">Všechny moduly</option>
              <option value="AUTH">AUTH</option>
              <option value="CRS">CRS</option>
              <option value="ENR">ENR</option>
              <option value="LEC">LEC</option>
              <option value="NAV">NAV</option>
              <option value="PRF">PRF</option>
              <option value="SEC">SEC</option>
            </select>
            <select id="run-speed">
              <option value="default">Řazení: Podle modulů</option>
              <option value="slowest">🐢 Od nejpomalejších (žebříček)</option>
              <option value="gt3">🐢 Jen pomalé (≥ 3 s)</option>
              <option value="gt5">🐢 Velmi pomalé (≥ 5 s)</option>
            </select>
            <button type="button" class="btn-reset-filters" id="reset-run-filters" title="Zrušit všechny aktivní filtry v Detailu běhu">✕ Zrušit filtry</button>
          </div>
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:10px">
            <div id="run-count-info" class="muted"></div>
            <div id="run-mod-controls" style="display:flex; gap:6px">
              <button class="btn-ghost" type="button" onclick="toggleAllRunMods(true)">Rozbalit moduly</button>
              <button class="btn-ghost" type="button" onclick="toggleAllRunMods(false)">Sbalit moduly</button>
            </div>
          </div>
          <div id="run-container"></div>
        </div>
      </details>
    </div>

    <div class="card">
      <details class="card-details" id="bugs-registry-card" data-persist="bugs-registry-card" open>
        <summary><span>🐞 Registr bugů — docs/JIRA_BUG_REPORTS.md ({bugs["total_bugs"]})</span></summary>
        <div style="margin-top:14px">
          <div class="kpi-grid">
            <div class="kpi"><div class="kpi-val">{bugs["total_bugs"]}</div><div class="kpi-lbl">Celkem bugů</div></div>
            <div class="kpi kpi-danger"><div class="kpi-val">{sev["Critical"]}</div><div class="kpi-lbl">Critical</div></div>
            <div class="kpi kpi-danger"><div class="kpi-val">{sev["High"]}</div><div class="kpi-lbl">High</div></div>
            <div class="kpi kpi-warn"><div class="kpi-val">{sev["Medium"]}</div><div class="kpi-lbl">Medium</div></div>
            <div class="kpi"><div class="kpi-val">{sev["Low"]}</div><div class="kpi-lbl">Low</div></div>
          </div>
          <div class="filters">
            <div class="search-wrap">
              <input type="text" id="bug-search" placeholder="Hledat podle BR-xx, názvu chyby, US nebo TC...">
              <button type="button" class="search-clear" data-clear="bug-search" title="Vymazat hledaný text">×</button>
            </div>
            <select id="bug-severity">
              <option value="">Všechny závažnosti</option>
              <option value="Critical">Critical</option>
              <option value="High">High</option>
              <option value="Medium">Medium</option>
              <option value="Low">Low</option>
            </select>
            <select id="bug-module">
              <option value="">Všechny moduly</option>
              <option value="AUTH">AUTH</option>
              <option value="CRS">CRS</option>
              <option value="ENR">ENR</option>
              <option value="LEC">LEC</option>
              <option value="NAV">NAV</option>
              <option value="PRF">PRF</option>
              <option value="SEC">SEC</option>
            </select>
            <select id="bug-us">
              <option value="">Všechny US</option>
              {bug_us_options_html}
            </select>
            <button type="button" class="btn-reset-filters" id="reset-bug-filters" title="Zrušit všechny aktivní filtry v Registru bugů">✕ Zrušit filtry</button>
          </div>
          <div id="bug-count-info" class="muted" style="margin-bottom:8px"></div>
          <table class="tbl">
            <thead><tr><th>ID</th><th>Modul</th><th>Název</th><th>Závažnost</th><th>Priorita</th><th>US</th><th>TC</th><th>Stav</th></tr></thead>
            <tbody id="bug-tbody"></tbody>
          </table>

          <details class="sub-details" data-persist="bugs-production" style="margin-top:14px">
            <summary>Chyby uniklé do produkce (docs/production_bugs.json · aktualizováno {esc(prod["last_updated"])})</summary>
            <div style="margin-top:10px">{prod_html}</div>
          </details>
        </div>
      </details>
    </div>
  </section>

  <!-- 3. KVALITA TESTŮ (JÁDRO) -->
  <section class="tab-panel" id="tab-quality">
    <div class="kpi-grid">
      <div class="kpi">
        <div class="kpi-val">{coverage["total_stories"]}</div>
        <div class="kpi-lbl">User Stories</div>
        <div class="kpi-sub">{coverage["us_coverage_pct"]}% plně pokryto</div>
      </div>
      <div class="kpi">
        <div class="kpi-val">{coverage["total_tcs"]}</div>
        <div class="kpi-lbl">Test Casů (TC)</div>
        <div class="kpi-sub">{coverage["tc_coverage_pct"]}% automatizováno</div>
      </div>
      <div class="kpi">
        <div class="kpi-val">{total_tests}</div>
        <div class="kpi-lbl">Automatizovaných testů</div>
        <div class="kpi-sub">Ø {avg_assertions} assertů / test</div>
      </div>
      <div class="kpi kpi-ok">
        <div class="kpi-val">{total_assertions}</div>
        <div class="kpi-lbl">Asserty celkem</div>
        <div class="kpi-sub">{quality["expect_assertions"]} expect() · {quality["python_assertions"]} assert</div>
      </div>
      <div class="kpi {'kpi-ok' if loc_frag == 0 else 'kpi-warn'}">
        <div class="kpi-val">{res_pct}%</div>
        <div class="kpi-lbl">Odolné lokátory</div>
        <div class="kpi-sub">{loc_res}/{quality["total_locators"]} · střední: {loc_med} · křehké: {loc_frag}</div>
      </div>
      <div class="kpi {'kpi-ok' if issues_total == 0 else 'kpi-danger'}">
        <div class="kpi-val">{issues_total}</div>
        <div class="kpi-lbl">Nálezy kvality + křehké</div>
        <div class="kpi-sub">asserty / wait / POM / lokátory</div>
      </div>
    </div>

    <div class="card">
      <h2>
        <span>Nálezy kvality &amp; křehké lokátory</span>
        <span class="muted" style="font-weight:400">Rozklikni položku pro detail se soubor:řádek</span>
      </h2>
      {findings_groups_html}
    </div>

    <div class="card">
      <h2>Lokátory v projektu (pages/ &amp; tests/)</h2>
      <div class="bar-row">
        <div class="bar-label"><span>✅ Odolné (test-id, role, label, text)</span><strong>{loc_res} ({res_pct}%)</strong></div>
        <div class="bar-track"><div class="bar-fill" style="width:{res_pct}%; background:var(--ok)"></div></div>
      </div>
      <div class="bar-row">
        <div class="bar-label"><span>🟡 Střední (krátké CSS / #id / atributy)</span><strong>{loc_med} ({med_pct}%)</strong></div>
        <div class="bar-track"><div class="bar-fill" style="width:{med_pct}%; background:var(--warn)"></div></div>
      </div>
      <div class="bar-row">
        <div class="bar-label"><span>🔴 Křehké (dlouhé CSS, XPath, .first/.last/.nth)</span><strong>{loc_frag} ({frag_pct}%)</strong></div>
        <div class="bar-track"><div class="bar-fill" style="width:{frag_pct}%; background:var(--danger)"></div></div>
      </div>
      <div style="margin-top:10px">{loc_method_badges}</div>
      {medium_loc_html}
    </div>

    <div class="card">
      <details class="card-details" data-persist="qual-assert-categories">
        <summary>Rozdělení assertů podle kategorií ({total_assertions} assertů)</summary>
        <div style="margin-top:14px">{cat_html}</div>
      </details>
    </div>

    <div class="card">
      <details class="card-details" data-persist="qual-tests-catalog">
        <summary>Kompletní katalog automatizovaných testů a jejich assertů ({total_tests} testů)</summary>
        <div style="margin-top:14px">
          <div class="filters">
            <div class="search-wrap">
              <input type="text" id="filter-search" placeholder="Hledat podle TC ID, názvu testu, souboru nebo textu assertu...">
              <button type="button" class="search-clear" data-clear="filter-search" title="Vymazat hledaný text">×</button>
            </div>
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
            <select id="filter-quality">
              <option value="">Kvalita / Typ: Vše</option>
              <option value="parametrized">Parametrizované</option>
              <option value="python_assert">Jen s Python assert</option>
              <option value="low_asserts">⚠️ Málo assertů (≤ 2)</option>
            </select>
            <button type="button" class="btn-reset-filters" id="reset-test-filters" title="Zrušit všechny aktivní filtry v Katalogu testů">✕ Zrušit filtry</button>
          </div>
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:10px">
            <div id="tests-count-info" class="muted"></div>
            <div id="tests-mod-controls" style="display:flex; gap:6px">
              <button class="btn-ghost" type="button" onclick="toggleAllTestMods(true)">Rozbalit moduly</button>
              <button class="btn-ghost" type="button" onclick="toggleAllTestMods(false)">Sbalit moduly</button>
            </div>
          </div>
          <div id="tests-container"></div>
        </div>
      </details>
    </div>
  </section>

  <!-- 4. POKRYTÍ & TRASOVATELNOST (JÁDRO) -->
  <section class="tab-panel" id="tab-coverage">
    <div class="kpi-grid">
      <div class="kpi"><div class="kpi-val">{coverage["total_stories"]}</div><div class="kpi-lbl">Celkem User Stories</div></div>
      <div class="kpi kpi-ok"><div class="kpi-val">{coverage["status_counts"]["plně"]} ({coverage["us_coverage_pct"]}%)</div><div class="kpi-lbl">Plně pokryto</div></div>
      <div class="kpi kpi-warn"><div class="kpi-val">{coverage["status_counts"]["částečně"]}</div><div class="kpi-lbl">Částečně pokryto</div></div>
      <div class="kpi kpi-danger"><div class="kpi-val">{coverage["status_counts"]["chybí test"]}</div><div class="kpi-lbl">Chybí test</div></div>
      <div class="kpi"><div class="kpi-val">{coverage["status_counts"]["mimo rozsah"]}</div><div class="kpi-lbl">Mimo rozsah</div></div>
      <div class="kpi"><div class="kpi-val">{coverage["automated_tcs"]}/{coverage["total_tcs"]}</div><div class="kpi-lbl">Automatizovaných TC ({coverage["tc_coverage_pct"]}%)</div></div>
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
      <h2>
        <span>Trasovatelnost: User Stories → Test Casy → Automatizované testy</span>
        <span style="display:flex; gap:6px">
          <button class="btn-ghost" type="button" onclick="toggleAllUs(true)">Rozbalit vše</button>
          <button class="btn-ghost" type="button" onclick="toggleAllUs(false)">Sbalit vše</button>
        </span>
      </h2>
      <div class="filters">
        <div class="search-wrap">
          <input type="text" id="us-search" placeholder="Hledat podle US-xx, názvu nebo TC-xx...">
          <button type="button" class="search-clear" data-clear="us-search" title="Vymazat hledaný text">×</button>
        </div>
        <select id="us-module">
          <option value="">Všechny moduly</option>
          <option value="AUTH">AUTH</option>
          <option value="CRS">CRS</option>
          <option value="ENR">ENR</option>
          <option value="LEC">LEC</option>
          <option value="NAV">NAV</option>
          <option value="PRF">PRF</option>
          <option value="SEC">SEC</option>
        </select>
        <button type="button" class="btn-reset-filters" id="reset-us-filters" title="Zrušit všechny aktivní filtry u User Stories">✕ Zrušit filtry</button>
      </div>
      <div id="us-list">{us_accordion_html}</div>
    </div>

    <div class="card">
      <details class="card-details" data-persist="cov-critical">
        <summary>Kritické byznysové scénáře — Smoke &amp; Security ({len(coverage["critical_tests"])})</summary>
        <div style="margin-top:12px">
          <table class="tbl">
            <thead><tr><th>TC ID</th><th>Test</th><th>Soubor : řádek</th><th>Assertů</th><th>Stav</th></tr></thead>
            <tbody>{crit_html}</tbody>
          </table>
        </div>
      </details>
    </div>
  </section>

  <!-- 5. PROJEKT & AGENT (ROZŠÍŘENÍ / OBHAJOBA) -->
  <section class="tab-panel" id="tab-project">
    <div class="card">
      <h2>📋 Historie generování (docs/run.log)</h2>
      <p style="margin-top:0"><strong>Poslední záznam:</strong> <code class="code-sm">{esc(last_log_entry)}</code></p>
      <details class="sub-details" data-persist="proj-runlog">
        <summary>Posledních {len(recent_logs)} záznamů v run.log</summary>
        <ul class="compact-list" style="margin-top:8px">{recent_logs_html}</ul>
      </details>
    </div>

    <div class="card">
      <h2>🤖 Agentická vrstva (.agents/) — Hooky, Sub-agenti &amp; Skilly</h2>
      <table class="tbl" style="margin-bottom:14px">
        <thead><tr><th>Lifecycle Hook</th><th>Stav</th><th>Event</th><th>Co hlídá</th></tr></thead>
        <tbody>{hook_rows}</tbody>
      </table>
      <details class="sub-details" data-persist="proj-subagents" style="margin-bottom:10px">
        <summary>Sub-agenti ({len(agentic["subagents"])})</summary>
        <div style="margin-top:10px">
          <table class="tbl"><thead><tr><th>Sub-agent</th><th>Nástroje</th><th>Účel</th></tr></thead><tbody>{subagent_rows}</tbody></table>
        </div>
      </details>
      <details class="sub-details" data-persist="proj-skills">
        <summary>Skilly ({len(agentic["skills"])})</summary>
        <div style="margin-top:10px">
          <table class="tbl"><thead><tr><th>Skill</th><th>Popis</th></tr></thead><tbody>{skill_rows}</tbody></table>
        </div>
      </details>
    </div>

    <div class="grid-2">
      <div class="card">
        <h2>Tech Stack &amp; Git stav</h2>
        <p><strong>Python:</strong> <code>{esc(project["requires_python"])}</code> &nbsp;|&nbsp; <strong>Větev:</strong> <code>{esc(project["branch"])}</code></p>
        <p><strong>Závislosti:</strong><br>{deps_html}</p>
        <p><strong>Poslední commit:</strong><br><code class="code-sm">{esc(project["last_commit"])}</code></p>
        <details class="sub-details" data-persist="proj-uncommitted">
          <summary>Necommitnuté změny ({len(project["uncommitted"])})</summary>
          <div style="margin-top:8px">{uncommitted_html}</div>
        </details>
      </div>
      <div class="card">
        <h2>Testovací soubory &amp; Dokumentace</h2>
        <details class="sub-details" data-persist="proj-testfiles" open style="margin-bottom:10px">
          <summary>Testovací soubory v tests/ ({len(quality["test_files"])})</summary>
          <div style="margin-top:8px">
            <table class="tbl"><thead><tr><th>Soubor</th><th>Testů</th><th>Assertů</th></tr></thead><tbody>{test_file_rows}</tbody></table>
          </div>
        </details>
        <details class="sub-details" data-persist="proj-docs">
          <summary>Dokumentace v repozitáři ({len(project["docs_files"])})</summary>
          <div style="margin-top:8px">
            <table class="tbl"><thead><tr><th>Soubor</th><th>Velikost</th></tr></thead><tbody>{docs_rows}</tbody></table>
          </div>
        </details>
      </div>
    </div>
  </section>
</div>

<script>
const TESTS_DATA = {tests_json};
const RUNS_DATA = {runs_json};
const BUGS_DATA = {bugs_json};
const QA_SUMMARY_TEXT = {qa_summary_json};
const MODULE_NAMES = {module_names_json};
const MODULE_ORDER = ["AUTH", "CRS", "ENR", "LEC", "NAV", "PRF", "SEC", "OTHER"];
const STORE_KEY = "qa_dashboard_state_v2";

function loadState() {{
  try {{ return JSON.parse(localStorage.getItem(STORE_KEY) || "{{}}"); }} catch {{ return {{}}; }}
}}
function saveState(patch) {{
  const st = Object.assign(loadState(), patch);
  try {{ localStorage.setItem(STORE_KEY, JSON.stringify(st)); }} catch {{}}
}}
function escHtml(s) {{
  return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
}}

// Záložky
const tabBtns = document.querySelectorAll(".tab-btn");
const tabPanels = document.querySelectorAll(".tab-panel");
function activateTab(tabId) {{
  const exists = Array.from(tabBtns).some(b => b.dataset.tab === tabId);
  const target = exists ? tabId : "overview";
  tabBtns.forEach(b => b.classList.toggle("active", b.dataset.tab === target));
  tabPanels.forEach(p => p.classList.toggle("active", p.id === "tab-" + target));
  saveState({{ activeTab: target }});
}}
tabBtns.forEach(b => b.addEventListener("click", () => activateTab(b.dataset.tab)));

// Přepínač run.log v hlavičce
const runlogBtn = document.getElementById("toggle-runlog");
const runlogDrawer = document.getElementById("runlog-drawer");
runlogBtn.addEventListener("click", () => runlogDrawer.classList.toggle("open"));

// Kopírování stručného QA souhrnu do schránky
const copySummaryBtn = document.getElementById("copy-qa-summary");
copySummaryBtn.addEventListener("click", () => {{
  const done = () => {{
    copySummaryBtn.textContent = "✅ Zkopírováno!";
    setTimeout(() => {{ copySummaryBtn.textContent = "📤 Kopírovat QA souhrn"; }}, 2500);
  }};
  if (navigator.clipboard && navigator.clipboard.writeText) {{
    navigator.clipboard.writeText(QA_SUMMARY_TEXT).then(done).catch(() => {{
      const ta = document.createElement("textarea");
      ta.value = QA_SUMMARY_TEXT;
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      document.body.removeChild(ta);
      done();
    }});
  }} else {{
    const ta = document.createElement("textarea");
    ta.value = QA_SUMMARY_TEXT;
    document.body.appendChild(ta);
    ta.select();
    document.execCommand("copy");
    document.body.removeChild(ta);
    done();
  }}
}});

// Kliknutí na řádek v Matici modulů -> přepne do Běhu s filtrem modulu
function jumpToModuleRuns(mod) {{
  document.getElementById("run-module").value = mod;
  document.getElementById("run-status").value = "all";
  document.getElementById("run-speed").value = "default";
  document.getElementById("runs-detail-card").open = true;
  renderRuns();
  activateTab("runs");
}}

// Akční banner -> přepne rovnou na pády k prověření
function openActionFailures(mode) {{
  document.getElementById("run-search").value = "";
  document.getElementById("run-module").value = "";
  document.getElementById("run-speed").value = "default";
  document.getElementById("run-status").value = mode;
  document.getElementById("runs-detail-card").open = true;
  renderRuns();
  activateTab("runs");
  document.getElementById("runs-detail-card").scrollIntoView({{ behavior: "smooth", block: "start" }});
}}

// Kliknutí na BR-xx u testu -> rozbalí Registr bugů, odscrolluje na bug a výrazně ho zvýrazní na 15 s
let bugHighlightTimer = null;
function jumpToBug(brId) {{
  const regCard = document.getElementById("bugs-registry-card");
  regCard.open = true;
  bSearch.value = "";
  bSev.value = "";
  bMod.value = "";
  bUs.value = "";
  renderBugs();
  setTimeout(() => {{
    document.querySelectorAll(".row-highlight").forEach(el => el.classList.remove("row-highlight"));
    if (bugHighlightTimer) clearTimeout(bugHighlightTimer);
    const row = document.getElementById("bug-row-" + brId);
    if (row) {{
      row.scrollIntoView({{ behavior: "smooth", block: "center" }});
      void row.offsetWidth;
      row.classList.add("row-highlight");
      bugHighlightTimer = setTimeout(() => row.classList.remove("row-highlight"), 15000);
    }}
  }}, 60);
}}

// Kliknutí na US-xx kdekoli -> přepne do Pokrytí & Trasovatelnost, rozbalí US a zvýrazní na 15 s
let usHighlightTimer = null;
function jumpToUs(usId) {{
  usSearch.value = "";
  usMod.value = "";
  filterUs();
  activateTab("coverage");
  setTimeout(() => {{
    document.querySelectorAll(".us-highlight").forEach(el => el.classList.remove("us-highlight"));
    if (usHighlightTimer) clearTimeout(usHighlightTimer);
    const card = document.getElementById("us-card-" + usId);
    if (card) {{
      card.open = true;
      if (card.dataset.persist) saveDetailState(card.dataset.persist, true);
      card.scrollIntoView({{ behavior: "smooth", block: "center" }});
      card.classList.add("us-highlight");
      usHighlightTimer = setTimeout(() => card.classList.remove("us-highlight"), 15000);
    }}
  }}, 60);
}}

// Kliknutí na TC-xx v Registru bugů -> vyfiltruje související testy v Detailu běhu
function jumpToTcInRuns(tcId) {{
  rSearch.value = tcId;
  rStatus.value = "all";
  rMod.value = "";
  rSpeed.value = "default";
  document.getElementById("runs-detail-card").open = true;
  renderRuns();
  activateTab("runs");
  setTimeout(() => {{
    document.getElementById("runs-detail-card").scrollIntoView({{ behavior: "smooth", block: "start" }});
  }}, 60);
}}

// --- 2. FILTROVÁNÍ DETAILU BĚHU (SESKUPENO PODLE MODULŮ NEBO ŽEBŘÍČEK RYCHLOSTI) ---
const rSearch = document.getElementById("run-search");
const rStatus = document.getElementById("run-status");
const rMod = document.getElementById("run-module");
const rSpeed = document.getElementById("run-speed");
const rContainer = document.getElementById("run-container");
const rInfo = document.getElementById("run-count-info");
const rModControls = document.getElementById("run-mod-controls");

function renderRunRow(item) {{
  const isFail = item.outcome === "failed" || item.outcome === "error";
  const bcls = item.outcome === "passed" ? "badge-ok" : (isFail ? "badge-danger" : "badge-warn");
  const flakyTag = item.is_flaky ? ' <span class="badge badge-warn">flaky</span>' : "";
  let bugHtml = '<span class="muted">—</span>';
  if (item.bugs.length > 0) {{
    bugHtml = item.bugs.map(b => {{
      const scls = (b.severity === "Critical" || b.severity === "High") ? "badge-danger" : "badge-warn";
      return `<button type="button" class="badge ${{scls}} badge-btn" style="margin:2px 4px 2px 0" onclick="jumpToBug('${{escHtml(b.id)}}')" title="${{escHtml(b.title)}} (kliknutím skočíš na bug)">${{escHtml(b.id)}} ↗</button>`;
    }}).join("");
  }} else if (isFail) {{
    bugHtml = item.is_flaky
      ? '<span class="badge badge-warn">⚠️ Flaky bez BR-xx</span>'
      : '<span class="badge badge-danger">🚨 K prověření (bez BR-xx)</span>';
  }}
  const durCls = item.duration_sec >= 5 ? "badge-danger" : (item.duration_sec >= 3 ? "badge-warn" : "badge-muted");
  const usBtn = item.us_id
    ? ` <button type="button" class="badge-link" onclick="jumpToUs('${{escHtml(item.us_id)}}')" title="Zobrazit User Story ${{escHtml(item.us_id)}} v Pokrytí &amp; Trasovatelnosti">${{escHtml(item.us_id)}} ↗</button>`
    : "";
  const errHtml = (isFail && item.error_summary)
    ? `<details class="err-details" data-persist="err-${{escHtml(item.nodeid)}}"><summary>📋 Důvod pádu</summary><pre class="err-pre">${{escHtml(item.error_summary)}}</pre></details>`
    : "";
  return `<tr>
    <td><strong>${{escHtml(item.func_name)}}</strong>${{flakyTag}}<br><span class="muted">${{escHtml(item.tc_id)}}</span>${{usBtn}} <span class="muted">· ${{escHtml(item.file)}}</span>${{errHtml}}</td>
    <td><span class="badge ${{bcls}}">${{escHtml(item.outcome)}}</span></td>
    <td><span class="badge ${{durCls}}">${{escHtml(item.duration_fmt)}}</span></td>
    <td>${{bugHtml}}</td>
  </tr>`;
}}

function renderRuns() {{
  const q = rSearch.value.trim().toLowerCase();
  const st = rStatus.value;
  const mod = rMod.value;
  const spd = rSpeed.value;
  saveState({{ rSearch: q, rStatus: st, rMod: mod, rSpeed: spd }});

  let list = RUNS_DATA.filter(item => {{
    const isFail = item.outcome === "failed" || item.outcome === "error";
    if (st === "failed_action" && (!isFail || item.bugs.length > 0 || item.is_flaky)) return false;
    if (st === "failed" && !isFail) return false;
    if (st === "failed_no_bug" && (!isFail || item.bugs.length > 0)) return false;
    if (st === "failed_with_bug" && (!isFail || item.bugs.length === 0)) return false;
    if (st === "passed" && item.outcome !== "passed") return false;
    if (st === "flaky" && !item.is_flaky) return false;
    if (mod && item.module !== mod) return false;
    if (spd === "gt3" && item.duration_sec < 3) return false;
    if (spd === "gt5" && item.duration_sec < 5) return false;
    if (q) {{
      const bugText = item.bugs.map(b => b.id + " " + b.title).join(" ");
      const hay = (item.nodeid + " " + item.tc_id + " " + item.module + " " + bugText).toLowerCase();
      if (!hay.includes(q)) return false;
    }}
    return true;
  }});

  rInfo.textContent = `Zobrazeno ${{list.length}} z ${{RUNS_DATA.length}} spuštěných testů`;

  if (list.length === 0) {{
    rModControls.style.display = "none";
    rContainer.innerHTML = '<div class="empty-info">Žádné testy neodpovídají zvolenému filtru.</div>';
    syncFilterIndicators();
    return;
  }}

  // Při řazení od nejpomalejších zobrazit plochý žebříček napříč moduly
  if (spd === "slowest" || spd === "gt3" || spd === "gt5") {{
    rModControls.style.display = "none";
    const sorted = list.slice().sort((a, b) => b.duration_sec - a.duration_sec);
    rContainer.innerHTML = `<table class="tbl"><thead><tr><th>Test / TC ID</th><th>Výsledek</th><th>Čas</th><th>Vazba na chybu (BR-xx)</th></tr></thead><tbody>${{sorted.map(renderRunRow).join("")}}</tbody></table>`;
    syncFilterIndicators();
    return;
  }}

  // Jinak seskupit podle modulů do sbalitelných bloků
  rModControls.style.display = "flex";
  const byMod = {{}};
  list.forEach(item => {{
    (byMod[item.module] = byMod[item.module] || []).push(item);
  }});
  const autoOpen = Boolean(q || mod || st !== "all");
  const blocks = MODULE_ORDER.filter(m => byMod[m] && byMod[m].length > 0).map(m => {{
    const items = byMod[m];
    const passC = items.filter(x => x.outcome === "passed").length;
    const failC = items.filter(x => x.outcome === "failed" || x.outcome === "error").length;
    const actC = items.filter(x => (x.outcome === "failed" || x.outcome === "error") && x.bugs.length === 0 && !x.is_flaky).length;
    const actBadge = actC > 0 ? `<span class="badge badge-danger">🚨 ${{actC}} k prověření</span>` : "";
    const failBadge = failC > 0 ? `<span class="badge badge-danger">🔴 ${{failC}}</span>` : "";
    return `<details class="us-accordion run-mod-acc" data-persist="run-mod-${{escHtml(m)}}" ${{autoOpen ? "open" : ""}}>
      <summary>
        <span class="us-sum-left"><strong>${{escHtml(m)}}</strong> <span class="muted">${{escHtml(MODULE_NAMES[m] || m)}}</span></span>
        <span class="us-sum-right">
          <span class="muted">${{items.length}} testů</span>
          <span class="badge badge-ok">✅ ${{passC}}</span>
          ${{failBadge}}
          ${{actBadge}}
        </span>
      </summary>
      <div class="us-body" style="padding:0">
        <table class="tbl">
          <thead><tr><th>Test / TC ID</th><th>Výsledek</th><th>Čas</th><th>Vazba na chybu (BR-xx)</th></tr></thead>
          <tbody>${{items.map(renderRunRow).join("")}}</tbody>
        </table>
      </div>
    </details>`;
  }});
  rContainer.innerHTML = blocks.join("");
  restoreOpenDetails(rContainer);
  syncFilterIndicators();
}}
function toggleAllRunMods(openState) {{
  document.querySelectorAll(".run-mod-acc").forEach(el => el.open = openState);
}}
[rSearch, rStatus, rMod, rSpeed].forEach(el => el.addEventListener("input", renderRuns));

// --- 2. FILTROVÁNÍ REGISTRU BUGŮ ---
const bSearch = document.getElementById("bug-search");
const bSev = document.getElementById("bug-severity");
const bMod = document.getElementById("bug-module");
const bUs = document.getElementById("bug-us");
const bTbody = document.getElementById("bug-tbody");
const bInfo = document.getElementById("bug-count-info");

function renderBugs() {{
  const q = bSearch.value.trim().toLowerCase();
  const sev = bSev.value;
  const mod = bMod.value;
  const us = bUs.value;
  saveState({{ bSearch: q, bSev: sev, bMod: mod, bUs: us }});

  const filtered = BUGS_DATA.filter(b => {{
    if (sev && b.severity !== sev) return false;
    if (mod && !b.module.toUpperCase().includes(mod)) return false;
    if (us && !new RegExp("\\\\b" + us + "\\\\b", "i").test(b.us)) return false;
    if (q) {{
      const hay = (b.id + " " + b.module + " " + b.title + " " + b.us + " " + (b.tc_ids || []).join(" ")).toLowerCase();
      if (!hay.includes(q)) return false;
    }}
    return true;
  }});

  bInfo.textContent = `Zobrazeno ${{filtered.length}} z ${{BUGS_DATA.length}} chyb`;
  bTbody.innerHTML = filtered.map(b => {{
    const scls = (b.severity === "Critical" || b.severity === "High") ? "badge-danger" : (b.severity === "Medium" ? "badge-warn" : "badge-muted");
    const usMatches = b.us.match(/US-\d+/gi) || [];
    const usHtml = usMatches.length
      ? Array.from(new Set(usMatches.map(u => u.toUpperCase()))).map(u =>
          `<button type="button" class="badge-link" style="margin:1px 2px" onclick="jumpToUs('${{escHtml(u)}}')" title="Zobrazit ${{escHtml(u)}} v Pokrytí">${{escHtml(u)}} ↗</button>`
        ).join(" ")
      : escHtml(b.us);
    const tcs = b.tc_ids || [];
    let tcHtml = '<span class="muted">—</span>';
    if (tcs.length > 0) {{
      const visible = tcs.slice(0, 3).map(tc =>
        `<button type="button" class="badge-link" style="margin:1px 2px" onclick="jumpToTcInRuns('${{escHtml(tc)}}')" title="Vyfiltrovat testy pro ${{escHtml(tc)}} v Detailu běhu">${{escHtml(tc)}} ↗</button>`
      ).join(" ");
      if (tcs.length > 3) {{
        const rest = tcs.slice(3).map(tc =>
          `<button type="button" class="badge-link" style="margin:1px 2px" onclick="jumpToTcInRuns('${{escHtml(tc)}}')" title="Vyfiltrovat testy pro ${{escHtml(tc)}} v Detailu běhu">${{escHtml(tc)}} ↗</button>`
        ).join(" ");
        tcHtml = `${{visible}} <details style="display:inline-block; margin-top:2px"><summary class="muted" style="font-size:0.75rem">+${{tcs.length - 3}} dalších</summary><div style="margin-top:3px">${{rest}}</div></details>`;
      }} else {{
        tcHtml = visible;
      }}
    }}
    return `<tr id="bug-row-${{escHtml(b.id)}}">
      <td><strong>${{escHtml(b.id)}}</strong> <a href="bug_reports.html" target="_blank" title="Otevřít detailní report bugů">↗</a></td>
      <td><code>${{escHtml(b.module)}}</code></td>
      <td>${{escHtml(b.title)}}</td>
      <td><span class="badge ${{scls}}">${{escHtml(b.severity)}}</span></td>
      <td>${{escHtml(b.priority)}}</td>
      <td>${{usHtml}}</td>
      <td>${{tcHtml}}</td>
      <td>${{escHtml(b.status)}}</td>
    </tr>`;
  }}).join("") || '<tr><td colspan="8" class="muted">Žádné chyby neodpovídají filtru.</td></tr>';
  syncFilterIndicators();
}}
[bSearch, bSev, bMod, bUs].forEach(el => el.addEventListener("input", renderBugs));

// --- 3. FILTROVÁNÍ KATALOGU TESTŮ (SESKUPENO PODLE MODULŮ) ---
const fSearch = document.getElementById("filter-search");
const fMod = document.getElementById("filter-module");
const fPrio = document.getElementById("filter-priority");
const fPol = document.getElementById("filter-polarity");
const fQual = document.getElementById("filter-quality");
const testsContainer = document.getElementById("tests-container");
const countInfo = document.getElementById("tests-count-info");
const testsModControls = document.getElementById("tests-mod-controls");

function renderTestRow(t) {{
  const markers = t.markers.map(m => {{
    const cls = m === "xfail" ? "badge-warn" : (m === "smoke" ? "badge-ok" : "badge-muted");
    return `<span class="badge ${{cls}}">${{escHtml(m)}}</span>`;
  }}).join(" ");
  const assertsHtml = t.assertions.length
    ? `<ol class="assert-list">${{t.assertions.map(a => `<li><span class="badge badge-muted">${{escHtml(a.category)}}</span> <code>:${{a.line}}</code> <code class="code-sm">${{escHtml(a.code)}}</code></li>`).join("")}}</ol>`
    : `<div class="muted">Žádné asserty</div>`;
  const persistKey = "test-item-" + t.file + ":" + t.line;
  const usBtn = t.us_id
    ? `<br><button type="button" class="badge-link" style="margin-top:3px" onclick="jumpToUs('${{escHtml(t.us_id)}}')" title="Zobrazit User Story ${{escHtml(t.us_id)}} v Pokrytí &amp; Trasovatelnosti">${{escHtml(t.us_id)}} ↗</button>`
    : "";
  return `<tr>
    <td><strong>${{escHtml(t.tc_id)}}</strong>${{usBtn}}</td>
    <td><details data-persist="${{escHtml(persistKey)}}"><summary>${{escHtml(t.name)}}</summary><div class="muted" style="margin-top:4px">${{escHtml(t.doc)}}</div>${{assertsHtml}}</details></td>
    <td><code>${{escHtml(t.file)}}:${{t.line}}</code></td>
    <td>${{markers}}</td>
    <td><strong>${{t.assertion_count}}</strong></td>
  </tr>`;
}}

function renderTests() {{
  const q = fSearch.value.trim().toLowerCase();
  const mod = fMod.value;
  const prio = fPrio.value;
  const pol = fPol.value;
  const qual = fQual.value;
  saveState({{ q, mod, prio, pol, qual }});

  const filtered = TESTS_DATA.filter(t => {{
    if (mod && t.module !== mod) return false;
    if (prio === "smoke" && !t.is_smoke) return false;
    if (prio === "regression" && !t.is_regression) return false;
    if (prio === "xfail" && !t.is_xfail) return false;
    if (pol && t.polarity !== pol) return false;
    if (qual === "parametrized" && !t.is_parametrized) return false;
    if (qual === "python_assert" && !t.assertions.some(a => a.kind === "python_assert")) return false;
    if (qual === "low_asserts" && t.assertion_count > 2) return false;
    if (q) {{
      const hay = (t.tc_id + " " + t.name + " " + t.file + " " + t.doc + " " + t.assertions.map(a => a.code + " " + a.category).join(" ")).toLowerCase();
      if (!hay.includes(q)) return false;
    }}
    return true;
  }});

  countInfo.textContent = `Zobrazeno ${{filtered.length}} z ${{TESTS_DATA.length}} testů`;
  if (filtered.length === 0) {{
    testsModControls.style.display = "none";
    testsContainer.innerHTML = '<div class="empty-info">Žádné testy neodpovídají zvolenému filtru.</div>';
    syncFilterIndicators();
    return;
  }}

  testsModControls.style.display = "flex";
  const byMod = {{}};
  filtered.forEach(t => {{ (byMod[t.module] = byMod[t.module] || []).push(t); }});
  const autoOpen = Boolean(q || mod || prio || pol || qual);
  const blocks = MODULE_ORDER.filter(m => byMod[m] && byMod[m].length > 0).map(m => {{
    const items = byMod[m];
    const totalA = items.reduce((acc, x) => acc + x.assertion_count, 0);
    const avgA = (totalA / items.length).toFixed(1);
    return `<details class="us-accordion test-mod-acc" data-persist="test-mod-${{escHtml(m)}}" ${{autoOpen ? "open" : ""}}>
      <summary>
        <span class="us-sum-left"><strong>${{escHtml(m)}}</strong> <span class="muted">${{escHtml(MODULE_NAMES[m] || m)}}</span></span>
        <span class="us-sum-right">
          <span class="muted">${{items.length}} testů · ${{totalA}} assertů (Ø ${{avgA}})</span>
        </span>
      </summary>
      <div class="us-body" style="padding:0">
        <table class="tbl">
          <thead><tr><th>TC ID</th><th>Test &amp; Asserty (rozklikni)</th><th>Soubor : řádek</th><th>Markery</th><th>Assertů</th></tr></thead>
          <tbody>${{items.map(renderTestRow).join("")}}</tbody>
        </table>
      </div>
    </details>`;
  }});
  testsContainer.innerHTML = blocks.join("");
  restoreOpenDetails(testsContainer);
  syncFilterIndicators();
}}
function toggleAllTestMods(openState) {{
  document.querySelectorAll(".test-mod-acc").forEach(el => {{
    el.open = openState;
    if (el.dataset.persist) saveDetailState(el.dataset.persist, openState);
  }});
}}
[fSearch, fMod, fPrio, fPol, fQual].forEach(el => el.addEventListener("input", renderTests));

// --- PERSISTENCE ROZBALENÝCH <details> PŘI AUTO-REFRESHI ---
let isRestoringDetails = false;
function saveDetailState(key, isOpen) {{
  const st = loadState();
  const map = Object.assign({{}}, st.openDetails || {{}});
  map[key] = Boolean(isOpen);
  saveState({{ openDetails: map }});
}}
function restoreOpenDetails(scopeEl) {{
  const map = (loadState().openDetails) || {{}};
  isRestoringDetails = true;
  (scopeEl || document).querySelectorAll("details[data-persist]").forEach(el => {{
    const k = el.dataset.persist;
    if (Object.prototype.hasOwnProperty.call(map, k)) {{
      el.open = Boolean(map[k]);
    }}
  }});
  isRestoringDetails = false;
}}
document.addEventListener("toggle", (ev) => {{
  if (isRestoringDetails) return;
  const el = ev.target;
  if (el && el.tagName === "DETAILS" && el.dataset && el.dataset.persist) {{
    saveDetailState(el.dataset.persist, el.open);
  }}
}}, true);

// --- 4. FILTROVÁNÍ A ROZBALOVÁNÍ TRASOVATELNOSTI US ---
const usSearch = document.getElementById("us-search");
const usMod = document.getElementById("us-module");
function filterUs() {{
  const q = usSearch.value.trim().toLowerCase();
  const mod = usMod.value;
  document.querySelectorAll(".us-accordion:not(.run-mod-acc):not(.test-mod-acc)").forEach(el => {{
    const matchMod = !mod || el.dataset.module === mod;
    const matchQ = !q || el.dataset.search.includes(q);
    el.style.display = (matchMod && matchQ) ? "" : "none";
  }});
  syncFilterIndicators();
}}
[usSearch, usMod].forEach(el => el.addEventListener("input", filterUs));
function toggleAllUs(openState) {{
  document.querySelectorAll(".us-accordion:not(.run-mod-acc):not(.test-mod-acc)").forEach(el => {{
    if (el.style.display !== "none") {{
      el.open = openState;
      if (el.dataset.persist) saveDetailState(el.dataset.persist, openState);
    }}
  }});
}}

// Pomocná funkce pro zvýraznění aktivních filtrů, zobrazení křížku × a tlačítka "Zrušit filtry"
function syncFilterIndicators() {{
  document.querySelectorAll(".search-clear").forEach(btn => {{
    const inp = document.getElementById(btn.dataset.clear);
    if (inp) btn.classList.toggle("visible", inp.value.length > 0);
  }});
  const mark = (el, active) => el && el.classList.toggle("filter-active", Boolean(active));

  const runHas = Boolean(rSearch.value.trim() || rStatus.value !== "all" || rMod.value || rSpeed.value !== "default");
  mark(rSearch, rSearch.value.trim());
  mark(rStatus, rStatus.value !== "all");
  mark(rMod, rMod.value);
  mark(rSpeed, rSpeed.value !== "default");
  document.getElementById("reset-run-filters").classList.toggle("visible", runHas);

  const bugHas = Boolean(bSearch.value.trim() || bSev.value || bMod.value || bUs.value);
  mark(bSearch, bSearch.value.trim());
  mark(bSev, bSev.value);
  mark(bMod, bMod.value);
  mark(bUs, bUs.value);
  document.getElementById("reset-bug-filters").classList.toggle("visible", bugHas);

  const testHas = Boolean(fSearch.value.trim() || fMod.value || fPrio.value || fPol.value || fQual.value);
  mark(fSearch, fSearch.value.trim());
  mark(fMod, fMod.value);
  mark(fPrio, fPrio.value);
  mark(fPol, fPol.value);
  mark(fQual, fQual.value);
  document.getElementById("reset-test-filters").classList.toggle("visible", testHas);

  const usHas = Boolean(usSearch.value.trim() || usMod.value);
  mark(usSearch, usSearch.value.trim());
  mark(usMod, usMod.value);
  document.getElementById("reset-us-filters").classList.toggle("visible", usHas);
}}

document.querySelectorAll(".search-clear").forEach(btn => {{
  btn.addEventListener("click", () => {{
    const inp = document.getElementById(btn.dataset.clear);
    if (!inp) return;
    inp.value = "";
    inp.dispatchEvent(new Event("input", {{ bubbles: true }}));
    inp.focus();
  }});
}});

document.getElementById("reset-run-filters").addEventListener("click", () => {{
  rSearch.value = "";
  rStatus.value = "all";
  rMod.value = "";
  rSpeed.value = "default";
  renderRuns();
}});
document.getElementById("reset-bug-filters").addEventListener("click", () => {{
  bSearch.value = "";
  bSev.value = "";
  bMod.value = "";
  bUs.value = "";
  renderBugs();
}});
document.getElementById("reset-test-filters").addEventListener("click", () => {{
  fSearch.value = "";
  fMod.value = "";
  fPrio.value = "";
  fPol.value = "";
  fQual.value = "";
  renderTests();
}});
document.getElementById("reset-us-filters").addEventListener("click", () => {{
  usSearch.value = "";
  usMod.value = "";
  filterUs();
}});

// Obnovení uloženého stavu po auto-refreshi
const initial = loadState();
if (initial.activeTab) activateTab(initial.activeTab);
if (initial.rSearch) rSearch.value = initial.rSearch;
if (initial.rStatus) rStatus.value = initial.rStatus;
if (initial.rMod) rMod.value = initial.rMod;
if (initial.rSpeed) rSpeed.value = initial.rSpeed;
if (initial.bSearch) bSearch.value = initial.bSearch;
if (initial.bSev) bSev.value = initial.bSev;
if (initial.bMod) bMod.value = initial.bMod;
if (initial.bUs) bUs.value = initial.bUs;
if (initial.q) fSearch.value = initial.q;
if (initial.mod) fMod.value = initial.mod;
if (initial.prio) fPrio.value = initial.prio;
if (initial.pol) fPol.value = initial.pol;
if (initial.qual) fQual.value = initial.qual;
renderRuns();
renderBugs();
renderTests();
filterUs();
restoreOpenDetails(document);
if (typeof initial.scrollY === "number" && initial.scrollY > 0) {{
  requestAnimationFrame(() => window.scrollTo(0, initial.scrollY));
}}

// Auto-refresh po 10 sekundách (uchovává rozbalené sekce i scroll, pauzne při psaní do filtru)
let paused = Boolean(initial.paused);
let remaining = 10;
const stEl = document.getElementById("refresh-status");
const toggleBtn = document.getElementById("toggle-refresh");
const manualBtn = document.getElementById("manual-refresh");

function reloadKeepingScroll() {{
  saveState({{ scrollY: window.scrollY }});
  location.reload();
}}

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
manualBtn.addEventListener("click", reloadKeepingScroll);
updateRefreshUi();

setInterval(() => {{
  if (paused) return;
  const activeTag = document.activeElement ? document.activeElement.tagName : "";
  if (activeTag === "INPUT" || activeTag === "SELECT") return;
  remaining -= 1;
  if (remaining <= 0) {{
    reloadKeepingScroll();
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
    bugs = analyze_bugs(root)
    runs = analyze_test_runs(root, bugs)
    module_matrix = build_module_matrix(quality, coverage, runs, bugs)
    project = analyze_project(root)
    agentic = analyze_agentic_layer(root)

    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    summary = (
        f"tests={quality['total_tests']} asserts={quality['total_assertions']} "
        f"us={coverage['status_counts']['plně']}/{coverage['total_stories']}_full "
        f"bugs={bugs['total_bugs']} status=OK"
    )
    last_log, recent_logs = append_run_log(root / "docs" / "run.log", trigger=trigger, summary=summary)

    html_content = render_html(
        generated_at=generated_at,
        last_log_entry=last_log,
        recent_logs=recent_logs,
        quality=quality,
        coverage=coverage,
        runs=runs,
        bugs=bugs,
        module_matrix=module_matrix,
        project=project,
        agentic=agentic,
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html_content, encoding="utf-8")

    summary_payload = {
        "generated_at": generated_at,
        "output": str(output_path),
        "trigger": trigger,
        "quality": {
            "total_tests": quality["total_tests"],
            "total_assertions": quality["total_assertions"],
            "expect_assertions": quality["expect_assertions"],
            "python_assertions": quality["python_assertions"],
            "xfail_tests": quality["xfail_tests"],
            "positive_tests": quality["positive_tests"],
            "negative_tests": quality["negative_tests"],
            "assertion_categories": quality["assertion_categories"],
            "locator_tiers": quality["locator_tiers"],
            "findings": {
                "empty_or_useless_assertions": quality["empty_or_useless_assertions"],
                "tests_without_assertions": quality["tests_without_assertions"],
                "hard_waits": quality["hard_waits"],
                "direct_test_locators": quality["direct_test_locators"],
                "fragile_locators": quality["fragile_locators"],
            },
        },
        "coverage": {
            "total_stories": coverage["total_stories"],
            "status_counts": coverage["status_counts"],
            "us_coverage_pct": coverage["us_coverage_pct"],
            "total_tcs": coverage["total_tcs"],
            "automated_tcs": coverage["automated_tcs"],
            "tc_coverage_pct": coverage["tc_coverage_pct"],
        },
        "runs": {
            "last_run_timestamp": (runs["last_run"] or {}).get("timestamp"),
            "failed_with_bug": runs["failed_with_bug"],
            "failed_without_bug": runs["failed_without_bug"],
            "failed_action_needed": runs["failed_action_needed"],
            "flaky_tests": runs["flaky_tests"],
        },
        "bugs": {
            "total_bugs": bugs["total_bugs"],
            "severity_counts": bugs.get("severity_counts", {}),
        },
    }

    return {
        "output": str(output_path),
        "tests": quality["total_tests"],
        "assertions": quality["total_assertions"],
        "stories_full": coverage["status_counts"]["plně"],
        "stories_total": coverage["total_stories"],
        "bugs": bugs["total_bugs"],
        "summary_json": summary_payload,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Generátor dynamického QA HTML přehledu.")
    parser.add_argument("--root", default="", help="Kořenový adresář projektu (výchozí: automaticky).")
    parser.add_argument("--output", default="docs/test_assertions_dashboard.html", help="Výstupní HTML soubor.")
    parser.add_argument("--trigger", default="manual", help="Spouštěč běhu pro zápis do docs/run.log.")
    parser.add_argument("--quiet", action="store_true", help="Nevypisovat shrnutí na stdout.")
    parser.add_argument(
        "--json",
        action="store_true",
        help="Vypíše strukturované JSON shrnutí (metriky, nálezy soubor:řádek, pokrytí, běh, chyby) na stdout.",
    )
    args = parser.parse_args()

    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parents[3]
    out = Path(args.output)
    if not out.is_absolute():
        out = root / out

    info = generate_dashboard(root, out, trigger=args.trigger)
    if args.json:
        print(json.dumps(info["summary_json"], ensure_ascii=False, indent=2))
    elif not args.quiet:
        print(
            f"[test_assertions_dashboard] Vygenerováno {info['output']} "
            f"(testů: {info['tests']}, assertů: {info['assertions']}, "
            f"US plně: {info['stories_full']}/{info['stories_total']}, chyb: {info['bugs']})"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
