// Duochrome chip / status pill. Apply to a <span>. Not a React component.
export type DcChipClass =
  | "dc-chip"      // outlined mono uppercase pill — tag / dimension / status
  | "dc-chip--on"; // inverted (ink fill) — active / selected / "on"
// Inside .dc-invert both re-key automatically.
