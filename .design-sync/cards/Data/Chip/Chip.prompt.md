Chip — dc-chip: small mono uppercase pill with a 1px rule for tags/status. dc-chip--on inverts it (active/selected). Re-keys inside dc-invert.

A `dc-chip` is a compact mono, uppercase pill with a 1px hairline rule — use it for tags, environments, states, filters. `dc-chip--on` inverts it to signal the active/selected/"on" member of a set (the on/off contrast is inversion, not colour). Chips re-key correctly inside a `.dc-invert` surface.

## Usage
```html
<span class="dc-chip">staging</span>
<span class="dc-chip dc-chip--on">prod</span>
<span class="dc-chip">read-only</span>
```
