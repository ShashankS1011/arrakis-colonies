# Named NPCs (Easy NPC)

Eight original 64x64 player-format skins with ready-made Easy NPC presets. Generator:
`python tools/pnj_skins_dune.py [--preview out.png]` (skins in `server/kubejs/assets/dune/textures/entity/npc/`,
presets in `server/kubejs/data/dune_peuples/easy_npc/preset/humanoid/`). Skins are client assets (they travel with
the pack); presets are server data (`/reload` after changing them).

Each preset gives a named, invulnerable, persistent humanoid NPC that looks at players. No dialogue or trade:
add them in game with the Easy NPC wand.

## Spawn

As an operator, standing where the NPC should appear:

    /easy_npc preset import data dune_peuples:easy_npc/preset/humanoid/<name>.npc.snbt ~ ~ ~

| `<name>` | Who |
|---|---|
| `reverend_mother` | Bene Gesserit Reverend Mother |
| `sister_a` | Bene Gesserit sister, veiled |
| `sister_b` | Bene Gesserit sister |
| `guild_agent` | Spacing Guild agent |
| `choam_factor` | CHOAM factor |
| `smuggler_boss` | Smuggler boss |
| `fremen_naib` | Fremen naib |
| `atreides_officer` | Atreides officer |
