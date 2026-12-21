// Weapons with an effect of their own.

// ---------- Gom Jabbar: the needle barely wounds, meta-cyanide does the rest ----------
EntityEvents.beforeHurt(e => {
  const a = e.source.actual
  // only a hand-to-hand strike: a dart fired while holding the needle in hand is not poisoned
  if (!a || !a.isLiving() || !e.source.immediate || e.source.immediate.id != a.id) return
  if (a.mainHandItem.id != 'dune:lame_gom_jabbar' || !e.entity.isLiving()) return
  e.entity.potionEffects.add('minecraft:poison', 120, 1)
  e.entity.potionEffects.add('minecraft:weakness', 120, 0)
})
