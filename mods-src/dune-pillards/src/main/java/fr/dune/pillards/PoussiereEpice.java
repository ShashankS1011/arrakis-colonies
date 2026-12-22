package fr.dune.pillards;

import net.minecraft.client.particle.DragonBreathParticle;
import net.minecraft.core.particles.ParticleTypes;
import net.neoforged.neoforge.client.event.RegisterParticleProvidersEvent;

/** The spice blows vanilla dragon breath, which is purple. No dragon here: make it cinnamon dust. */
final class PoussiereEpice {
    private PoussiereEpice() {}

    static void particules(RegisterParticleProvidersEvent e) {
        e.registerSpriteSet(ParticleTypes.DRAGON_BREATH, images -> {
            var base = new DragonBreathParticle.Provider(images);
            return (type, monde, x, y, z, vx, vy, vz) -> {
                var p = base.createParticle(type, monde, x, y, z, vx, vy, vz);
                if (p != null) {
                    float t = monde.random.nextFloat();
                    p.setColor(0.72f + 0.26f * t, 0.36f + 0.24f * t, 0.10f + 0.12f * t);
                }
                return p;
            };
        });
    }
}
