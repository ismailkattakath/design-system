// Duochrome Button — apply to a native <button> or <a>. Not a React component.
// Base (required): dc-btn.  Combine base + at most one variant + optional size.
export type DcButtonClass =
  | "dc-btn"          // base — ground fill, 2px ink rule, mono uppercase label
  | "dc-btn--fill"    // inverted (ink fill, ground text) — the primary action
  | "dc-btn--primary" // 1.0 alias of dc-btn--fill
  | "dc-btn--text"    // chromeless — underline-only, for tertiary actions
  | "dc-btn--sm"      // 10px label, tighter padding
  | "dc-btn--lg";     // 14px label, roomier padding, 4px rule (matches dc-frame)
// States are native: :hover inverts, :active thickens the rule to 4px (on
// --lg, already 4px, it swaps the hover inversion back), and the
// [disabled] / [aria-disabled="true"] attribute paints the 45° hatch.
// Inside .dc-invert the button re-keys automatically — add no extra class.
