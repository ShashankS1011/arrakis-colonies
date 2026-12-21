// Recipes of the faction armour sets (items: startup_scripts/dune_armures.js).
// Vanilla armour shapes with one faction ingredient (D) in the middle, so nothing collides.

ServerEvents.recipes(e => {
  const P = 'dune:plasteel_sheet'
  // faction: [body material, faction ingredient]
  const tissus = {
    atreides: [P, 'minecraft:green_dye'],
    harkonnen: [P, 'minecraft:red_dye'],
    corrino: [P, 'minecraft:gold_ingot'],
    fremen: ['minecraft:leather', 'dunemm:plastic_fibers'],
    smugglers: ['minecraft:leather', 'minecraft:iron_ingot'],
    bene_gesserit: ['minecraft:black_wool', 'dunemm:plastic_fibers']
  }
  const formes = { helmet: ['MMM', 'MDM'], chestplate: ['M M', 'MDM', 'MMM'], leggings: ['MMM', 'MDM', 'M M'], boots: ['MDM', 'M M'] }
  Object.keys(tissus).forEach(f => {
    Object.keys(formes).forEach(p => {
      e.shaped('dune:' + f + '_' + p, formes[p], { M: tissus[f][0], D: tissus[f][1] })
    })
  })
})
