// Shared colonies: the online FTB teammates of a colony owner become officers of
// that colony. Without this, a friend cannot open a chest or place a block there.
// Each rank is given once and remembered, so an owner can demote a teammate by hand.
// Leaving the team removes the rank we gave, never one given by the owner.
const TeamColonies = Java.loadClass('com.minecolonies.api.colony.IColonyManager')
const TeamApi = Java.loadClass('dev.ftb.mods.ftbteams.api.FTBTeamsAPI')
const TeamTag = Java.loadClass('net.minecraft.nbt.CompoundTag')
const TeamUUID = Java.loadClass('java.util.UUID')
const TeamList = Java.loadClass('java.util.ArrayList')

function shareColony(server, colony, manager, given) {
  const perms = colony.getPermissions()
  const owner = perms.getOwner()
  if (!owner) return
  const found = manager.getTeamForPlayerID(owner)
  if (!found.isPresent()) return
  const team = found.get()
  const members = team.getMembers()
  const key = `${colony.getDimension().location()}/${colony.getID()}/${owner}`
  const known = given.getCompound(key)
  let changed = false

  team.getOnlineMembers().forEach(p => {
    let id = String(p.uuid)
    if (id == String(owner) || known.contains(id)) return
    if (perms.getRank(p.uuid).getId() != perms.getRankNeutral().getId()) return
    // A player already listed as neutral has no other way to be promoted than setPlayerRank
    let ok = perms.getPlayers().containsKey(p.uuid)
      ? perms.setPlayerRank(p.uuid, perms.getRankOfficer(), server.overworld())
      : perms.addPlayer(p.uuid, p.username, perms.getRankOfficer())
    if (!ok) return
    known.putBoolean(id, true)
    changed = true
    p.tell(TR('team.officer', colony.getName()).color('gold'))
  })

  // Copied first: the loop removes keys, and Rhino's Array.from rejects a Java set
  new TeamList(known.getAllKeys()).forEach(k => {
    let uuid = TeamUUID.fromString(String(k))
    if (members.contains(uuid)) return
    if (perms.getRank(uuid).getId() == perms.getRankOfficer().getId()) perms.removePlayer(uuid)
    known.remove(k)
    changed = true
  })

  if (changed) given.put(key, known)
}

ServerEvents.tick(e => {
  const s = e.server
  if (s.tickCount % 100 != 50 || !TeamApi.api().isManagerLoaded()) return
  const d = s.persistentData
  const given = d.contains('dune_team_ranks') ? d.getCompound('dune_team_ranks') : new TeamTag()
  const manager = TeamApi.api().getManager()
  TeamColonies.getInstance().getAllColonies().forEach(c => shareColony(s, c, manager, given))
  d.put('dune_team_ranks', given)
})
