"""What the API gained on a release: `python scripts/check_added.py v1.0.0`.

griffe's check names what breaks and nothing else; this names what is new or changed beside it, from
the same two roots, as Markdown on stdout. A docstring is not part of the API.
"""

from __future__ import annotations

import re
import sys
from typing import TypeAlias

import griffe

ROOTS = ("clockster", "clockster._generated")

Member: TypeAlias = "griffe.Object | griffe.Alias"


def shape(obj: Member) -> tuple[object, ...]:
    if isinstance(obj, griffe.Alias):
        return ("alias", obj.target_path)
    if isinstance(obj, griffe.Function):
        parameters = [
            (p.name, str(p.kind), str(p.annotation), str(p.default)) for p in obj.parameters
        ]
        return ("function", parameters, str(obj.returns))
    if isinstance(obj, griffe.Attribute):
        return ("attribute", str(obj.annotation), str(obj.value))
    if isinstance(obj, griffe.Class):
        return ("class", [str(base) for base in obj.bases])
    return (obj.kind.value,)


def values(obj: Member) -> set[str]:
    """The strings a `Literal[...]` alias allows; none for any other value."""
    text = str(obj.value) if isinstance(obj, griffe.Attribute) and obj.value is not None else ""
    return set(re.findall(r"[\"']([^\"']*)[\"']", text)) if text.startswith("Literal[") else set()


def label(obj: Member) -> str:
    """The path below the module, as code reaches it: `Location.timezone`, `Locations.list`."""
    path: str = obj.path
    module = obj.parent
    while module is not None and not module.is_module:
        module = module.parent
    return path.removeprefix(f"{module.path}.") if module is not None else path


def walk(old: Member, new: Member, added: dict[str, None], changed: dict[str, None]) -> None:
    for name, member in new.members.items():
        # `__all__` changes with every name, and each name is listed on its own.
        if name == "__all__" or (name.startswith("_") and not name.startswith("__")):
            continue
        before = old.members.get(name)
        if before is None:
            added[f"`{label(member)}`"] = None
            continue
        if isinstance(member, griffe.Alias) or isinstance(before, griffe.Alias):
            if shape(member) != shape(before):
                changed[f"`{label(member)}`"] = None
            continue
        if isinstance(member, griffe.Function) and isinstance(before, griffe.Function):
            had = {p.name for p in before.parameters}
            parameters = [p.name for p in member.parameters if p.name not in had]
            for parameter in parameters:
                added[f"`{label(member)}({parameter})`"] = None
            if not parameters and shape(member) != shape(before):
                changed[f"`{label(member)}`"] = None
        elif shape(member) != shape(before):
            allowed = values(member) - values(before)
            for value in sorted(allowed):
                added[f"`{label(member)}` value '{value}'"] = None
            if not allowed or values(before) - values(member):
                changed[f"`{label(member)}`"] = None
        if member.is_module or member.is_class:
            walk(before, member, added, changed)


def main() -> int:
    if len(sys.argv) != 2:
        sys.stderr.write("Usage: python scripts/check_added.py <tag>\n")
        return 2
    tag = sys.argv[1]
    added: dict[str, None] = {}
    changed: dict[str, None] = {}
    for root in ROOTS:
        old = griffe.load_git(root, ref=tag, search_paths=["src"])
        new = griffe.load(root, search_paths=["src"])
        walk(old, new, added, changed)
    if added:
        print("\nAdded:\n\n" + "\n".join(f"- {item}" for item in added))
    if changed:
        print("\nChanged:\n\n" + "\n".join(f"- {item}" for item in changed))
    return 0


if __name__ == "__main__":
    sys.exit(main())
