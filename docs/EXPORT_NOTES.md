# Export and verification notes

Generated from the native SolidCraft files on 2026-12-03 with SolidCraft CLI 0.51.2. The files in the project root were read but not edited or moved.

| Check | Result |
| --- | --- |
| Native designs | 30 part `.sc` files and 1 assembly `.sc` file |
| Original backups | 13 `.sc.bak` files preserved |
| STEP exports | 30 parts and 1 assembly |
| PNG previews | 30 individual parts and 9 assembly views |
| STEP reopen check | All 31 STEP files reopened with SolidCraft CLI and contained model bodies |
| Assembly STEP body count | 16 bodies, matching 16 placed occurrences in the native assembly |
| PNG check | All 39 images decoded at 1600 × 1200 pixels |
| Source integrity | SHA-256 hashes recorded for all 44 original files in `source_sha256.txt` and checked against the files after export |

The assembly STEP contains the 16 occurrences saved in `E0-ARM_V1.0_Montaj.sc`. It does not contain the separately modeled servos, gears, bearings, spacers, bearing carriers, shaft collar, or revised rotating table. An exported STEP is a static geometric representation; use the native `.sc` assembly for its joint definitions and linked jaw motion. The exploded PNG is a SolidCraft view generated with `scripts/exploded_view.json`; it does not change the native assembly or its STEP export.

## Manual steps before publication or manufacture

1. Review the assembly and representative STEP files visually in the target CAD viewer, especially surface orientation and part placement. CLI reopening confirms readable geometry, not production fitness.
2. Decide whether the separately modeled drive, gear, bearing, spacer, and collar designs should become a new assembly revision. Update the native CAD assembly first if that is intended, then regenerate exports and previews.
3. Confirm any mechanical specifications intended for publication, including exact purchased components, materials, tolerances, fasteners, loads, and tested motion limits. These have not been inferred from geometry.
4. Choose a license and confirm that all modeled third-party components and source assets may be published.
5. Confirm the repository contents and publication settings on GitHub after upload.

At export time, this project folder was untracked inside a Git worktree rooted at `/home/erdem/Masaüstü`; it was not a standalone Git repository. Select the intended repository layout before staging or publishing these files.

To rebuild, run `python3 scripts/build_portfolio.py` from the project folder or any other directory. The script finds sources relative to its own location.
