"""doc-facts.py SRC_DIR: the facts the docs restate still equal their one source.

Run by the `doc-facts` flake check. duochrome.css owns the rule weights; the docs restate
them for readers and for the Claude Design upload header, so a drift here fails the build
instead of shipping a design agent the wrong numbers. Prints every failure, then exits 1.

  1. README.md's "Rule weight (a / b / c / dpx)" row equals --rule-hair/base/loud/bar.
  2. .design-sync/conventions.md's `var(--rule-hair 1px / ...)` cell equals the same tokens.
  3. The component count agrees: .design-sync/config.json componentCount, the number in
     NOTES.md's "Component taxonomy (N" heading, and the names that heading's list carries.
  4. Law 1's ink and ground in both docs equal --ink / --ground.
  5. Law 2's Roboto weights agree across README.md, its font link and conventions.md, and
     cover every font-weight duochrome.css uses.
  6. README.md's hatch device row names --hatch's stripe width.
  7. Both docs list the same four state devices, in order, and three laws.
Prose (what each law or device means) stays hand-written; only its checkable facts are gated.
"""

import json
import pathlib
import re
import sys

RULES = ["hair", "base", "loud", "bar"]


def hex6(h):
    h = h.lower().lstrip("#")
    return "#" + ("".join(c * 2 for c in h) if len(h) == 3 else h)


def section(text, heading):
    """The body of the `## <heading...>` section, up to the next `## `."""
    m = re.search(rf"^## {heading}[^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1) if m else None


def check_laws(css, docs, errors):
    """4-7: the laws and state devices both docs restate, against the CSS where it has them."""
    # 4. Ink and ground: law 1 in both docs == --ink / --ground.
    want = []
    for name in ("ink", "ground"):
        m = re.search(rf"--{name}:\s*(#[0-9a-fA-F]{{3,6}})\s*;", css)
        want.append(hex6(m.group(1)) if m else None)
    if None in want:
        errors.append("duochrome.css: no --ink / --ground hex token")
    for doc, text in docs.items():
        m = re.search(r"Ink `(#[0-9a-fA-F]{3,6})`, ground `(#[0-9a-fA-F]{3,6})`", text)
        got = [hex6(g) for g in m.groups()] if m else None
        if got != want:
            errors.append(f"{doc}: law 1 names ink/ground {got}, duochrome.css has {want}")

    # 5. Roboto weights: README's law 2, README's font link and conventions.md's law 2 name one
    #    list, and every font-weight duochrome.css uses is in it.
    lists = {}
    m = re.search(r"\*\*Roboto, as shipped\.\*\*(.*?)Never", docs["README.md"], re.S)
    lists["README.md law 2"] = re.findall(r"\b\d00\b", m.group(1)) if m else None
    m = re.search(r"family=Roboto:wght@([\d;]+)", docs["README.md"])
    lists["README.md font link"] = m.group(1).split(";") if m else None
    m = re.search(r"\*\*Roboto as shipped\*\*, weights ([\d/]+)", docs[".design-sync/conventions.md"])
    lists[".design-sync/conventions.md law 2"] = m.group(1).split("/") if m else None
    if None in lists.values() or len({tuple(v) for v in lists.values()}) != 1:
        errors.append("Roboto weight list disagrees: " + ", ".join(f"{k} = {v}" for k, v in lists.items()))
    else:
        used = sorted(set(re.findall(r"font-weight:\s*(\d+)", css)) - set(lists["README.md law 2"] or []))
        if used:
            errors.append(f"duochrome.css uses font-weight {used}, not in the docs' shipped list")

    # 6. Hatch: README's device row names the stripe width --hatch draws.
    m = re.search(r"--hatch:\s*repeating-linear-gradient\([^,]+,\s*#\w+\s+0\s+(\d+)px", css)
    want_hatch = f"45° hatch (≥{m.group(1)}px)" if m else None
    if want_hatch is None:
        errors.append("duochrome.css: --hatch has no `<colour> 0 <n>px` first stop")
    elif want_hatch not in docs["README.md"]:
        errors.append(f"README.md: want the device row `{want_hatch}`")

    # 7. The four state devices: same names, same order, four of them, in both docs; and the
    #    laws: three numbered, bolded laws in both.
    devices, laws = {}, {}
    for doc, heading_dev, heading_law in (
        ("README.md", "Devices", "The laws"),
        (".design-sync/conventions.md", "The four state devices", "The three laws"),
    ):
        body = section(docs[doc], heading_dev) or ""
        rows = [
            r
            for r in body.splitlines()
            if r.startswith("|") and not r.startswith("| Device") and not re.match(r"^\|[\s|:-]+$", r)
        ]
        names = []
        for r in rows:
            cell = r.split("|")[1].strip()
            b = re.match(r"\*\*(.+?)\*\*", cell)
            names.append((b.group(1) if b else re.sub(r"\s*\(.*\)$", "", cell)).strip())
        devices[doc] = names
        laws[doc] = len(re.findall(r"^\d\. \*\*", section(docs[doc], heading_law) or "", re.M))
    if len({tuple(v) for v in devices.values()}) != 1 or len(devices["README.md"]) != 4:
        errors.append("state devices disagree (want the same 4): " + ", ".join(f"{k} = {v}" for k, v in devices.items()))
    if set(laws.values()) != {3}:
        errors.append("laws: want 3 numbered laws in each doc, got " + ", ".join(f"{k} = {v}" for k, v in laws.items()))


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

    readme = (src / "README.md").read_text()
    conv = (src / ".design-sync" / "conventions.md").read_text()
    docs = {"README.md": readme, ".design-sync/conventions.md": conv}
    check_laws(css, docs, errors)

    config = json.loads((src / ".design-sync" / "config.json").read_text())
    notes = (src / ".design-sync" / "NOTES.md").read_text()
    head = re.search(r"^## Component taxonomy \((\d+)[^\n]*\n\n(.*?)\n\n", notes, re.M | re.S)
    if not head:
        errors.append(".design-sync/NOTES.md: no `## Component taxonomy (N ...)` section")
    else:
        # "Group: A, B · Group: C" -> the names after each "Group:" label.
        names = [
            n.strip()
            # The list ends at the paragraph's first sentence break; prose may follow it.
            for part in head.group(2).replace("\n", " ").split(". ", 1)[0].split("·")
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
