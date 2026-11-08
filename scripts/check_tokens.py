#!/usr/bin/env python3
"""Check the core and every member's tokens in this repo.

Fails when:
- a token has no source, scope, owner, version or status in $extensions["com.extole.rule"];
- a status is not observed, proposed or approved;
- a reference ({core.x} or {x}) points at nothing;
- a declared text and background pair is below the contrast minimum it names.

Standard library only. Usage: python3 scripts/check_tokens.py
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ("source", "scope", "owner", "version", "status")
STATUSES = {"observed", "proposed", "approved"}
REF = re.compile(r"\{([a-z0-9.\-]+)\}")


def tokens(tree, path=()):
    for key, value in tree.items():
        if key.startswith("$") or not isinstance(value, dict):
            continue
        if "$value" in value:
            yield path + (key,), value
        else:
            yield from tokens(value, path + (key,))


def lookup(tree, dotted):
    node = tree
    for part in dotted.split("."):
        if not isinstance(node, dict) or part not in node:
            return None
        node = node[part]
    return node


def resolve(value, own, core, seen=()):
    """Follow references until a concrete value. Returns None when one is dangling."""
    if isinstance(value, str):
        match = REF.fullmatch(value)
        if match:
            name = match.group(1)
            if name in seen:
                return None
            tree, dotted = (core, name[5:]) if name.startswith("core.") else (own, name)
            target = lookup(tree, dotted)
            if not isinstance(target, dict) or "$value" not in target:
                return None
            return resolve(target["$value"], tree, core, seen + (name,))
    return value


def luminance(hex_value):
    channels = [int(hex_value[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(a, b):
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def check(path, core):
    tree = json.loads(path.read_text())
    own_core = tree if core is None else core
    problems = []
    for name, token in tokens(tree):
        label = f"{path.relative_to(ROOT)}: {'.'.join(name)}"
        rule = token.get("$extensions", {}).get("com.extole.rule")
        if rule is None:
            problems.append(f"{label} has no com.extole.rule")
            continue
        missing = [field for field in REQUIRED if not rule.get(field)]
        if missing:
            problems.append(f"{label} is missing {', '.join(missing)}")
        if rule.get("status") not in STATUSES:
            problems.append(f"{label} has status {rule.get('status')!r}")
        value = token["$value"]
        if isinstance(value, str) and name[0] != "pairs":
            for ref in REF.findall(value):
                if REF.fullmatch(value) and resolve(value, tree, own_core) is None:
                    problems.append(f"{label} points at {{{ref}}}, which does not exist")
        if name[0] == "pairs":
            refs = REF.findall(value)
            if len(refs) != 2:
                problems.append(f"{label} must name exactly two colors")
                continue
            colors = [resolve("{" + ref + "}", tree, own_core) for ref in refs]
            if any(not isinstance(c, dict) or "hex" not in c for c in colors):
                problems.append(f"{label} names a color that does not resolve")
                continue
            floor_name = rule.get("minimum", "text")
            floor = resolve("{core.contrast.minimum-" + floor_name + "}", own_core, own_core)
            ratio = contrast(colors[0]["hex"], colors[1]["hex"])
            status = "ok" if ratio >= floor else "FAIL"
            print(f"  {status} {label}: {ratio:.2f}:1 (needs {floor})")
            if ratio < floor:
                problems.append(f"{label} is {ratio:.2f}:1, below {floor}")
    return problems


def main():
    core_path = ROOT / "core" / "tokens.json"
    core = json.loads(core_path.read_text())
    problems = check(core_path, None)
    for member in sorted((ROOT / "members").glob("*/tokens.json")):
        problems += check(member, core)
    for problem in problems:
        print(problem)
    print("tokens: ok" if not problems else f"tokens: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
