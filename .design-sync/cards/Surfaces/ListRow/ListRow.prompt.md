ListRow — dc-row: a grid list row divided by 1px hair rules that inverts on hover. Use for navigable lists; combine with dc-label/dc-meta/dc-num inside.

`dc-row` is one line of a navigable list: a CSS grid divided from its neighbours by a 1px hair rule, inverting wholesale on hover. Set `grid-template-columns` inline (or in your layout CSS) for the cell arrangement. Rows are commonly links — the class removes the underline for you. Compose `dc-label`, `dc-meta`, `dc-num`, and chips inside.

## Usage
```html
<a class="dc-row" href="#" style="grid-template-columns:1fr auto auto">
  <span>checkout-api</span>
  <span class="dc-chip dc-chip--on">prod</span>
  <span class="dc-num">142 ms</span>
</a>
```
