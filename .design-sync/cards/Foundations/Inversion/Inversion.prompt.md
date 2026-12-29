Inversion — dc-invert flips a whole surface to ink ground / white ink. The primary state device: use for hover, selected, and emphasis blocks. Nested controls invert with it.

Inversion is the first of Duochrome's four state devices (the others: rule weight, 45° hatch, case+weight). Reach for `dc-invert` to carry hover, selection, primary emphasis, or a deliberately loud panel. Because there are no greys, the only way to make a block "active" is to swap ink and ground entirely. Controls placed inside `.dc-invert` (buttons, chips, focus rings) already have the inverted rules — don't re-style them.

## Usage
```html
<section class="dc-invert" style="padding:24px">
  <p class="dc-label">Live</p>
  <h3 class="dc-h3">prod is serving traffic</h3>
  <button class="dc-btn">View logs</button>
</section>
```
