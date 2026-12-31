Button — style a native <button>/<a> with dc-btn (mono, uppercase, 2px rule). Modifiers: --fill (inverted; --primary is the 1.0 alias), --text (underline-only), --sm/--lg. [disabled] renders hatched.

One button element, styled by class. `dc-btn` is the default (outlined); `dc-btn--fill` is the single inverted call-to-action per view; `dc-btn--text` is a chromeless tertiary action. Sizes `--sm`/`--lg` are optional; `--lg` carries the 4px line of a `dc-frame` picture, so use it beside one. Never build a "disabled grey" — set the native `disabled` attribute and Duochrome paints the 45° hatch. Labels are mono and uppercased by the CSS; write them in sentence case in your markup.

## Usage
```html
<button class="dc-btn dc-btn--fill">Deploy</button>
<button class="dc-btn">Cancel</button>
<button class="dc-btn dc-btn--text">View diff</button>
<button class="dc-btn" disabled>Locked</button>
<a class="dc-btn dc-btn--sm" href="#">Docs</a>
```
