"""ds-bundle.py SRC OUT ROBOTO_WOFF2 MONO_WOFF2 DISPLAY_WOFF2: build the Claude Design upload (ds-bundle/).

Run by the `ds-bundle` package (flake.nix), which `nix run .#ds-bundle` writes to ./ds-bundle
and `nix flake check` builds on every change to its inputs. Duochrome is CSS-only, so the
design-sync converter cannot run here (.design-sync/NOTES.md); this script is the build it
would have been. Inputs, all in the repository except the three pinned font files:

  duochrome.css                    -> _ds_bundle.css, verbatim (the one source of the look)
  PICTURES.md                      -> PICTURES.md, verbatim (the picture style)
  .design-sync/conventions.md      -> README.md header
  .design-sync/NOTES.md            -> the group order and component names (its taxonomy)
  .design-sync/cards/<G>/<N>/      -> components/<G>/<N>/<N>.{html,prompt.md,d.ts}

It fails when the cards and the taxonomy disagree, when a card's @dsCard group is not its
folder, or when a prompt.md has no summary line (line 1 feeds README's component index).
"""

import hashlib
import json
import pathlib
import re
import shutil
import sys

STYLES_CSS = """/* Duochrome — styles.css
   The transitive @import closure below is the entire look a rendered design
   receives: self-hosted fonts, then the real component CSS (verbatim
   duochrome.css). Do not inline styles here — keep this file an import root. */
@import "./fonts/fonts.css";
@import "./_ds_bundle.css";
"""

BUNDLE_JS = """/* @ds-bundle: {"namespace":"Duochrome","components":[],"sourceHashes":{},"inlinedExternals":[],"builtBy":"cc-design-sync"} */
/* Duochrome is a CSS-class design system: style native elements with dc-* classes (see README.md and each component prompt.md). No importable JS components. */
window.Duochrome=window.Duochrome||{};
"""

FONTS_CSS = """/* Duochrome self-hosted fonts — Roboto + Roboto Mono (variable) and Big Shoulders
   Display 900, by design-sync.
   Variable weight axis; @font-face weight range selects the shipped instances. */
@font-face {
  font-family: 'Roboto';
  font-style: normal;
  font-weight: 100 900;
  font-display: swap;
  src: url('./roboto.woff2') format('woff2');
}
@font-face {
  font-family: 'Roboto Mono';
  font-style: normal;
  font-weight: 400 700;
  font-display: swap;
  src: url('./roboto-mono.woff2') format('woff2');
}
@font-face {
  font-family: 'Big Shoulders Display';
  font-style: normal;
  font-weight: 900;
  font-display: swap;
  src: url('./big-shoulders-display.woff2') format('woff2');
}
"""

SYNC_NOTE = (
    "Hand-produced upload for a CSS-only design system (no JS bundle to converter-build). "
    "A future re-sync compares these hashes; any change means re-verify + re-upload. "
    "See .design-sync/NOTES.md."
)
EXTS = ("html", "prompt.md", "d.ts")


def h12(data):
    return hashlib.sha256(data).hexdigest()[:12]


def taxonomy(notes):
    """[(group, [names])] from NOTES.md's "## Component taxonomy" paragraph."""
    m = re.search(r"^## Component taxonomy[^\n]*\n\n(.*?)\n\n", notes, re.M | re.S)
    if not m:
        sys.exit("ds-bundle: .design-sync/NOTES.md has no `## Component taxonomy` paragraph")
    out = []
    # The list ends at the paragraph's first sentence break; prose may follow it.
    for part in m.group(1).replace("\n", " ").split(". ", 1)[0].split("·"):
        group, _, names = part.partition(":")
        out.append((group.strip(), [n.strip() for n in names.split(",") if n.strip()]))
    return out


def main():
    src, out, roboto, mono, display = (pathlib.Path(a) for a in sys.argv[1:6])
    cards = src / ".design-sync" / "cards"
    groups = taxonomy((src / ".design-sync" / "NOTES.md").read_text())
    errors = []

    want = {(g, n) for g, ns in groups for n in ns}
    have = {(p.parent.name, p.name) for p in cards.glob("*/*") if p.is_dir()}
    for g, n in sorted(want - have):
        errors.append(f"taxonomy names {g}/{n}, but .design-sync/cards/{g}/{n}/ is missing")
    for g, n in sorted(have - want):
        errors.append(f".design-sync/cards/{g}/{n}/ is not in NOTES.md's taxonomy")

    out.mkdir(parents=True)
    (out / "fonts").mkdir()
    shutil.copyfile(roboto, out / "fonts" / "roboto.woff2")
    shutil.copyfile(mono, out / "fonts" / "roboto-mono.woff2")
    shutil.copyfile(display, out / "fonts" / "big-shoulders-display.woff2")
    files = {
        "_ds_bundle.css": (src / "duochrome.css").read_bytes(),
        "styles.css": STYLES_CSS.encode(),
        "_ds_bundle.js": BUNDLE_JS.encode(),
        "fonts/fonts.css": FONTS_CSS.encode(),
        "PICTURES.md": (src / "PICTURES.md").read_bytes(),
    }

    index = ["", "---", "", "## Components", ""]
    components = []
    for group, names in groups:
        index += [f"### {group}", ""]
        for name in sorted(names):
            d = cards / group / name
            entry = {"name": name, "group": group, "files": {}}
            for ext in EXTS:
                p = d / f"{name}.{ext}"
                if not p.is_file():
                    errors.append(f"{p.relative_to(src)} is missing")
                    continue
                rel = f"components/{group}/{name}/{name}.{ext}"
                files[rel] = p.read_bytes()
                entry["files"][rel] = h12(files[rel])
            html = files.get(f"components/{group}/{name}/{name}.html", b"").decode()
            if f'<!-- @dsCard group="{group}" -->' not in html.splitlines()[:1]:
                errors.append(f"{group}/{name}.html: line 1 must be <!-- @dsCard group=\"{group}\" -->")
            first = files.get(f"components/{group}/{name}/{name}.prompt.md", b"").decode().split("\n", 1)[0]
            if not first.strip():
                errors.append(f"{group}/{name}.prompt.md: line 1 (the index summary) is empty")
            # The index line is the prompt's summary line, minus a leading "<Name> — ".
            summary = first[len(name) + 3 :] if first.startswith(f"{name} — ") else first
            index.append(f"- **{name}** — {summary}")
            components.append(entry)
        index.append("")
    readme = (src / ".design-sync" / "conventions.md").read_text() + "\n".join(index) + "\n"
    files["README.md"] = readme.encode()

    if errors:
        for e in errors:
            print(f"ds-bundle: {e}", file=sys.stderr)
        sys.exit(1)

    for rel, data in files.items():
        p = out / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)

    css = h12(files["_ds_bundle.css"])
    sync = {
        "shape": "css-manual",
        "builtBy": "cc-design-sync-offscript",
        "note": SYNC_NOTE,
        "namespace": "Duochrome",
        "styleSha": css,
        "sourceHashes": {
            "duochrome.css (src)": css,
            "_ds_bundle.css": css,
            "styles.css": h12(files["styles.css"]),
            "_ds_bundle.js": h12(files["_ds_bundle.js"]),
            "fonts/fonts.css": h12(files["fonts/fonts.css"]),
            "README.md": h12(files["README.md"]),
            "PICTURES.md": h12(files["PICTURES.md"]),
        },
        "components": components,
    }
    (out / "_ds_sync.json").write_text(json.dumps(sync, indent=2, ensure_ascii=False) + "\n")
    print(f"ds-bundle: {len(components)} components, styleSha {css}")


main()
