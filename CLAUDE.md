# CLAUDE.md

Project instructions for Claude Code in this repository. Keep it short: what a new session
cannot learn from the code. README.md says what Duochrome is.

## Commands

- `nix develop` (or direnv): the dev shell.
- `nix flake check`: every check: treefmt, `version-header`, `doc-facts`, `ds-bundle`,
  `repo-shape` and the drift checks on the files repo-kit generates.
- `nix run .#ds-bundle`: build the Claude Design upload into `ds-bundle/`.
- `nix run .#write-files`: regenerate .envrc, .editorconfig, .gitignore,
  .devcontainer/devcontainer.json, .github/dependabot.yml and .claude/settings.json from the
  `repoKit` options in flake.nix. Edit the options, never those files. LICENSE is not
  generated (`license.spdx = null` keeps the committed one).
- `nix fmt`: format (Nix only).

## Conventions

- **`duochrome.css` is the source of truth, byte for byte.** Consumers vendor it and pin
  its sha256, so never reformat it; any change is a release.
- **A release** bumps line 1 of `duochrome.css` and adds the matching top entry to
  `CHANGELOG.md` (`version-header` fails when they differ).
- **Doc facts follow the CSS.** README.md and `.design-sync/conventions.md` restate the
  laws and state devices; the `doc-facts` check holds their rule weights, ink/ground, Roboto
  weights, hatch width, device list and law count to `duochrome.css` and to each other.
- **`PICTURES.md` is the one home of the picture style** (colours, lines, robots, lettering).
  The CSS holds only the frame, so no colour token can leak into a page.
- `.design-sync/` holds the Claude Design upload's sources (header, taxonomy, `cards/`);
  `nix run .#ds-bundle` builds it into the untracked `ds-bundle/` (the `ds-bundle` check
  builds it in CI). See `.design-sync/NOTES.md`.
- Commits and PRs carry no AI attribution (.claude/settings.json sets it; CI's no-ai-trailer
  step enforces it).
