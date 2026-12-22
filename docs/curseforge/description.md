# Arrakis Colonies (beta)

**Unofficial fan project. Not affiliated with, endorsed by or sponsored by Herbert Properties, Legendary Entertainment or any other rights holder of *Dune*.**

**NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT.**

A cooperative desert-planet pack for Minecraft 1.21.1 (NeoForge). You arrive next to a wreck in the deep desert, find water and shade, swear an oath to a House, and grow a colony with your friends.

## What you do

- **Survive the desert.** Heat and thirst matter. Sandworms hunt on the open sand.
- **Found a colony** with MineColonies: citizens, guards, caravans.
- **Choose a side.** Swear your oath in the quest book. Reputation with each faction unlocks trades and gear.
- **Harvest spice**, trade it, and build with Create.
- **Take to the air** with Create Aeronautics.

## Honest state of the beta

This is version 0.1.0, a first public test. Expect rough edges.

- Six factions have their own outfits, armour, weapons, banners, camps and quest chapter. House Harkonnen is the most detailed; the others still need polish.
- Caladan, Giedi Prime and Kaitain can be visited by Guild ship, for a fare in Solari or spice. They have terrain, a port and local dangers, but few buildings beyond the port.
- Ships you build with Create Aeronautics fly within one planet. Only the Guild travels between worlds.
- The quest book is available in 11 languages. The translations need review by native speakers, and the guide book title is still in French.
- The colony loop (combat, work, spice blows, reputation) has had little play testing.
- Performance with many players has not been measured.
- Worlds from this beta may not carry over to later versions. Back up before updating.

## Requirements

- Minecraft 1.21.1 through the CurseForge App
- Allocate 8 GB of memory to the pack
- Playing with friends: see the guide below

## Installing

1. In the CurseForge App, search for **Arrakis Colonies** and press **Install**.
2. In the app settings for the pack, set the memory to about 8192 MB.
3. Press **Play** and create a new world. You start on Arrakis and receive a guide book.

## Playing with friends

**Small group, no server:** one player opens their world to LAN. Friends outside your network need a port forward or a virtual network tool of your choice.

**Dedicated server:**

1. Download the **server pack** listed under the additional files of the same release.
2. Unzip it into an empty folder. You need Java 21.
3. DuneCraft cannot be redistributed: download `dunemm` 1.1.0 from [its CurseForge page](https://www.curseforge.com/minecraft/mc-mods/dune-minecraft-mod) and put it in the `mods` folder.
4. Read the Minecraft EULA, then set `eula=true` in `eula.txt`.
5. Run `start.bat` (Windows) or `sh start.sh` (Linux). The first run downloads the mods and installs NeoForge.
6. Open TCP port 25565. For voice chat, also open UDP port 24454.

Everyone must use the same pack version as the server. The pack is made for co-op: the server pack turns player-versus-player combat off (`pvp` in `server.properties`).

## AI assistance

Part of this project (code, scripts, configuration, translations, textures, 3D shapes, this page and its artwork) was made with the help of an AI assistant (Claude by Anthropic). Problems may remain: please report them. Artists, builders and translators are welcome to improve or replace anything.

## Credits and licences

- Code and scripts: GPL-3.0. Original assets: CC BY-SA 4.0.
- Every mod in the pack belongs to its authors and keeps its own licence. The full list is on the pack's dependencies page.
- **DuneCraft** is All Rights Reserved. The pack only references its CurseForge file and does not redistribute it.
- **Sandworm Mod**, unofficial NeoForge 1.21.1 port, is under LGPL-3.0-or-later. Source: https://git.tilera.org/Anvilcraft/desert-behemoths-sandworms
- *Dune* names and settings belong to their owners. Our licences grant no right to them.

## Help and feedback

- Discord: https://discord.gg/n4HpGjGFJe
- Source and bug reports: https://github.com/benjibossk/arrakis-colonies

If you hold rights to something here and want it changed or removed, open an issue on GitHub and we will act promptly.
