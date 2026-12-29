// Duochrome state devices — expressed through CSS variables, not classes.
// Rule weights (borders): var(--rule-hair) 1px · var(--rule-base) 2px
//   · var(--rule-loud) 4px · var(--rule-bar) 12px.
// The 45° hatch (disabled / empty / uncommitted): background: var(--hatch)
//   (or var(--hatch-inv) on an inverted surface).
// Emphasis is carried by case + weight, never colour.
export type DcRuleVar = "--rule-hair" | "--rule-base" | "--rule-loud" | "--rule-bar";
export type DcHatchVar = "--hatch" | "--hatch-inv";
