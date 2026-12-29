Card — dc-card: a 2px-ruled panel (26px pad, no radius, no shadow). dc-card--hover inverts the whole card on hover for clickable cards.

`dc-card` is the basic bounded surface: a 2px rule, square corners, no shadow, generous padding. Add `dc-card--hover` when the whole card is a link/target — hover inverts it wholesale. Compose type-scale and controls inside freely.

## Usage
```html
<article class="dc-card dc-card--hover">
  <p class="dc-label">Deploy</p>
  <h3 class="dc-h3">checkout-api → prod</h3>
  <p class="dc-body">Rolling update, 6 of 6 replicas ready.</p>
</article>
```
