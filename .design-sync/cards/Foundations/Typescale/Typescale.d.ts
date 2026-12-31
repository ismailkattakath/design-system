// Duochrome type scale — apply ONE class to a text element (h1/p/span/etc.).
// Roboto (sans) except dc-label & dc-meta (Roboto Mono, uppercase) and dc-display
// (Big Shoulders Display).
export type DcTypeClass =
  | "dc-display" // 150px / 900 Big Shoulders Display — the one biggest headline or sign
  | "dc-h1"      // 72px / 700
  | "dc-h2"      // 38px / 700
  | "dc-h3"      // 24px / 700
  | "dc-lead"    // 28px / 300 — standfirst / intro
  | "dc-body"    // 16px / 400 — paragraphs, max 78ch
  | "dc-small"   // 13px / 400 — captions, fine print
  | "dc-label"   // 12px mono / 500 — UPPERCASE structural labels, eyebrows, nav
  | "dc-meta";   // 11px mono — metadata, timestamps, IDs
