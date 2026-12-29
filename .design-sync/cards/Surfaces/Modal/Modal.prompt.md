Modal — dc-modal: a dialog panel bounded by a 4px loud rule on the ground. Compose a title, body and dc-btn actions inside. No shadow, no scrim tint.

`dc-modal` is the dialog surface: a 4px loud rule around ground fill — the weight, not a shadow, lifts it off the page. Duochrome supplies no scrim colour (there are no greys); dim the background by inverting or hatching a backdrop layer if you need one. Put a title, body, and a right-aligned `dc-btn` action row inside.

## Usage
```html
<div class="dc-modal" role="dialog" aria-modal="true" style="max-width:420px">
  <h3 class="dc-h3">Destroy prod-eu?</h3>
  <p class="dc-body">This tears down 6 replicas. It cannot be undone.</p>
  <div style="display:flex;gap:12px;justify-content:flex-end">
    <button class="dc-btn">Cancel</button>
    <button class="dc-btn dc-btn--primary">Destroy</button>
  </div>
</div>
```
