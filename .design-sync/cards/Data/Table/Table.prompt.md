Table — dc-table: mono uppercase headers on a 2px rule, hair-rule rows, 2px closing rule. dc-num right-aligns monospace figures. Left-aligned by default.

A native table with `dc-table`. Headers become mono, uppercase, tracked, on a 2px rule; body rows divide with 1px hair rules and the last row closes with a 2px rule. Numeric cells take `dc-num` for right-aligned monospace figures so columns line up. Keep headers uppercase (structure) and cell content sentence case (meaning).

## Usage
```html
<table class="dc-table">
  <thead><tr><th>Service</th><th>Env</th><th class="dc-num">p99 ms</th></tr></thead>
  <tbody>
    <tr><td>checkout-api</td><td>prod</td><td class="dc-num">142</td></tr>
  </tbody>
</table>
```
