# Duochrome design-sync notes

## What this repo is (and why the sync is off-script)

Duochrome is a **CSS-only design system** — a single hand-authored
`duochrome.css` of `dc-*` classes applied to native HTML. There is **no npm
package, no `package.json`, no `dist/`, no React**. The design-sync converter
(`package-build.mjs`) bundles a compiled JS `dist/` into `_ds_bundle.js`; with no
JS to bundle it cannot run here (`[NO_DIST]` / `[ZERO_MATCH]`). So the upload is
built by **`scripts/ds-bundle.py`** into `ds-bundle/`, matching the upload contract:

- `styles.css` → `@import`s `fonts/fonts.css` then `_ds_bundle.css`. This import
  closure is the entire look a rendered design receives.
- `_ds_bundle.css` = **verbatim** `duochrome.css` (the source of truth — never
  rewritten).
- `_ds_bundle.js` = honestly empty (`window.Duochrome={}`, `components:[]`). No
  importable components exist; cards register from each `.html`'s `@dsCard` line.
- `components/<Group>/<Name>/` → `<Name>.html` (self-contained preview card:
  real `dc-*` markup + `../../../styles.css`, no React/`_vendor`), `<Name>.prompt.md`
  (usage ref), `<Name>.d.ts` (documents the class API — not a React props type).
- `fonts/` → self-hosted Roboto + Roboto Mono **variable** woff2, Big Shoulders
  Display 900 + `fonts.css`.
- `PICTURES.md` = **verbatim** `PICTURES.md`, the picture style.
- `_ds_sync.json` → off-script content-hash anchor (`shape:"css-manual"`).

## Component taxonomy (14, hand-chosen from duochrome.css)

Foundations: Typescale, Inversion, StateDevices · Actions: Button · Forms: Field
· Data: Table, Chip · Pictures: Frame · Surfaces: Card, ListRow, Modal, Toast,
EmptyState, SectionHeader. Groups map to the `@dsCard group="…"` value on each card.

## How to build it: `nix run .#ds-bundle`

The build is code: `scripts/ds-bundle.py`, run by the flake's `ds-bundle` package.
`nix run .#ds-bundle` writes `ds-bundle/`; `nix flake check` builds it on every
change, so a card, header or CSS change that breaks the upload fails CI.

- Sources: `duochrome.css`, this file's taxonomy (group order and names),
  `conventions.md` (the README header), and the cards in `cards/<Group>/<Name>/`.
  Each card's `prompt.md` line 1 becomes its README index line.
- Fonts: Google Fonts' latin subsets of Roboto (v51, variable), Roboto Mono
  (v31, variable) and Big Shoulders Display (v24, 900 only), pinned by sha256 in
  `flake.nix`. Not the newer "Big Shoulders" family: without an `opsz` setting it
  serves the small-text cut.
- The build was checked byte for byte against the first hand-built upload
  (before 2.0.0).

The one manual step left: render and eyeball every `.html` card into
`_screenshots/` (the app keeps an earlier build's screenshots). **No
playwright/chromium here** — use the installed **Google Chrome.app** headless:
`--headless=old` (NOT `=new`, which hangs), local `file://` URLs with the
**`ds-bundle/` prefix** (a dropped prefix gives `ERR_FILE_NOT_FOUND`), poll for
the PNG, then `kill -9` (Chrome hangs on teardown after writing the screenshot).

## Known render warns

None at 1.1.1, where all 13 cards rendered fully styled and graded `good`. The
cards 2.0.0 touches (Frame, Button, Typescale, StateDevices) were checked in a
print renderer, not Chrome: render them once in Chrome before the next upload.

## Re-sync risks (what a future run must watch)

- **No converter.** A re-sync must NOT expect `package-build.mjs`/`resync.mjs`
  to work: run `nix run .#ds-bundle`, then re-render the cards.
- **`_ds_sync.json` is off-script** (`shape:"css-manual"`). `resync.mjs` won't
  read it. It exists so a human/agent can diff content hashes (esp.
  `duochrome.css`) to see what changed. If `duochrome.css` changes, rebuild and
  re-render the affected cards.
- **Fonts are pinned Google Fonts variable woff2** (latin subset, by URL and
  sha256 in `flake.nix`). If Google retires those URLs, re-pin them from the
  css2 endpoint (Chrome UA). The `@font-face` uses weight *ranges*
  (`100 900`, `400 700`), so the CSS's specific weights all resolve from it.
- **Accent `#E4002B`** is documented as optional and is NOT in `_ds_bundle.css`
  (matches the DS's own README — it's an opt-in accent layer). If the DS ever
  ships accent CSS, add it and update the conventions header.
- **Card chrome CSS** (padding/flex in each `.html`'s `<style>`) is layout
  scaffolding only, never DS look — keep it that way so cards prove `styles.css`.
- **Preview cards use no `_vendor/React`** by design (CSS system). Don't add the
  React vendor unless a card genuinely needs to render a JS component (none do).
