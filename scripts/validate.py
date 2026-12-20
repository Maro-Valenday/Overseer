#!/usr/bin/env python3
"""Validate the standalone Overseer instruction and configuration pack.

This validator is intentionally dependency free. It checks static contracts only;
loading or executing an agent in a client remains a separate runtime check.
"""

from __future__ import annotations

import re
import sys
import tomllib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CANONICAL = ROOT / "agents"
NATIVE = ROOT / ".codex" / "agents"


def normalize_body(value: str) -> str:
    return value.replace("\r\n", "\n").replace("\r", "\n").strip("\n")


def markdown_body(value: str) -> str:
    parts = value.split("---", 2)
    return parts[2] if len(parts) == 3 else value


def role_id(value: str) -> str | None:
    match = re.search(r"^role_id:\s*([^\s]+)\s*$", value, re.MULTILINE)
    return match.group(1) if match else None


def role_path(value: str) -> str | None:
    match = re.search(r"^role_path:\s*([^\s]+)\s*$", value, re.MULTILINE)
    return match.group(1) if match else None


def fail(errors: list[str], message: str) -> None:
    errors.append(message)
    print(f"[FAIL] {message}")


def main() -> int:
    errors: list[str] = []
    if not ROOT.is_dir():
        print(f"[FAIL] repository root is missing: {ROOT}")
        return 1

    canonical_files = {
        p.stem: p for p in CANONICAL.glob("*.md") if p.name != "AGENTS.md"
    }
    native_files = {p.stem: p for p in NATIVE.glob("*.toml")}
    duplicate_files = {
        p.stem: p for p in NATIVE.glob("*.md") if p.name != "AGENTS.md"
    }
    canonical_ids = set(canonical_files)
    native_ids = set(native_files)
    duplicate_ids = set(duplicate_files)

    required_core_roles = {
        "overseer",
        "overseer_no_orchestrator",
        "overseer_no_orchestrator_looper",
        "looper",
        "final_analyzer",
        "architecture_reviewer",
    }
    missing_core_roles = sorted(required_core_roles - canonical_ids)
    if missing_core_roles:
        fail(errors, f"required execution/review roles missing: {missing_core_roles}")
    else:
        print("[PASS] all three primary modes and required review roles are present")

    if canonical_ids == native_ids:
        print(f"[PASS] role set: {len(canonical_ids)} Markdown roles match native TOML roles")
    else:
        fail(errors, f"role set mismatch: markdown-only={sorted(canonical_ids - native_ids)}, toml-only={sorted(native_ids - canonical_ids)}")
    if canonical_ids == duplicate_ids:
        print(f"[PASS] duplicate Codex Markdown set: {len(duplicate_ids)} roles")
    else:
        fail(errors, f"duplicate Markdown set mismatch: missing={sorted(canonical_ids - duplicate_ids)}, extra={sorted(duplicate_ids - canonical_ids)}")

    for name in sorted(canonical_ids & native_ids):
        md_path = canonical_files[name]
        toml_path = native_files[name]
        duplicate_path = duplicate_files.get(name)
        md_text = md_path.read_text(encoding="utf-8")
        try:
            native = tomllib.loads(toml_path.read_text(encoding="utf-8"))
        except (tomllib.TOMLDecodeError, OSError) as exc:
            fail(errors, f"{toml_path.relative_to(ROOT)} does not parse: {exc}")
            continue
        for key in ("name", "description", "developer_instructions"):
            if not isinstance(native.get(key), str) or not native[key]:
                fail(errors, f"{toml_path.relative_to(ROOT)} is missing string key {key}")
        if native.get("name") != name:
            fail(errors, f"{toml_path.relative_to(ROOT)} name={native.get('name')!r}, expected {name!r}")
        if role_id(md_text) != name:
            fail(errors, f"{md_path.relative_to(ROOT)} role_id does not match {name!r}")
        expected_path = f"agents/{name}.md"
        if role_path(md_text) != expected_path:
            fail(errors, f"{md_path.relative_to(ROOT)} role_path={role_path(md_text)!r}, expected {expected_path!r}")
        if normalize_body(markdown_body(md_text)) != normalize_body(native.get("developer_instructions", "")):
            fail(errors, f"Markdown/TOML prompt body mismatch for {name}")
        if duplicate_path is not None:
            duplicate_text = duplicate_path.read_text(encoding="utf-8")
            if normalize_body(duplicate_text) != normalize_body(md_text):
                fail(errors, f"canonical and duplicate Markdown differ for {name}")

    mode_contracts = {
        "overseer": ["# LOOPER REVIEW", "CONTINUE", "REWORK", "COMPLETE"],
        "overseer_no_orchestrator": [
            "# MODE CONTRACT",
            "# INTERNAL FINALIZATION AUDIT",
            "# INTERNAL ARCHITECTURE REVIEW",
            "Do not launch",
        ],
        "overseer_no_orchestrator_looper": [
            "# MODE CONTRACT",
            "# INTERNAL FINALIZATION AUDIT",
            "# INTERNAL ARCHITECTURE REVIEW",
            "# INTERNAL LOOPER PHASE",
            "CONTINUE",
            "REWORK",
            "COMPLETE",
        ],
        "looper": ["# INPUTS", "# DECISION", "CONTINUE", "REWORK", "COMPLETE"],
    }
    for name, markers in mode_contracts.items():
        path = canonical_files.get(name)
        if path is None:
            continue
        body = markdown_body(path.read_text(encoding="utf-8"))
        missing_markers = [marker for marker in markers if marker.lower() not in body.lower()]
        if missing_markers:
            fail(errors, f"{path.relative_to(ROOT)} is missing mode contract markers: {missing_markers}")

    if not errors:
        print("[PASS] all TOML files parse and all role identity/prompt checks pass")

    required = [
        "README.md",
        "LICENSE",
        "CONTRIBUTING.md",
        "CHANGELOG.md",
        "docs/ARCHITECTURE.md",
        "docs/EXECUTION_MODES.md",
        "docs/INSTALLATION.md",
        "docs/AGENT_AUTHORING.md",
        "docs/INTEGRATIONS.md",
        "docs/SECURITY.md",
        "docs/PROVENANCE.md",
        "examples/basic-task-contract.yml",
        "examples/custom-adapter.md",
    ]
    missing = [path for path in required if not (ROOT / path).is_file()]
    if missing:
        fail(errors, f"required documentation/examples missing: {missing}")
    else:
        print(f"[PASS] required public documentation and examples present ({len(required)} files)")

    link_errors: list[str] = []
    for path in ROOT.rglob("*.md"):
        if any(part in {".git", ".venv", "__pycache__"} for part in path.parts):
            continue
        text = path.read_text(encoding="utf-8")
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
            target = target.strip().split("#", 1)[0]
            if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", target) or target.startswith("mailto:"):
                continue
            if not (path.parent / target).resolve().is_file():
                link_errors.append(f"{path.relative_to(ROOT)} -> {target}")
    if link_errors:
        fail(errors, f"broken relative Markdown links: {link_errors}")
    else:
        print("[PASS] relative Markdown links resolve")

    prohibited = re.compile(r"blackbird|bbdb|webezida|task_dispatcher|G:[\\/]|C:[\\/]Users", re.IGNORECASE)
    assignment_secret = re.compile(r"(?:api[_-]?key|secret|token|password)\s*[:=]\s*['\"]?[A-Za-z0-9_./+\-]{8,}", re.IGNORECASE)
    findings: list[str] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.resolve() == Path(__file__).resolve() or ".git" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        if prohibited.search(text):
            findings.append(f"prohibited coupling in {path.relative_to(ROOT)}")
        if assignment_secret.search(text):
            findings.append(f"credential-like assignment in {path.relative_to(ROOT)}")
    if findings:
        for finding in findings:
            fail(errors, finding)
    else:
        print("[PASS] no BBDB/vendor coupling, private Windows paths, task_dispatcher, or credential-like assignments")

    if errors:
        print(f"VALIDATION FAILED: {len(errors)} issue(s)")
        return 1
    print("VALIDATION PASSED: static repository checks are clean; runtime client compatibility is not measured")
    return 0


if __name__ == "__main__":
    sys.exit(main())
