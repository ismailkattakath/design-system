Frame — dc-frame: the 4px line around a picture, the one place colour may appear. dc-frame--hang drops the top line and runs the picture off the top edge of its surface.

Put exactly one `<img>` or inline `<svg>` in a `dc-frame`. The picture itself follows `PICTURES.md`: flat bright colour, thick `#1d1b2e` outlines, an orange robot in a yellow hard hat, no gradients. One framed picture per surface. The line takes the surface's own ink or ground and matches `dc-btn--lg`, so a picture and the button beside it read as one set. For `--hang`, place the figure flush with the top edge and leave equal space to its right and below it. Always give the picture `alt` text and its `width` and `height`.

## Usage
```html
<figure class="dc-frame"><img src="crew.svg" width="1110" height="1000" alt="An engineer briefs a crew of robots at a building site"></figure>
<section class="dc-invert">
  <figure class="dc-frame dc-frame--hang"><img src="crew-tall.svg" width="780" height="518" alt="…"></figure>
</section>
```
