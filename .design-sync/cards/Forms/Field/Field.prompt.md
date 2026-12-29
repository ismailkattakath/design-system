Field — dc-field wraps a dc-label + control (dc-input / dc-select / dc-textarea). Error: dc-input--error + dc-error message (4px rule). Disabled inputs render hatched.

A field is a `dc-field` grid holding a `dc-label` and one control. Controls share a 2px ink rule and Roboto text; the placeholder is real ink at Light weight. Error state is **not red** — thicken the control rule with `dc-input--error` and add a bold uppercase `dc-error` line beneath. Disabled controls take the native `disabled` attribute and render hatched.

## Usage
```html
<label class="dc-field">
  <span class="dc-label">Service name</span>
  <input class="dc-input" value="checkout-api" />
</label>
<label class="dc-field">
  <span class="dc-label">Region</span>
  <input class="dc-input dc-input--error" value="" placeholder="required" />
  <span class="dc-error">Pick a region</span>
</label>
```
