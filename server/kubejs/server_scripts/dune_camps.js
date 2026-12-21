// Harkonnen camps: appear in the desert 60-120 blocks from a player,
// palisade + tents + spice chest, 3-5 soldiers + a captain.
// The garrison uses the MineColonies camp raiders: the client mod gives them Harkonnen armour and rifles.
// Test: /dune_camp [player]   (op, forces a camp near the player, no roll and no sand check)
//       /dune_camp_liste      (active camps)

const CAMP = {
  periode: 6000,      // attempt every 5 min
  chance: 0.35,       // probability per attempt
  max: 3,             // simultaneous active camps
  duree: 72000,       // a camp counts as active for 1 h (ticks)
  ecart: 250,         // minimum distance between two camps
  alerte: 150,        // radius of the "camp spotted" message
  aggro: 40           // radius within which soldiers target a player
}
// Garrison: riflemen (archers for the game) and one blade out of three.
const NOM_SOLDAT = '{"text":"Harkonnen","color":"red"}'
const NOM_CAPITAINE = '{"translate":"dune.npc.harkonnen_captain","color":"dark_red","bold":true}'
const attribut = (id, v) => `{id:"${id}",base:${v}d}`
const soldat = (pos, tags, tireur) => `summon minecolonies:${tireur ? 'camparcherbarbarian' : 'campbarbarian'} ${pos} ` +
  `{CustomName:'${NOM_SOLDAT}',Tags:["harkonnen","dune_camp"${tags}],PersistenceRequired:1b,` +
  `HandItems:[{id:"${tireur ? 'minecraft:bow' : 'dune:lame_harkonnen'}",count:1},{}],HandDropChances:[0f,0f],Health:24f,` +
  `attributes:[${attribut('minecraft:generic.max_health', 24)},${attribut('minecraft:generic.armor', 6)},${attribut('minecolonies:mc_mob_damage', 4)}]}`
const capitaine = (pos, tags) => `summon minecolonies:campchiefbarbarian ${pos} ` +
  `{CustomName:'${NOM_CAPITAINE}',Tags:["harkonnen","dune_camp","harkonnen_capitaine"${tags}],PersistenceRequired:1b,` +
  `HandItems:[{id:"dune:lame_kindjal",count:1},{}],HandDropChances:[0f,0f],Health:60f,` +
  `attributes:[${attribut('minecraft:generic.max_health', 60)},${attribut('minecraft:generic.armor', 14)},${attribut('minecolonies:mc_mob_damage', 6)}]}`

const getCamps = s => {
  const raw = String(s.persistentData.getString('dune_camps') || '')
  try { return raw ? JSON.parse(raw) : [] } catch (err) { return [] }
}
const setCamps = (s, l) => s.persistentData.putString('dune_camps', JSON.stringify(l))
// Is the ground there sand? (block tags read directly: runCommandSilent gives no usable result)
const surSable = (level, x, z) => {
  for (let y = 200; y > 20; y--) {
    let id = String(level.getBlock(x, y, z).id)
    if (id == 'minecraft:air' || id == 'minecraft:cave_air') continue
    return id.includes('sand') && !id.includes('sandworm')
  }
  return false
}
const actifs = s => {
  const l = getCamps(s).filter(c => s.tickCount - c.t < CAMP.duree && s.tickCount >= c.t)
  setCamps(s, l)
  return l
}

const estHarkonnen = p => String(p.persistentData.getString('faction')) == 'harkonnen'
const aAttaque = (ent, p) => { const m = ent.getLastHurtByMob(); return m != null && m.isPlayer() && m.username == p.username }
const joueurs = s => { const l = []; s.players.forEach(p => l.push(p)); return l }
const direction = (dx, dz) => TR('dir.' + ((Math.round(Math.atan2(dz, dx) / (Math.PI / 4)) + 8) % 8))

// Builds the camp; all commands are relative to the centre placed on the surface.
const construire = (s, dim, x, z, id) => {
  const at = `execute in ${dim} positioned ${x} 320 ${z} positioned over motion_blocking_no_leaves run `
  const r = c => s.runCommandSilent(at + c)
  // Four walls, 2 high ("fill hollow" on 2 layers would fill the inside too)
  const murs = (a, b, c, d, bloc) => {
    r(`fill ~${a} ~ ~${b} ~${c} ~1 ~${b} ${bloc}`)
    r(`fill ~${a} ~ ~${d} ~${c} ~1 ~${d} ${bloc}`)
    r(`fill ~${a} ~ ~${b} ~${a} ~1 ~${d} ${bloc}`)
    r(`fill ~${c} ~ ~${b} ~${c} ~1 ~${d} ${bloc}`)
  }
  r('fill ~-8 ~ ~-8 ~8 ~5 ~8 air')
  r('fill ~-7 ~-1 ~-7 ~7 ~-1 ~7 smooth_sandstone')
  murs(-7, -7, 7, 7, 'spruce_fence')                     // palisade
  r('fill ~-1 ~ ~-7 ~1 ~1 ~-7 air')                      // north entrance
  ;[[-7, -7], [7, -7], [-7, 7], [7, 7]].forEach(([a, b]) => {
    r(`fill ~${a} ~ ~${b} ~${a} ~2 ~${b} spruce_log`)
    r(`setblock ~${a} ~3 ~${b} lantern`)
  })
  // tents: [x1, z1, x2, z2, walls, roof, opening(x,z)]
  ;[[-6, -5, -2, -1, 'red_wool', 'red_terracotta', -4, -1],
    [2, -5, 6, -1, 'black_wool', 'red_terracotta', 4, -1],
    [2, 2, 6, 6, 'red_terracotta', 'black_wool', 4, 2]].forEach(([a, b, c, d, mur, toit, ox, oz]) => {
    murs(a, b, c, d, mur)
    r(`fill ~${a} ~2 ~${b} ~${c} ~2 ~${d} ${toit}`)
    r(`fill ~${a + 1} ~3 ~${b + 1} ~${c - 1} ~3 ~${d - 1} ${toit}`)
    r(`fill ~${ox} ~ ~${oz} ~${ox} ~1 ~${oz} air`)
  })
  r('setblock ~-5 ~ ~5 white_banner[rotation=8]{patterns:[{pattern:"dune:maison_harkonnen_toile",color:"white"}]}')
  r('setblock ~-3 ~ ~5 barrel')
  r('setblock ~4 ~ ~4 chest[facing=north]{Items:[' + [
    `{Slot:0b,id:"dunemm:spice",count:${8 + Math.floor(Math.random() * 17)}}`,
    `{Slot:1b,id:"dunemm:spice",count:${4 + Math.floor(Math.random() * 9)}}`,
    `{Slot:4b,id:"dune:solari",count:${10 + Math.floor(Math.random() * 21)}}`,
    `{Slot:9b,id:"minecraft:bread",count:6}`,
    `{Slot:10b,id:"minecraft:iron_ingot",count:${2 + Math.floor(Math.random() * 5)}}`,
    `{Slot:13b,id:"minecraft:golden_apple",count:1}`,
    `{Slot:16b,id:"minecraft:iron_nugget",count:${12 + Math.floor(Math.random() * 21)}}`,
    `{Slot:22b,id:"${Math.random() < 0.3 ? 'dune:fusil_harkonnen' : 'dune:fusil_pistolet_harkonnen'}",count:1}`
  ].join(',') + ']}')
  // garrison
  const n = 3 + Math.floor(Math.random() * 3)
  const pos = [[-4, -3], [4, -3], [-3, 2], [0, -5], [2, 1]]
  const tag = 'dune_camp_' + id
  for (let i = 0; i < n; i++) r(soldat(`~${pos[i][0]} ~ ~${pos[i][1]}`, `,"${tag}"`, i % 3 != 2))
  r(capitaine('~4 ~ ~5', `,"${tag}"`))
  r('setblock ~ ~ ~ campfire')   // last: it raises the surface every command starts from
  return n
}

// One attempt at a random spot. Kept apart from the loop: Rhino refuses a const declared twice in a loop body.
const essayerCamp = (p, force, camps) => {
  const s = p.server
  const dim = String(p.level.dimension)
  const a = Math.random() * Math.PI * 2, d = 60 + Math.random() * 60
  const x = Math.floor(p.x + Math.cos(a) * d), z = Math.floor(p.z + Math.sin(a) * d)
  if (!force && camps.some(c => c.dim == dim && Math.hypot(c.x - x, c.z - z) < CAMP.ecart)) return null
  // no other player nearby
  if (joueurs(s).some(q => String(q.level.dimension) == dim && Math.hypot(q.x - x, q.z - z) < 55)) return null
  if (!force && !surSable(p.level, x, z)) return null
  const id = String(s.tickCount) + '_' + Math.floor(Math.random() * 1000)
  const n = construire(s, dim, x, z, id)
  camps.push({ id: id, dim: dim, x: x, z: z, t: s.tickCount })
  setCamps(s, camps)
  console.info(`[dune_camps] camp ${id} (${n}+1 PNJ) en ${dim} ${x} ${z}`)
  return { x: x, z: z }
}

// Tries to place a camp around the player. force = ignores the sand check.
const lancerCamp = (p, force) => {
  const camps = actifs(p.server)
  if (!force && camps.length >= CAMP.max) return null
  let lieu = null
  for (let essai = 0; essai < 8 && !lieu; essai++) lieu = essayerCamp(p, force, camps)
  return lieu
}

// Periodic spawning
ServerEvents.tick(e => {
  const s = e.server
  if (s.tickCount % CAMP.periode != 0 || Math.random() > CAMP.chance) return
  const ps = joueurs(s).filter(p => !p.isSpectator() && !p.isCreative())
  if (ps.length == 0) return
  lancerCamp(ps[Math.floor(Math.random() * ps.length)], false)
})

// Proximity message + aggression toward players (never toward a Harkonnen player who has not attacked them)
ServerEvents.tick(e => {
  const s = e.server
  if (s.tickCount % 40 != 0) return
  const camps = s.tickCount % 200 == 0 ? actifs(s) : null
  s.players.forEach(p => {
    if (p.isSpectator()) return
    const dim = String(p.level.dimension)
    if (camps) camps.forEach(c => {
      if (c.dim != dim) return
      const d = Math.hypot(c.x - p.x, c.z - p.z)
      if (d > CAMP.alerte || p.persistentData.getString('camp_vu') == c.id) return
      p.persistentData.putString('camp_vu', c.id)
      p.tell(TR('camp.signalled', Math.round(d), direction(c.x - p.x, c.z - p.z)).color('red'))
      s.runCommandSilent(`execute as ${p.username} at @s run playsound minecraft:event.raid.horn hostile @s ~ ~ ~ 0.6 1`)
    })
    const ami = estHarkonnen(p)
    if (p.isCreative() && !ami) return
    p.level.getEntities().forEach(ent => {
      if (!ent.tags.contains('dune_camp') || !ent.isAlive() || ent.distanceTo(p) > CAMP.aggro) return
      if (!ent.getThreatTable) return
      const menaces = ent.getThreatTable()
      const cible = menaces.getTargetMob()
      if (ami) {
        if (cible && cible.isPlayer() && cible.username == p.username && !aAttaque(ent, p)) menaces.removeCurrentTarget()
      } else if (!cible || !cible.isAlive()) menaces.addThreat(p, 5)
    })
  })
})

// A House does not shoot its own: covers the short moment before the target is dropped.
EntityEvents.beforeHurt(e => {
  const p = e.entity
  const tireur = e.source.actual
  if (!tireur || !p.isPlayer() || !tireur.tags.contains('dune_camp')) return
  if (estHarkonnen(p) && !aAttaque(tireur, p)) e.cancel()
})

ServerEvents.commandRegistry(e => {
  const { commands: C, arguments: A } = e
  const go = (c, p) => {
    const r = lancerCamp(p, true)
    c.source.sendSystemMessage((r ? TR('camp.admin_created', r.x, r.z) : TR('camp.admin_fail')))
    return r ? 1 : 0
  }
  e.register(C.literal('dune_camp').requires(s => s.hasPermission(2))
    .executes(c => go(c, c.source.playerOrException))
    .then(C.argument('joueur', A.PLAYER.create(e)).executes(c => go(c, A.PLAYER.getResult(c, 'joueur')))))
  e.register(C.literal('dune_camp_liste').requires(s => s.hasPermission(2))
    .executes(c => {
      const l = actifs(c.source.server)
      c.source.sendSystemMessage((l.length ? Text.of(l.map(k => `${k.id} ${k.dim} ${k.x} ${k.z}`).join('\n')) : TR('camp.admin_none')))
      return l.length
    }))
})

// Worldgen structures (sietch, fortress): the "dune_spawn" markers become NPCs when a player approaches.
const FREM = (nom, prof) => `summon minecraft:villager ~ ~ ~ {CustomName:'${nom}',Tags:["fremen"],PersistenceRequired:1b,` +
  `VillagerData:{profession:"minecraft:${prof}",type:"minecraft:desert",level:3}}`
ServerEvents.tick(e => {
  const s = e.server
  if (s.tickCount % 40 != 20) return
  s.players.forEach(p => {
    const at = `execute at ${p.username} as @e[type=marker,distance=..48,tag=`
    if (!resultat(s, `${at}dune_spawn,limit=1] if entity @s`)) return
    s.runCommandSilent(`${at}harkonnen_g] at @s run ${soldat('~ ~ ~', '', Math.random() < 0.7)}`)
    s.runCommandSilent(`${at}harkonnen_capitaine] at @s run ${capitaine('~ ~ ~', '')}`)
    s.runCommandSilent(`${at}fremen_chef] at @s run ${FREM('{"translate":"dune.npc.fremen_naib","color":"gold"}', 'cartographer')}`)
    s.runCommandSilent(`${at}fremen_g] at @s run ${FREM('{"text":"Fremen","color":"gold"}', 'leatherworker')}`)
    if (resultat(s, `${at}fremen_chef,limit=1] if entity @s`))
      p.tell(TR('camp.sietch').color('gold'))
    if (resultat(s, `${at}harkonnen_capitaine,limit=1] if entity @s`)) {
      p.tell(TR('camp.fortress').color('red'))
      s.runCommandSilent(`execute as ${p.username} at @s run playsound minecraft:event.raid.horn hostile @s ~ ~ ~ 0.8 0.8`)
    }
    s.runCommandSilent(`${at}dune_spawn] run kill @s`)
  })
})
