"""ds-bundle.py SRC OUT: check the design system, then build what it is looked at and sent as.

OUT/project/      the upload for a Design System artifact on claude.ai. Its shape is that type's:
                  tokens.json, tokens.css, README.md (BRAND.md), components/bundle.css, previews
                  and guides.
OUT/gallery.html  every component on one page, drawn with the files of project/.

styles.css owns every value. This script reads the tokens out of it, so nothing is written twice.
It prints every problem it finds, then exits 1.
"""

import base64
import html
import json
import pathlib
import re
import shutil
import sys

import markdown

TITLE = "Kattakath"
GROUPS = ["Text", "Actions", "Page", "Layouts", "Article"]
MARKER = re.compile(r'<!-- @dsCard(?: group="([^"]+)")? height=\d+(?: width=\d+)?(?: subtitle="[^"]+")? -->')

# A token's family, by the start of its name. "fluid" values change with the window, which only
# the claude.ai page's own families for lengths can't hold.
FAMILIES = [
    ("color", ("color-", "fg", "on-fg")),
    ("spacing", ("space-1", "space-2", "space-3", "space-4", "space-5", "space-6", "space-8")),
    ("fluid", ("space-fluid-", "gutter", "header-height")),
    ("rule", ("rule", "focus")),
    ("text", ("weight-", "leading-", "tracking-", "measure")),
    ("size", ("target", "slide")),
]
NOTES = {
    "fluid": "These grow with the window: the least, the slope, the most.",
    "rule": "Rules, not boxes. No rounded corner and no shadow anywhere.",
    "size": "The least height of a control, and the header's slide.",
}
# name, size, weight, line height, tracking, family, sample
STYLES = [
    ("page-title", "text-2xl", "weight-heavy", "leading-tight", "tracking-tight", "sans", "You bring the product, I build the factory."),
    ("heading", "text-xl", "weight-bold", "leading-tight", "tracking-tight", "sans", "Where I've worked"),
    ("subheading", "text-lg", "weight-bold", "leading-tight", "tracking-tight", "sans", "Can a team build on it?"),
    ("lead-text", "text-lg", "weight-regular", "leading-snug", None, "sans", "Production systems, not demos, since 2010."),
    ("body-text", "text-md", "weight-regular", "leading-body", None, "sans", "I caught it before production."),
    ("small-text", "text-sm", "weight-regular", "leading-body", None, "sans", "14 primitives, 15 constants"),
    ("label-text", "text-xs", "weight-medium", "leading-body", None, "sans", "Oct 2017 to Jul 2024"),
    ("code-text", "text-xs", "weight-regular", "leading-code", None, "code", "v(t) = v_t"),
]
# What is read on what. WCAG 2 asks 4.5.
READS = [("color-ink", bg) for bg in (
    "color-paper", "color-sun", "color-sky-glow", "color-sky-pale", "color-sky-amber", "color-sky-dusk", "color-grass",
)] + [("color-paper", "color-ink")]


def strip_comments(css):
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def read_tokens(css):
    """{name: value} from the first :root of the tokens layer, and the later overrides."""
    layer = css[css.index("@layer tokens {") : css.index("@layer base {")]
    roots = re.findall(r":root \{(.*?)\n\s*\}", layer, re.S)
    first, *rest = [dict(re.findall(r"--([\w-]+):\s*([^;]+);", r)) for r in roots]
    return first, {k: v for r in rest for k, v in r.items()}


def luminance(hex_):
    h = hex_.lstrip("#")
    h = "".join(c * 2 for c in h) if len(h) == 3 else h
    c = [int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    r, g, b = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def most(value):
    """A fluid value's largest size: the third part of clamp(), or the value itself."""
    m = re.fullmatch(r"clamp\(.*,\s*([\w.]+)\)", value)
    return m.group(1) if m else value


def build_tokens(css, usage, errors):
    tokens, wider = read_tokens(css)
    if missing := sorted(tokens.keys() - usage.keys() - {"font-sans", "font-code"}):
        errors.append(f"tokens.usage.json has no line for {missing}")
    if extra := sorted(usage.keys() - tokens.keys()):
        errors.append(f"tokens.usage.json names {extra}, not in styles.css")

    out = {"name": TITLE, "version": 1}
    placed = set()
    for family, starts in FAMILIES:
        rows = []
        for name, value in tokens.items():
            if name in placed or not name.startswith(starts):
                continue
            placed.add(name)
            if alias := re.fullmatch(r"var\(--([\w-]+)\)", value):
                value = "{" + alias.group(1) + "}"
            rows.append({"name": name, "value": value, "usage": usage.get(name, "")})
        out[family] = {"tokens": rows}
        if family in NOTES:
            out[family]["note"] = NOTES[family]
    out["color"]["themes"] = [{"id": "light", "name": "Light"}]
    if left := sorted(k for k in tokens if k not in placed and not k.startswith(("font-", "text-"))):
        errors.append(f"no family for {left} in scripts/ds-bundle.py")

    styles = []
    for name, size, weight, leading, tracking, family, sample in STYLES:
        value = wider.get(size, tokens[size])
        note = usage.get(size, "")
        if value != most(value):
            note += f" Fluid: `{value}`, shown at its largest."
        style = {
            "name": name,
            "family": family,
            "fontSize": most(value),
            "lineHeight": float(tokens[leading]),
            "fontWeight": int(tokens[weight]),
            "sample": sample,
            "usage": f"`{size}`. {note}",
        }
        if tracking:
            style["letterSpacing"] = tokens[tracking]
        styles.append(style)
    if unused := sorted(k for k in tokens if k.startswith("text-") and k not in {s[1] for s in STYLES}):
        errors.append(f"no type style shows {unused} in scripts/ds-bundle.py")
    out["type"] = {
        "fonts": [{"family": "Roboto", "file": "fonts/roboto.woff2", "weight": "100 900"}],
        "families": {"sans": tokens["font-sans"], "code": tokens["font-code"]},
        "groups": [{"name": "Text", "family": "sans", "styles": styles}],
    }
    for fg, bg in READS:
        if (ratio := contrast(tokens[fg], tokens[bg])) < 4.5:
            errors.append(f"{fg} on {bg} is {ratio:.2f} to 1, under 4.5")
    return out, tokens


def tokens_css(tokens, font_url):
    """What claude.ai makes of tokens.json, laid out its way. It writes this file only when someone
    edits there, and the synced system is read-only, so the upload brings its own."""

    def declare(name, value):
        return f"  --{name}: " + re.sub(r"^\{(.+)\}$", r"var(--\1)", value) + ";"

    lines = [f"/* {TITLE} \u2014 generated from tokens.json */", ':root, [data-theme="light"] {']
    lines += [declare(t["name"], t["value"]) for t in tokens["color"]["tokens"]]
    lines += ["}", ":root {"]
    for family, body in tokens.items():
        if family != "color" and isinstance(body, dict) and "tokens" in body:
            lines += [declare(t["name"], t["value"]) for t in body["tokens"]]
    lines += [declare(f"font-{k}", v) for k, v in tokens["type"]["families"].items()]
    lines.append("}")
    for style in tokens["type"]["groups"][0]["styles"]:
        tracking = f" letter-spacing: {style['letterSpacing']};" if "letterSpacing" in style else ""
        lines.append(
            f".{style['name']} {{ font-family: var(--font-{style['family']}); font-size: {style['fontSize']}; "
            f"line-height: {style['lineHeight']}; font-weight: {style['fontWeight']};{tracking} }}"
        )
    font = tokens["type"]["fonts"][0]
    lines.append(
        f"@font-face {{ font-family: {font['family']}; font-weight: {font['weight']}; font-display: swap; "
        f'src: url("{font_url}") format("woff2"); }}'
    )
    return "\n".join(lines) + "\n"


def document(title, body, head=""):
    # a preview's own <style> comes first in its file; it belongs in the head
    if m := re.match(r"<style>.*?</style>\n", body, re.S):
        head, body = head + m.group(0), body[m.end() :]
    return (
        f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>{title}</title>\n'
        f"{head}</head>\n<body>\n{body}</body>\n</html>\n"
    )


def read_components(src, classes, errors):
    """[(name, group, marker, preview body, guide)] in the order they are shown."""
    found, shown = [], set()
    for d in sorted((src / "components").iterdir()):
        name = d.name
        text = (d / "preview.html").read_text()
        first, body = text.split("\n", 1)
        m = MARKER.fullmatch(first)
        if not m:
            errors.append(f"{name}/preview.html: line 1 is not an @dsCard marker")
            continue
        group = m.group(1)
        guide = d / "README.md"
        if name == "Cover":
            if group or guide.exists():
                errors.append("Cover has a group or a README.md, which makes it a plain component")
        elif group not in GROUPS:
            errors.append(f"{name}: group {group} is not one of {GROUPS}")
        elif not guide.is_file():
            errors.append(f"{name}/README.md is missing")
        used = {c for v in re.findall(r'class="([^"]+)"', body) for c in v.split()}
        own = set(re.findall(r"\.([a-z][\w-]*)", "".join(re.findall(r"<style>(.*?)</style>", body, re.S))))
        if unknown := sorted(used - classes - own):
            errors.append(f"{name}/preview.html uses {unknown}, not in styles.css")
        shown |= used
        for ref in re.findall(r'src="([^"]+)"', body):
            if not (d / ref).is_file():
                errors.append(f"{name}/preview.html: {ref} is missing")
        found.append((name, group, first, body, guide.read_text() if guide.is_file() else ""))
    if unseen := sorted(classes - shown):
        errors.append(f"no preview shows {unseen}")
    order = {g: i for i, g in enumerate([None, *GROUPS])}
    # inside a group, the order the parts have on a page
    page = ["Text", "Button", "SiteHeader", "HeroPicture", "Hero", "Section", "Band", "SiteFooter", "Stats", "Split", "Rows", "Cards"]
    return sorted(found, key=lambda c: (order.get(c[1], 99), page.index(c[0]) if c[0] in page else 99, c[0]))


def check_docs(src, tokens, classes, components, errors):
    names = {c[0] for c in components}
    known = tokens.keys() | classes | {"space-fluid"}
    for path in [src / "BRAND.md", *sorted((src / "components").glob("*/README.md"))]:
        for word in re.findall(r"`([a-z][\w-]*)`", path.read_text()):
            if re.match(r"(color|space|text|rule|weight|leading|tracking|measure|btn|hero|section|band|site|nav)\b", word) and word not in known:
                errors.append(f"{path.relative_to(src)} names `{word}`, not in styles.css")
    brand = (src / "BRAND.md").read_text()
    for name in ("rule-thin", "rule", "rule-thick"):
        if f"`{name}` ({tokens[name]})" not in brand:
            errors.append(f"BRAND.md law 3 does not give `{name}` as {tokens[name]}")
    weights = [v for k, v in tokens.items() if k.startswith("weight-")]
    if "Four weights: {}, {}, {} and {}".format(*weights) not in brand:
        errors.append(f"BRAND.md law 1 does not give the weights as {weights}")
    for name in re.findall(r"\b(?:Stats|Split|Rows|Cards|Article|HeroPicture)\b", brand):
        if name not in names:
            errors.append(f"BRAND.md names {name}, not a component")
    palette = {h.lower() for h in re.findall(r"`(#[0-9a-fA-F]{3,6})`", (src / "PICTURES.md").read_text())}
    for svg in sorted((src / "assets" / "Pictures").glob("*.svg")):
        if off := sorted({h.lower() for h in re.findall(r"#[0-9a-fA-F]{3,6}\b", svg.read_text())} - palette):
            errors.append(f"{svg.name} uses {off}, not in PICTURES.md")
    if off := sorted({v for k, v in tokens.items() if k.startswith("color-")} - palette):
        errors.append(f"PICTURES.md does not list {off}")


def gallery(src, tokens, bundle, components):
    def data(path, kind):
        return f"data:{kind};base64," + base64.b64encode(path.read_bytes()).decode()

    def md(text):
        return re.sub(r"<(/?)h([1-4])", lambda m: f"<{m[1]}h{min(int(m[2]) + 1, 6)}", markdown.markdown(text, extensions=["tables"]))

    css = tokens_css(tokens, data(src / "fonts/roboto.woff2", "font/woff2")) + bundle
    cards = []
    for name, group, _, body, guide in components:
        body = re.sub(r'src="\.\./\.\./(assets/[^"]+)"', lambda m: f'src="{data(src / m[1], "image/svg+xml")}"', body)
        page = document(name, body, "<style>__CSS__</style>\n")
        cards.append((name, group, guide, page))

    swatches = "".join(
        f'<li style="--swatch: {t["value"]}"><b>{t["name"]}</b><span>{t["value"]}</span><span>{html.escape(t["usage"]).replace("`", "")}</span></li>'
        for t in tokens["color"]["tokens"]
        if t["value"].startswith("#")
    )
    parts = [f'<iframe class="stage cover" title="Cover" data-page="0"></iframe><div class="article prose">{md((src / "BRAND.md").read_text())}</div>']
    parts.append(f'<h2 id="colours">Colours</h2><ul class="swatches">{swatches}</ul>')
    for i, (name, group, guide, _) in enumerate(cards):
        if name == "Cover":
            continue
        parts.append(f'<h2 id="{name}">{name}</h2><p class="label">{group}</p><div class="article prose">{md(guide)}</div><iframe class="stage" title="{name}" data-page="{i}"></iframe>')
    pictures = re.sub(r"^# .*\n", "", (src / "PICTURES.md").read_text())
    parts.append(f'<h2 id="Pictures">Pictures</h2><div class="article prose">{md(pictures)}</div>')
    own = """
main { max-width: 1280px; margin: auto; padding: var(--space-fluid-md) var(--gutter); }
main > h2 { margin-top: var(--space-fluid-lg); padding-top: var(--space-4); border-top: var(--rule-thick) solid var(--fg); }
.prose { margin-block: var(--space-5); }
.prose h3 { margin-top: var(--space-8); }
.stage { display: block; width: 100%; height: 200px; border: var(--rule) solid var(--fg); }
.cover { max-width: 964px; }
.swatches { display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: var(--space-5); margin-top: var(--space-5); }
.swatches li { display: grid; align-content: start; font-size: var(--text-xs); }
.swatches li::before { height: 88px; margin-bottom: var(--space-2); border: var(--rule) solid var(--fg); background: var(--swatch); content: ""; }
"""
    pages = json.dumps([c[3] for c in cards]).replace("</", "<\\/").replace("<!--", "<\\!--")
    # each example is its own window, so "vw" means the example's width; it reports its height
    script = f"""<script>
const css = document.getElementById("css").textContent;
const pages = {pages};
const tell = (i) => new ResizeObserver(() => parent.postMessage({{ i, height: document.body.getBoundingClientRect().height }}, "*")).observe(document.body);
const frames = [...document.querySelectorAll("iframe")];
addEventListener("message", ({{ data }}) => {{
  if (frames[data?.i]) frames[data.i].style.height = `${{Math.ceil(data.height) + 4}}px`;
}});
frames.forEach((frame, i) => {{
  const page = pages[frame.dataset.page].replace("__CSS__", () => css);
  frame.srcdoc = page.replace("</body>", () => `<script>(${{tell}})(${{i}})<\\/script></body>`);
}});
</script>
"""
    head = f'<meta name="viewport" content="width=device-width">\n<style id="css">{css}</style>\n<style>{own}</style>\n'
    return document(f"{TITLE} design system", f"<main>{''.join(parts)}</main>\n{script}", head)


def main():
    src, out = (pathlib.Path(a) for a in sys.argv[1:3])
    errors = []
    css = (src / "styles.css").read_text()
    plain = strip_comments(css)
    rules = re.sub(r"url\([^)]*\)|@layer [^{;]+", "", plain)
    classes = set(re.findall(r"\.([a-z][\w-]*)", rules))
    usage = json.loads((src / "tokens.usage.json").read_text())

    tokens, values = build_tokens(plain, usage, errors)
    components = read_components(src, classes, errors)
    if clash := sorted(classes & {s[0] for s in STYLES}):
        errors.append(f"{clash} is both a class in styles.css and a type style in scripts/ds-bundle.py")
    check_docs(src, values, classes, components, errors)
    if undefined := sorted(set(re.findall(r"var\(--([\w-]+)\)", plain)) - set(re.findall(r"--([\w-]+):", plain))):
        errors.append(f"styles.css reads {undefined}, never set")

    # claude.ai loads Roboto from fonts/ itself, so the upload's stylesheet leaves that face out
    bundle, n = re.subn(r"@font-face \{\n  font-family: Roboto;.*?\n\}\n\n", "", css, count=1, flags=re.S)
    if n != 1:
        errors.append("styles.css: the Roboto @font-face is not where the build looks for it")
    if errors:
        sys.exit("\n".join(f"ds-bundle: {e}" for e in errors))

    project = out / "project"
    (project / "components").mkdir(parents=True)
    (project / "README.md").write_text((src / "BRAND.md").read_text())
    shutil.copyfile(src / "PICTURES.md", project / "PICTURES.md")
    shutil.copyfile(src / "site.js", project / "site.js")
    shutil.copytree(src / "assets", project / "assets")
    shutil.copytree(src / "fonts", project / "fonts")
    (project / "tokens.json").write_text(json.dumps(tokens, indent=2, ensure_ascii=False) + "\n")
    (project / "tokens.css").write_text(tokens_css(tokens, tokens["type"]["fonts"][0]["file"]))
    (project / "components" / "bundle.css").write_text(bundle)
    for name, _, marker, body, guide in components:
        d = project / "components" / name
        d.mkdir()
        (d / "preview.html").write_text(f"{marker}\n{document(name, body)}")
        if guide:
            (d / "README.md").write_text(guide)
    (out / "gallery.html").write_text(gallery(src, tokens, bundle, components))
    print(f"ds-bundle: {len(components) - 1} components, {len(values)} tokens, {len(classes)} classes")


main()
