// A colony is never raided by its own House.
// MineColonies draws the raiders at random (barbarians = Harkonnen, norsemen = Sardaukar) and
// knows nothing about our Houses, which are stored in the colony's texture style (dune_colonies.js).
// - raid planned for the next night: its attacker is chosen here, among the enemies of the House;
// - raid of its own House already there (admin command, older save): called off, the enemy comes instead.
const RAID_HARKONNEN = 'barbarian_raid', RAID_SARDAUKAR = 'norsemen_raid'
// House -> raid types it can never receive
const RAIDS_ALLIES = {
  harkonnen: ['barbarian_raid'],
  corrino: ['norsemen_raid', 'norsemen_ship_raid']
}
const RAIDS_PILLARDS = {
  'minecolonies:barbarian': 'barbarian_raid', 'minecolonies:archerbarbarian': 'barbarian_raid', 'minecolonies:chiefbarbarian': 'barbarian_raid',
  'minecolonies:shieldmaiden': 'norsemen_raid', 'minecolonies:norsemenarcher': 'norsemen_raid', 'minecolonies:norsemenchief': 'norsemen_raid'
}
const RaidGestion = Java.loadClass('com.minecolonies.api.colony.IColonyManager')
const RaidReglages = Java.loadClass('com.minecolonies.api.colony.managers.interfaces.IRaiderManager$RaidSettings')
const RaidStatut = Java.loadClass('com.minecolonies.api.colony.colonyEvents.EventStatus')
const raidsPrevus = {}
let raidsTick = 0

const raidEnnemi = (maison) => {
  const allies = RAIDS_ALLIES[maison] || []
  const choix = [RAID_HARKONNEN, RAID_SARDAUKAR].filter(t => allies.indexOf(t) < 0)
  return choix[Math.floor(Math.random() * choix.length)]
}

// kept apart: Rhino refuses a const declared in a block that runs more than once
function raidPrevoir(raids, id, maison) {
  const prochain = raidEnnemi(maison)
  raids.setRaidNextNight(new RaidReglages(false, prochain, false, null, null))
  console.info('dune_raids: colony ' + id + ' (' + maison + '), next raid: ' + prochain)
}

ServerEvents.tick(event => {
  if (raidsTick++ % 20 != 0) return
  RaidGestion.getInstance().getAllColonies().forEach(colonie => {
    const id = String(colonie.getID()), maison = String(colonie.getTextureStyleId())
    const raids = colonie.getRaiderManager()

    if (!raids.willRaidTonight()) delete raidsPrevus[id]
    else if (raidsPrevus[id] != maison) {
      raidPrevoir(raids, id, maison)
      raidsPrevus[id] = maison
    }

    const allies = RAIDS_ALLIES[maison]
    if (!allies) return
    let annules = 0, lieu = null
    colonie.getEventManager().getEvents().values().forEach(ev => {
      if (allies.indexOf(String(ev.getEventTypeID().getPath())) < 0) return
      const statut = String(ev.getStatus())
      if (statut == 'DONE' || statut == 'CANCELED') return
      ev.setStatus(RaidStatut.DONE) // MineColonies then removes the raiders and their campfires
      lieu = ev.getSpawnPos()
      annules++
    })
    if (!annules) return
    const resultat = raids.raiderEvent(new RaidReglages(true, raidEnnemi(maison), false, null, lieu))
    console.info('dune_raids: colony ' + id + ' (' + maison + '), raid of its own House called off, replaced: ' + resultat)
  })

  // Raiders of an ended raid stay behind when their chunk was not loaded: an ally never keeps besieging
  const partants = [] // removed after the loop: the entity list must not change while it is read
  event.server.getAllLevels().forEach(niveau => niveau.getAllEntities().forEach(ent => {
    if (!ent) return
    const famille = RAIDS_PILLARDS[String(ent.type)]
    const colonie = famille && ent.getColony()
    if (colonie && (RAIDS_ALLIES[String(colonie.getTextureStyleId())] || []).indexOf(famille) >= 0) partants.push(ent)
  }))
  partants.forEach(ent => ent.discard())
})
