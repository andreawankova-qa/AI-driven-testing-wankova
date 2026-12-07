#!/usr/bin/env python3
"""PostToolUse hook pro automatickou synchronizaci docs/test_assertions_dashboard.html.

Po jakékoliv úpravě v tests/, pages/, helpers/, docs/JIRA_BUG_REPORTS.md,
docs/TEST_CASES.md, docs/production_bugs.json, .agents/ nebo po spuštění `pytest`
přes `run_command` automaticky přegeneruje QA HTML přehled a zapíše záznam do docs/run.log.
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from typing import Any

_PYTEST_CMD_RE = re.compile(r"(?:^|[\s;&|])(?:python3?\s+-m\s+)?pytest(?:\s|$)")
_PYTEST_COLLECT_ONLY_RE = re.compile(r"(?:^|\s)--(?:collect-only|co)(?:\s|$)")


def _is_pytest_run_command(cmd: str) -> bool:
    """Vrátí True, pokud příkaz spouští pytest testy (nikoli --collect-only / --co)."""
    if "generate_test_assertions_html.py" in cmd:
        return False
    if not _PYTEST_CMD_RE.search(cmd):
        return False
    if _PYTEST_COLLECT_ONLY_RE.search(cmd):
        return False
    return True

WATCHED_PREFIXES = (
    "tests/",
    "pages/",
    "helpers/",
    ".agents/agents/",
    ".agents/skills/",
)

WATCHED_EXACT = {
    "docs/JIRA_BUG_REPORTS.md",
    "docs/TEST_CASES.md",
    "docs/production_bugs.json",
    "pyproject.toml",
    ".agents/hooks.json",
}

IGNORED_EXACT = {
    "docs/test_assertions_dashboard.html",
    "docs/run.log",
    "docs/test_runs_history.json",
}


def _get_workspace_root(payload: dict[str, Any]) -> Path:
    for raw in payload.get("workspacePaths") or []:
        if raw:
            return Path(os.path.realpath(raw))
    if payload.get("cwd"):
        return Path(os.path.realpath(payload["cwd"]))
    return Path(__file__).resolve().parents[2]


def _extract_target_path(payload: dict[str, Any]) -> str:
    tool_call = payload.get("toolCall") or {}
    args = tool_call.get("args") or {}
    if not isinstance(args, dict):
        return ""
    for key in ("Path", "TargetFile", "path", "file_path"):
        val = args.get(key)
        if isinstance(val, str) and val.strip():
            return val.strip()
    return ""


def _should_sync(target_path: str, root: Path, cwd: str | None) -> str | None:
    """Vrátí relativní cestu, pokud má změna vyvolat aktualizaci přehledu, jinak None."""
    if not target_path:
        return None

    p = Path(target_path)
    if not p.is_absolute() and cwd:
        p = Path(cwd) / p

    try:
        rel = Path(os.path.realpath(str(p))).relative_to(root).as_posix()
    except Exception:
        rel = target_path.replace("\\", "/").lstrip("./")

    if rel in IGNORED_EXACT:
        return None
    if rel in WATCHED_EXACT or "ust_podle_src" in rel:
        return rel
    if any(rel.startswith(prefix) for prefix in WATCHED_PREFIXES):
        return rel
    return None


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception as exc:
        print(f"[sync_test_assertions_html] Chyba čtení stdin JSON: {exc}", file=sys.stderr)
        print("{}")
        return 0

    if not isinstance(payload, dict):
        print("{}")
        return 0

    root = _get_workspace_root(payload)
    tool_call = payload.get("toolCall") or {}
    tool_name = tool_call.get("name", "")
    args = tool_call.get("args") or {}

    matched_rel: str | None = None
    if tool_name == "run_command":
        cmd = str(args.get("CommandLine") or args.get("command") or "")
        if _is_pytest_run_command(cmd):
            matched_rel = "pytest"
    else:
        target_path = _extract_target_path(payload)
        matched_rel = _should_sync(target_path, root, payload.get("cwd"))

    if matched_rel:
        try:
            scripts_dir = root / ".agents" / "agents" / "scripts"
            sys.path.insert(0, str(scripts_dir))
            from generate_test_assertions_html import generate_dashboard

            output_path = root / "docs" / "test_assertions_dashboard.html"
            generate_dashboard(root, output_path, trigger=f"hook:{matched_rel}")
            print(f"[sync_test_assertions_html] Aktualizován {output_path} ({matched_rel})", file=sys.stderr)
        except Exception as exc:
            print(f"[sync_test_assertions_html] Chyba generování HTML: {exc}", file=sys.stderr)

    print("{}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
