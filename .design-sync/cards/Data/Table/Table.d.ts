// Duochrome data table. Apply to a native <table>. Not a React component.
export type DcTableClass =
  | "dc-table"  // <table> — collapsed borders; mono uppercase <th>
  | "dc-num";   // <td>/<th> modifier — right-aligned Roboto Mono figures
// <th> get a 2px underline; rows a 1px hair rule; the last row a 2px rule.
