Typescale — the Roboto weight ladder: dc-display / dc-h1 / dc-h2 / dc-h3 / dc-lead / dc-body / dc-small, plus mono dc-label & dc-meta. Apply one class per text element.

Case is the third axis: **uppercase carries structure** (labels, eyebrows, nav — use `dc-label`/`dc-meta`), **sentence case carries meaning** (headlines & body). Never set a paragraph in caps. Weights are Roboto as shipped — Thin 100 / Light 300 / Regular 400 / Medium 500 / Bold 700 / Black 900, never synthesised. `dc-display` is Big Shoulders Display 900, for one deliberate statement per surface: a hero headline or a sign. Write it as it should read (sentence case, or a capital on every word for a short sign) and set a smaller `font-size` on narrow screens.

## Usage
```html
<h1 class="dc-h1">Ship on black and white</h1>
<p class="dc-lead">A two-value system: pure ink, pure ground, nothing between.</p>
<p class="dc-body">Body copy runs at 16px with a 78ch measure…</p>
<span class="dc-label">Environment</span>
<span class="dc-meta">build 4f2a91c · 2026-08-04</span>
```
