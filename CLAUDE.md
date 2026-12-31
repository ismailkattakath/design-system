# CLAUDE.md

Project instructions for Claude Code in this repository. Keep it short: what a new session
cannot learn from the code. README.md says what the system is, BRAND.md how to design with it.

## Commands

- `nix develop` (or direnv): the dev shell.
- `nix flake check`: every check: treefmt, `lint`, `version-header`, `ds-bundle`, `repo-shape` and
  the drift checks on the files repo-kit generates.
- `nix run .#ds-bundle`: build the gallery and the claude.ai upload into `ds-bundle/`.
- `nix run .#write-files`: regenerate .envrc, .editorconfig, .gitignore,
  .devcontainer/devcontainer.json, .github/dependabot.yml and .claude/settings.json from the
  `repoKit` options in flake.nix. Edit the options, never those files.
- `nix fmt`: format (Nix, CSS, JS).

## Conventions

- **`styles.css` is the source of truth.** Consumers copy it byte for byte. Any change to it, to
  `site.js` or to a file in `fonts/` or `assets/` is a release.
- **A release** bumps line 1 of `styles.css` and adds the matching top entry to `CHANGELOG.md`.
- **No value is written twice.** `scripts/ds-bundle.py` reads the token values out of `styles.css`.
  `tokens.usage.json` holds only the words. A new token needs its line there, or the build fails.
- **Every class has an example.** A class in `styles.css` that no `components/*/preview.html` uses
  fails the build, and so does a preview with a class that doesn't exist.
- A preview is a fragment: line 1 is its `@dsCard` marker, then markup, with layout for the stage
  only in its `<style>`. The build adds the document around it.
- There is no JS package, so Claude Code's `/design-sync` converter has nothing to convert here.
  Publish `ds-bundle/project/` as a Design System artifact instead, always to the same one,
  with `"editing": "code"` in its index: that keeps its page read-only, so this repository stays the
  one place to edit.
- Commits and PRs carry no AI attribution (.claude/settings.json sets it; CI's no-ai-trailer
  step enforces it).
