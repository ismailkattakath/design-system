EmptyState — dc-empty: a 2px-ruled region filled with the 45° hatch (the "nothing here yet" device); inner content sits on restored ground panels.

`dc-empty` marks an uncommitted / no-data region with the 45° hatch — the same device that means "disabled" — bounded by a 2px rule. Its direct children get a restored ground panel so your message and action stay legible on top of the hatch. Use it for empty lists, zero-results, and not-yet-configured panels.

## Usage
```html
<div class="dc-empty">
  <p class="dc-label">No deploys yet</p>
  <p class="dc-body">Ship your first release to see it here.</p>
  <button class="dc-btn dc-btn--primary">New deploy</button>
</div>
```
