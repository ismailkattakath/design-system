Toast — dc-toast: a compact inverted (ink) notification bar. Inverted by default so it reads as a transient overlay against ground content.

`dc-toast` is a transient notification: inverted (ink fill, ground text) by default so it sits clearly above ground content without a shadow. Keep the message to a line or two; add a `dc-btn` (it re-keys inside the inverted surface) for an undo/action affordance.

## Usage
```html
<div class="dc-toast" role="status" style="display:flex;gap:16px;align-items:center">
  <span>Deploy queued — checkout-api → prod</span>
  <button class="dc-btn dc-btn--text">Undo</button>
</div>
```
