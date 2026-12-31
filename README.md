# Kattakath design system

One ink on paper, Roboto, and a yellow morning at the top of the page. This is the look of
[ismail.kattakath.com](https://ismail.kattakath.com), and the one place it is kept.

It is plain CSS on plain HTML. There is no package to install and no component library.

## Use it

Copy `styles.css` and `fonts/` next to each other, add `site.js` if the page has the header, then:

```html
<link rel="stylesheet" href="styles.css">
<script src="site.js" type="module"></script>
```

Copy them byte for byte and don't edit the copy. A change goes here first.

## What is where

| Path | What it is |
| --- | --- |
| [`BRAND.md`](BRAND.md) | How to design with it: the laws, colour, type, space, words |
| [`PICTURES.md`](PICTURES.md) | How to draw a picture that belongs |
| `styles.css` | Everything the look is made of: tokens, elements, components |
| `site.js` | The header leaving on the way down and returning on the way up |
| `tokens.usage.json` | One line on when to use each token. The values stay in `styles.css` |
| `components/` | One folder a component: when to use it, and a live example |
| `assets/`, `fonts/` | The logo, the crew picture and Roboto |
| `CHANGELOG.md` | Releases |

## Look at it, and send it to Claude

```sh
nix run .#ds-bundle
```

This writes two things into `ds-bundle/`:

- `gallery.html`: every component on one page. Open it in a browser.
- `project/`: the same system in the shape of a Design System on claude.ai. Its token file, fonts,
  previews and guides are all made from the files above. Ask Claude to publish that folder as your
  design system, and to update the same one after each release. Its page there is read-only, so a
  change is always made here.

## Licence

Code: [MIT](LICENSE). Roboto: [SIL Open Font License](fonts/OFL.txt). The logo and the pictures come
from ismail.kattakath.com and keep that site's licence,
[CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/).
