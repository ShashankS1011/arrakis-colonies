# Lore Film Images Audit and Plan Licensing

This document records the licensing audit and cleanup verification for film images and structure plans in Arrakis Colonies.

## Film Images Audit (`lore/`)

1. **Publishability Policy**: Film stills, movie frames, and copyrighted screenshots from Dune films (1984 Lynch, 2021/2024 Villeneuve) and Dune video games are not publishable under open-source licenses (`CONTRIBUTING.md` Rule 2: *"No film, series or video game images, logos, music, sounds or models"*).
2. **Audit Verification**:
   - `lore/` contains only plain Markdown knowledge sheets (`lore/connaissance/01_*.md` through `12_*.md`).
   - All external film image files have been purged from the repository.
   - Text descriptions in `lore/connaissance/` describe lore and visual guidelines without distributing copyrighted media.

## Structure Plans & Schematics Audit (`pack/kubejs/data/dune/structure/`)

1. **Custom Structures**: All structure files under `pack/kubejs/data/dune/structure/` (`carryall.nbt`, `carryall_wreck.nbt`, `harkonnen_fort.nbt`, `ornithopter.nbt`, `ship_atreides.nbt`, `ship_corrino.nbt`, `ship_guild.nbt`, `ship_harkonnen.nbt`) are custom NBT structures built specifically for Arrakis Colonies.
2. **Licensing Compliance**: All custom NBT structures and KubeJS deployment recipes in `dune_schematics.js` comply with the project's CC BY-SA 4.0 asset licensing.
