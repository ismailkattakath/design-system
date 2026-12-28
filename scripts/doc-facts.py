"""doc-facts.py SRC_DIR: the facts the docs restate still equal their one source.

Run by the `doc-facts` flake check. duochrome.css owns the rule weights; the docs restate
them for readers and for the Claude Design upload header, so a drift here fails the build
instead of shipping a design agent the wrong numbers. Prints every failure, then exits 1.

  1. README.md's "Rule weight (a / b / c / dpx)" row equals --rule-hair/base/loud/bar.
  2. .design-sync/conventions.md's `var(--rule-hair 1px / ...)` cell equals the same tokens.
  3. The component count agrees: .design-sync/config.json componentCount, the number in
     NOTES.md's "Component taxonomy (N" heading, and the names that heading's list carries.
"""

import json
import pathlib
import re
import sys

RULES = ["hair", "base", "loud", "bar"]


def main():
    src = pathlib.Path(sys.argv[1])
    errors = []

    css = (src / "duochrome.css").read_text()
    tokens = {}
    for name in RULES:
        m = re.search(rf"--rule-{name}:\s*(\d+)px\s*;", css)
        if not m:
            errors.append(f"duochrome.css: no --rule-{name}: <n>px token")
        else:
            tokens[name] = m.group(1)

    if len(tokens) == len(RULES):
        want_readme = "Rule weight (" + " / ".join(tokens[n] for n in RULES) + "px)"
        readme = (src / "README.md").read_text()
        got = re.search(r"Rule weight \([^)]*\)", readme)
        if not got or got.group(0) != want_readme:
            errors.append(f"README.md: want `{want_readme}`, got `{got.group(0) if got else 'none'}`")

        want_conv = "var(" + " / ".join(f"--rule-{n} {tokens[n]}px" for n in RULES) + ")"
        conv = (src / ".design-sync" / "conventions.md").read_text()
        got = re.search(r"var\(--rule-hair[^)]*\)", conv)
        if not got or got.group(0) != want_conv:
            errors.append(f".design-sync/conventions.md: want `{want_conv}`, got `{got.group(0) if got else 'none'}`")

    config = json.loads((src / ".design-sync" / "config.json").read_text())
    notes = (src / ".design-sync" / "NOTES.md").read_text()
    head = re.search(r"^## Component taxonomy \((\d+)[^\n]*\n\n(.*?)\n\n", notes, re.M | re.S)
    if not head:
        errors.append(".design-sync/NOTES.md: no `## Component taxonomy (N ...)` section")
    else:
        # "Group: A, B · Group: C" -> the names after each "Group:" label.
        names = [
            n.strip()
            for part in head.group(2).replace("\n", " ").split("·")
            for n in part.split(":", 1)[-1].split(",")
            if n.strip()
        ]
        counts = {
            "config.json componentCount": config.get("componentCount"),
            "NOTES.md heading": int(head.group(1)),
            "NOTES.md listed names": len(names),
        }
        if len(set(counts.values())) != 1:
            errors.append("component count disagrees: " + ", ".join(f"{k} = {v}" for k, v in counts.items()))

    for e in errors:
        print(f"doc-facts: {e}", file=sys.stderr)
    if errors:
        sys.exit(1)
    print("doc-facts: ok")


main()
