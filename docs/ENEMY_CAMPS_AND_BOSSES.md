# Faction Military Camps and Desert Bosses

This document details the faction camp generation, guard AI behavior, and boss encounters in Arrakis Colonies.

## Armed Faction Camps (`server/kubejs/server_scripts/dune_camps.js`)

1. **Camp Spawning Logic**: Every 5 minutes (`CAMP.periode = 6000`), a 35% probability check (`CAMP.chance = 0.35`) attempts to spawn a faction camp 60–120 blocks away from active players in desert biomes (capped at 4 active camps simultaneously).
2. **Faction Types**:
   - **Harkonnen**: Crimson palisade camp with Harkonnen guards, archers, and a captain wielding Kindjal blades.
   - **Sardaukar (Corrino)**: Deepslate fortress camp with heavily armored Sardaukar troops.
   - **Atreides**: Oak & green wool outpost with Atreides spearmen and officers.
   - **Fedaykin (Fremen)**: Sandstone desert camp with Fremen warriors wielding crysknives.
   - **Smugglers**: Dark oak trading camp with smuggler raiders.
3. **Captain Defeat & Rewards**: Eliminating the camp captain breaks the camp structure, causing remaining guards to disperse and dropping faction loot chests (spice, solari, plasteel, faction blades).

## Desert Boss Encounters

1. **Boss Entities**: Special boss encounters (e.g. Harkonnen Commander / Corrino General) utilize EntityJS / Cataclysm entity components with enhanced health, armor, and custom weapon attacks.
