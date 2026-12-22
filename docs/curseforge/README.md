# CurseForge page material

| Field | File |
| --- | --- |
| Name | Arrakis Colonies |
| Summary | `summary.txt` |
| Description | `description.md` |
| Changelog of the first file | `changelog-0.1.0.md` |
| Logo (400x400) | `logo.png` |
| Banner for the gallery | `banner.png` |
| Screenshots still to take | `screenshots.md` |

Project: ID 1893445, slug `arrakis-colonies`, https://authors.curseforge.com/#/projects/1893445.
Created on 2026-12-21; not public until the first file is uploaded and a moderator approves it.

Redraw the logo and banner with `python docs/curseforge/make_art.py`.

## Publishing a release

1. Rebuild `dune-pillards` from this repository, then run
   `python tools/build_release.py --out <folder outside the repo> --jar <dune-pillards jar> --mods-dir <tested server mods folder>`.
2. Our own jars and the sandworm jar are not on the CurseForge approved list for embedding. Either publish our jars as CurseForge mod projects (then pass `--cf-mod PROJECT:FILE`) or request approval: https://forms.gle/LFeb1hcAtNeTcuNW8
3. CurseForge does not accept hand-edited manifests: import the built zip into the CurseForge App, check that it launches, and export it again from the app.
4. Upload that export, then add the server pack with "Upload Additional File" on the same release.
