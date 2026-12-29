// Duochrome form field. Compose a dc-field wrapper (grid, gap) with a mono
// dc-label and one control. Not a React component.
export type DcFieldClass =
  | "dc-field"        // wrapper: label + control stacked
  | "dc-input"        // <input>  — 2px ink rule, Roboto
  | "dc-select"       // <select>
  | "dc-textarea"     // <textarea>
  | "dc-input--error" // control modifier — thickens the rule to 4px
  | "dc-error";       // error message — bold, uppercase, tracked
// Native [disabled] on a control paints the 45° hatch. Pair dc-label from the
// type scale as the field label.
