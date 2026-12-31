// Duochrome picture frame. Apply to a <figure> or container that holds one
// <img> or inline <svg>. Not a React component.
export type DcFrameClass =
  | "dc-frame"        // 4px rule on all four sides, in the surface's ink or ground
  | "dc-frame--hang"; // no top rule: the picture runs off its surface's top edge
