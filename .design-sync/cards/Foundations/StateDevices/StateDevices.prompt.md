State devices — the vocabulary that replaces colour: rule weight (1/2/4/12px), the 45° hatch for disabled/empty/uncommitted, and case+weight for emphasis. No greys, no shadows.

With no colour, four devices carry every state: **inversion** (hover/selected/primary), **rule weight** (divide 1px, group 2px, alarm/destructive 4px, one deliberate 12px bar per surface), **45° hatch** (disabled, empty, uncommitted — never below 3px stripe), and **case + weight** (emphasis, error text, labels). Grow a border rather than tint it; hatch a region rather than grey it out.

## Usage
```html
<div style="border-bottom: var(--rule-bar) solid currentColor"></div>
<button class="dc-btn" disabled>Locked</button>       <!-- hatched -->
<div class="dc-empty">no runs yet</div>               <!-- hatched empty -->
```
