# Kattakath design system, on the fleet's shared repo shape (github:ismailkattakath/repo-kit).
#
#   nix develop           → git
#   nix fmt               → treefmt (Nix, CSS, JS)
#   nix flake check       → treefmt, lint, version-header, ds-bundle, repo-shape and the
#                           generated-file drift checks
#   nix run .#ds-bundle   → ./ds-bundle: gallery.html and the upload for claude.ai
#   nix run .#write-files → regenerate .envrc, .editorconfig, devcontainer.json
#   CI (.github/workflows/ci.yml) runs the same flake check behind the required `gate` job.
#
# styles.css is formatted by the same biome settings as kattakath/ismail-landing, which carries a
# copy of it: the two must stay byte for byte the same.
{
  description = "Kattakath design system: one ink on paper, Roboto, and a yellow morning at the top of the page.";

  inputs = {
    repo-kit.url = "github:ismailkattakath/repo-kit";
    # One nixpkgs and one flake-parts for the whole fleet: follow the kit's.
    nixpkgs.follows   =   "repo-kit/nixpkgs"  ;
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

          treefmt.programs.biome = {
            enable = true;
            settings.formatter = {
              indentStyle = "space";
              lineWidth = 100;
            };
          };

          # The gallery and the claude.ai upload, built from the sources below. The build is also
          # the check on them: scripts/ds-bundle.py lists what it refuses.
          packages.ds-bundle =
            let
              src = lib.fileset.toSource {
                root = ./.;
                fileset = lib.fileset.unions [
                  ./styles.css
                  ./site.js
                  ./tokens.usage.json
                  ./BRAND.md
                  ./PICTURES.md
                  ./components
                  ./assets
                  ./fonts
                ];
              };
            in
            pkgs.runCommandLocal "ds-bundle"
              { nativeBuildInputs = [ (pkgs.python3.withPackages (ps: [ ps.markdown ])) ]; }
              ''
                python3 -I ${./scripts/ds-bundle.py} ${src} "$out"
              '';
          # Every preview and picture is valid too. Not the gallery: vnu can't read @layer.
          checks.ds-bundle =
            pkgs.runCommandLocal "ds-bundle-valid" { nativeBuildInputs = [ pkgs.validator-nu ]; }
              ''
                cd ${config.packages.ds-bundle}
                vnu --Werror --skip-non-html project
                vnu --Werror --svg $(find . -name '*.svg')
                touch "$out"
              '';

          # CSS, JS and HTML lint, accessibility rules and warnings included.
          checks.lint = pkgs.runCommandLocal "lint" { nativeBuildInputs = [ pkgs.biome ]; } ''
            cd ${./.}
            biome lint --error-on-warnings styles.css site.js $(find components -name '*.html')
            touch "$out"
          '';

          # `nix run .#ds-bundle [dir]`: write both to ./ds-bundle (or dir).
          apps.ds-bundle.program = pkgs.writeShellApplication {
            name = "ds-bundle";
            text = ''
              target=''${1:-ds-bundle}
              next=$(mktemp -d "''${target%/}.next.XXXX")
              cp -R ${config.packages.ds-bundle}/. "$next/"
              chmod -R u+w "$next"
              rm -rf "$target"
              mv "$next" "$target"
              echo "ds-bundle: wrote $target"
            '';
          };

          # The version on line 1 of styles.css must be the release CHANGELOG.md documents last.
          checks.version-header =
            let
              src = lib.fileset.toSource {
                root = ./.;
                fileset = lib.fileset.unions [
                  ./styles.css
                  ./CHANGELOG.md
                ];
              };
            in
            pkgs.runCommandLocal "version-header" { } ''
              css=$(head -n 1 ${src}/styles.css | sed -n 's/.*Kattakath design system, v\([0-9][0-9.]*\)$/\1/p')
              # Capture first, then take line 1: `sed | head` under pipefail can SIGPIPE sed.
              read -r log <<<"$(sed -n 's/^## \([0-9][0-9.]*\) .*/\1/p' ${src}/CHANGELOG.md)" || true
              if [ -z "$css" ] || [ "$css" != "$log" ]; then
                echo "styles.css line 1 names v''${css:-?}; CHANGELOG.md's top release is ''${log:-?}" >&2
                exit 1
              fi
              touch "$out"
            '';
        };
    };
}
