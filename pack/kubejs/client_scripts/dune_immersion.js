// Immersion: hide items that lead nowhere in this pack (JEI).

RecipeViewerEvents.removeEntries('item', e => {
  // Cataclysm: only the pieces of the ancient desert quest stay visible
  e.remove(/^cataclysm:(?!(necklace_of_the_desert|desert_eye|sandstorm_in_a_bottle|remnant_skull|ancient_metal_(ingot|block|nugget))$).*/)
  // Ad Astra: rockets travel between Dune worlds only, the Solar System planets are closed
  e.remove(/^ad_astra:.*(moon|mars|venus|mercury|glacio|aeronos|strophar|permafrost|cheese).*/)
  // The portal to the dunemm copy of Arrakis cannot be built
  e.remove('dunemm:plasteel_portal_block')
  // Spawn eggs of mobs that never appear
  e.remove(/^minecraft:(zombie|zombie_villager|drowned|skeleton|stray|bogged|wither_skeleton|creeper|spider|cave_spider|enderman|endermite|witch|slime|magma_cube|phantom|silverfish|warden|breeze|blaze|ghast|zombified_piglin|piglin|piglin_brute|hoglin|shulker|vex|guardian|elder_guardian)_spawn_egg$/)
})
