# Duochrome, on the fleet's shared repo shape (github:ismailkattakath/repo-kit).
#
#   nix develop           → git
#   nix fmt               → treefmt (nixfmt; *.css and *.md are left byte-for-byte as written)
#   nix flake check       → treefmt + toolchain-complete + the generated-file drift checks
#                           + version-header (line 1 of duochrome.css names CHANGELOG's top version)
#   nix run .#write-files → regenerate .envrc, .editorconfig, devcontainer.json
#
# No CSS/Markdown formatter on purpose: consumers vendor duochrome.css byte-exact and pin its
# sha256 (kattakath/ismail-landing's `design-system` CI job), so a reflow would read as a release.
{
  description = "Duochrome, a two-value design system: pure black ink on pure white ground, Roboto type, nothing in between.";

  inputs = {
    repo-kit.url = "github:ismailkattakath/repo-kit";
    # One nixpkgs and one flake-parts for the whole fleet: follow the kit's.
    nixpkgs.follows = "repo-kit/nixpkgs";
    flake-parts.follows = "repo-kit/flake-parts";
  };

  outputs =
    inputs@{ flake-parts, repo-kit, ... }:
    flake-parts.lib.mkFlake { inherit inputs; } {
      imports = [ repo-kit.flakeModules.default ];

      repoKit = {
        name = "design-system";
        license = {
          # null: keep the hand-wrapped MIT LICENSE as committed (same text and holder as
          # ismailkattakath/website) instead of the kit's re-wrapped copy. year/holder stay
          # set because the options require them.
          spdx = null;
          year = "2026";
          holder = "Ismail Kattakath";
        };
        # The fleet's .gitignore baseline plus this repository's own build and sync outputs.
        gitignore = {
          enable = true;
          extra = ''
            ds-bundle/
            .ds-sync/
            .design-sync/.cache/
            .design-sync/learnings/
            .design-sync/node_modules
            .claude/worktrees/
          '';
        };
        # .claude/settings.json with the fleet's attribution block (no AI trailers or footers).
        claude.enable = true;
        # The repo-shape check: CLAUDE.md, the attribution block, LICENSE, the shared CI jobs,
        # and kattakath/.github pins no more than one release behind.
        shape.enable = true;
      };

      perSystem =
        {
          config,
          lib,
          pkgs,
          ...
        }:
        {
          repoKit = {
            devPackages = [ pkgs.git ];
            requiredBins = [ "git" ];
          };

          # The Claude Design upload (ds-bundle/), built from duochrome.css, the upload header
          # the picture style and the committed cards (scripts/ds-bundle.py). The fonts are Google
          # Fonts' latin subsets, pinned by hash.
          packages.ds-bundle =
            let
              src = lib.fileset.toSource {
                root = ./.;
                fileset = lib.fileset.unions [
                  ./duochrome.css
                  ./PICTURES.md
                  ./.design-sync/conventions.md
                  ./.design-sync/NOTES.md
                  ./.design-sync/cards
                ];
              };
              roboto = pkgs.fetchurl {
                url = "https://fonts.gstatic.com/s/roboto/v51/KFO7CnqEu92Fr1ME7kSn66aGLdTylUAMa3yUBHMdazQ.woff2";
                sha256 = "0a44e0bb6ba5c8537e8814c148ef7755f1bce12112361231f595ecc584a18d7a";
              };
              mono = pkgs.fetchurl {
                url = "https://fonts.gstatic.com/s/robotomono/v31/L0x5DF4xlVMF-BfR8bXMIjhLq3-cXbKD.woff2";
                sha256 = "2ed6ac9efae6d21f51b2946176a0eef79a4043d643f9ac976e66d7fc4d57803a";
              };
              # Not "Big Shoulders": without an opsz setting that family serves the small-text cut.
              display = pkgs.fetchurl {
                url = "https://fonts.gstatic.com/s/bigshouldersdisplay/v24/fC1MPZJEZG-e9gHhdI4-NBbfd2ys3SjJCx12wPgf9g-_3F0YdSY8FFkwSDH92ZWI0g.woff2";
                sha256 = "95eeb8f4e4dc4cea9a2599c96305760c4c55e80f5214e80d20bee55bca4289f2";
              };
            in
            pkgs.runCommandLocal "ds-bundle" { nativeBuildInputs = [ pkgs.python3 ]; } ''
              python3 -I ${./scripts/ds-bundle.py} ${src} "$out" ${roboto} ${mono} ${display}
            '';
          # Every flake check builds it, so a change to duochrome.css, the header or a card that
          # breaks the upload fails CI.
          checks.ds-bundle = config.packages.ds-bundle;

          # `nix run .#ds-bundle [dir]`: write the upload to ./ds-bundle (or dir). The manual
          # render screenshots (_screenshots/) of an earlier build are kept.
          apps.ds-bundle.program = pkgs.writeShellApplication {
            name = "ds-bundle";
            text = ''
              target=''${1:-ds-bundle}
              next=$(mktemp -d "''${target%/}.next.XXXX")
              cp -R ${config.packages.ds-bundle}/. "$next/"
              chmod -R u+w "$next"
              if [ -d "$target/_screenshots" ]; then mv "$target/_screenshots" "$next/"; fi
              rm -rf "$target"
              mv "$next" "$target"
              echo "ds-bundle: wrote $target"
            '';
          };

          # The version a consumer's pin checks (`head -n 1 | grep "Duochrome design system,
          # v<ver>"`) must be the release CHANGELOG.md documents last.
          checks.version-header =
            let
              src = lib.fileset.toSource {
                root = ./.;
                fileset = lib.fileset.unions [
                  ./duochrome.css
                  ./CHANGELOG.md
                ];
              };
            in
            pkgs.runCommandLocal "version-header" { } ''
              css=$(head -n 1 ${src}/duochrome.css | sed -n 's/.*Duochrome design system, v\([0-9][0-9.]*\)$/\1/p')
              # Capture first, then take line 1: `sed | head` under pipefail can SIGPIPE sed.
              read -r log <<<"$(sed -n 's/^## \([0-9][0-9.]*\) .*/\1/p' ${src}/CHANGELOG.md)" || true
              if [ -z "$css" ] || [ "$css" != "$log" ]; then
                echo "duochrome.css line 1 names v''${css:-?}; CHANGELOG.md's top release is ''${log:-?}" >&2
                exit 1
              fi
              touch "$out"
            '';

          # The facts README.md and the Claude Design upload header restate (rule weights,
          # ink/ground, Roboto weights, hatch width, the four devices, the three laws) must
          # equal duochrome.css and each other; the component count must agree across
          # .design-sync/config.json and NOTES.md (scripts/doc-facts.py).
          checks.doc-facts =
            let
              src = lib.fileset.toSource {
                root = ./.;
                fileset = lib.fileset.unions [
                  ./duochrome.css
                  ./README.md
                  ./.design-sync/conventions.md
                  ./.design-sync/config.json
                  ./.design-sync/NOTES.md
                ];
              };
            in
            pkgs.runCommandLocal "doc-facts" { nativeBuildInputs = [ pkgs.python3 ]; } ''
              python3 -I ${./scripts/doc-facts.py} ${src} > "$out"
            '';
        };
    };
}
