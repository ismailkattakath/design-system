One ink on paper. A yellow morning opens the page, ink closes it, and everything in between is type and rules.

The look is loud once and quiet after that. The picture at the top does the joking. The words, the tables and the resume stay neat and professional.

## Laws

1. **One typeface: Roboto.** Four weights: 400, 500, 700 and 800. Sentence case everywhere. Only code is monospaced.
2. **One ink on paper.** `color-ink` on `color-paper`. `color-sun` opens a page and ink closes it. The other colours stay in the sky of a picture.
3. **Rules, not boxes.** `rule-thin` (1px) inside a compact list or a table, `rule` (2px) between blocks and around content, `rule-thick` (4px) on a section head and a button. No rounded corner, no shadow, no blended gradient.
4. **Everything is a token.** Colours, sizes, gaps and rules come from the tokens. Don't write a value that a token already has.
5. **Phone first.** The plain rules are the phone layout. It changes at 760px, and once more at 900px.

## Colour

- Text is `fg`, and what reads on a fill is `on-fg`. A surface sets those two, and the text, rules, links, buttons and focus rings on it follow. That's how the `band` turns over.
- Text on yellow is ink. White on yellow can't be read.
- There is no grey. To make something quieter, make it smaller or lighter in weight, or leave it out.
- Nothing is said by colour alone. There is no red for an error and no green for success: say it in words.

## Type

- HTML elements carry the type, so plain `h1`, `h2`, `h3` and `p` are already right. Classes add layout.
- One `h1` a page, in the hero.
- Headings are tight and balanced. Paragraphs stop at `measure`.
- The sizes from `text-md` up grow with the window. Don't set a size at a breakpoint.

## Space and layout

- `space-1` to `space-8` are steps of 4px, for inside a block. The `space-fluid` steps grow with the window and are for between blocks.
- A page is a header, a hero, numbered sections, a band and a footer. Each section uses one layout: Stats, Split, Rows, Cards or Article.
- Anything you press is at least `target` high.

## States

- Hover and keyboard focus look the same: the fill and the words swap.
- Focus also has a ring, `focus` wide, in the colour of the text.
- Nothing is faded out to show a state.

## Motion

One thing moves: the header slides away when you scroll down and comes back when you scroll up. It takes `slide`. With reduced motion it still leaves and returns, at once. Don't add another.

## Words

- Plain words, short sentences, first person: "I caught it before production."
- Say what it does before you name the tool. If a word needs explaining, explain it in the next sentence: "A GPU is the expensive chip AI runs on."
- Figures over adjectives, and only figures someone may ask about: "Releases went from 4 hours to 20 minutes."
- Headings can have a little wit: "It said it was fine." The paragraph under one is straight.
- Buttons say what happens: "Book a call", "Read the case study".
- No exclamation marks, no emoji, no capitals for effect.

## Icons

There are none. Words do the job, and the menu button's three lines are drawn in CSS. Don't add an icon set.

## Logo

`assets/Logos/logo.svg` is the name as outlines, in ink: the first name heavy, the family name thin. Put it on paper or on yellow, never on ink. Don't redraw it, recolour it or set the name in another font to stand in for it.

## Not in this system

No form fields, dialogs, toasts, tabs or dark theme, because nothing has needed them yet. If a design needs one, build it from the laws above with these tokens, and say that it's new.
