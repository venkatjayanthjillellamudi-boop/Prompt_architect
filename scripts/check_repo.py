"""Validate repository structure and evaluation fixture integrity (stdlib only)."""
from __future__ import annotations

import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md", "SKILL.md", "LICENSE", "docs/architecture.md",
    "examples/educational-video.md", "examples/software-improvement.md",
    "evals/README.md", "evals/cases.json",
    "scripts/check_repo.py", "tests/test_check_repo.py",
)
MODES = {"discover", "quick", "audit", "tutor"}


def validate_cases(data: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict) or data.get("version") != 1 or not isinstance(data.get("cases"), list):
        return ["Expected version 1 and a cases array"]
    cases = data["cases"]
    if not cases:
        return ["No evaluation cases"]
    seen: set[str] = set()
    modes: set[str] = set()
    for index, case in enumerate(cases):
        prefix = f"case {index + 1}"
        if not isinstance(case, dict):
            errors.append(f"{prefix}: expected object")
            continue
        identifier = case.get("id")
        if not isinstance(identifier, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", identifier):
            errors.append(f"{prefix}: invalid id")
        elif identifier in seen:
            errors.append(f"{prefix}: duplicate id {identifier}")
        else:
            seen.add(identifier)
        mode = case.get("mode")
        if not isinstance(mode, str) or mode not in MODES:
            errors.append(f"{prefix}: invalid mode")
        else:
            modes.add(mode)
        if not isinstance(case.get("input"), str) or not case["input"].strip():
            errors.append(f"{prefix}: input must be nonblank text")
        for field in ("checks", "critical"):
            values = case.get(field)
            if not isinstance(values, list) or not values or any(not isinstance(v, str) or not v.strip() for v in values):
                errors.append(f"{prefix}: {field} must be nonempty list of nonblank strings")
            elif len(set(values)) != len(values):
                errors.append(f"{prefix}: duplicate {field}")
    if modes != MODES:
        errors.append("Evaluation cases must cover all four modes")
    return errors


def validate_repo(root: Path = ROOT) -> list[str]:
    errors = [f"Missing or empty file: {name}" for name in REQUIRED
              if not (root / name).is_file() or (root / name).stat().st_size == 0]
    if errors:
        return errors
    skill = (root / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", skill, re.S)
    if not match or not re.search(r"^name: prompt-architect$", match[1], re.M) or not re.search(r"^description: \S.+$", match[1], re.M):
        errors.append("SKILL.md must contain name and description frontmatter")
    try:
        data = json.loads((root / "evals/cases.json").read_text(encoding="utf-8"))
        errors.extend(validate_cases(data))
    except (UnicodeError, json.JSONDecodeError) as exc:
        errors.append(f"Invalid evaluation JSON: {exc}")
    for name in ("README.md", "docs/architecture.md"):
        text = (root / name).read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^\s)]+)\)", text):
            if "://" in target or target.startswith("#"):
                continue
            if not ((root / name).parent / target.split("#")[0]).exists():
                errors.append(f"{name}: broken relative link {target}")
    return errors


if __name__ == "__main__":
    problems = validate_repo()
    if problems:
        print("\n".join(problems))
        raise SystemExit(1)
    print("PASS: required files, skill metadata, evaluation fixtures, local links")
