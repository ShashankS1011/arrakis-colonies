# Desert Worldgen, Sandstorms, and Ecological Testing Stations

This document details the worldgen mechanics, weather dynamics, and dungeon structures in Arrakis Colonies.

## Arrakis Dimension & Biomes (`server/kubejs/server_scripts/dune_terrain.js`)

1. **Custom Dimension (`dune:arrakis`)**: Arrakis is configured as a custom desert planet dimension with 5 specialized biomes (`dune:erg`, `dune:deep_desert`, `dune:rocky_plateau`, `dune:spice_fields`, `dune:basin`).
2. **Deep Desert Regeneration**: The Deep Desert biome is designed for weekly chunk regeneration to refresh spice blows and sand deposits without affecting claimed player colonies.

## Weather & Sandstorm Dynamics (`server/kubejs/server_scripts/dune_survival.js`)

1. **Coriolis Sandstorms**: Periodic sandstorms reduce visibility, impair movement, and accelerate water loss for unprotected surface travelers.
2. **Shelter Protection**: Building enclosed sandstone structures or staying under rock overhangs protects players from sandstorm damage and dehydration.

## Ecological Testing Stations & Dungeons

1. **Abandoned Testing Stations**: Ancient Imperial ecological stations generate as underground dungeons containing water purification equipment, seeds, and old research logs.
