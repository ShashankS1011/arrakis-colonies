package fr.dune.vehicles;

import net.minecraft.world.phys.Vec3;

/** Tuning of the three vehicles. Speeds are in blocks per tick, seats in blocks (right, up, forward). */
public enum VehicleKind {
    SANDBIKE("sandbike", 1.1F, 1.0F, 20F, 0.75F, 0.45F, 5.0F, 7F, 2,
            new Vec3(0, 0.68, -0.30)),
    BUGGY("buggy", 2.0F, 1.3F, 40F, 0.50F, 0.40F, 4.0F, 8F, 3,
            new Vec3(-0.31, 0.62, 0.02), new Vec3(0.31, 0.62, 0.02),
            new Vec3(-0.31, 0.62, -0.72), new Vec3(0.31, 0.62, -0.72)),
    ORNITHOPTER("ornithopter", 2.2F, 1.4F, 30F, 1.00F, 0.12F, 3.5F, 0F, 0,
            new Vec3(0, 0.68, 0.38), new Vec3(0, 0.68, -0.44));

    public final String id;
    public final float width;
    public final float height;
    public final float maxHealth;
    /** Ground vehicles: top speed on sand. Ornithopter: top speed in the air. */
    public final float speed;
    /** Ground vehicles: top speed off sand. Ornithopter: taxi speed on the ground. */
    public final float slowSpeed;
    public final float turnRate;
    /** Wheel radius in model pixels, used by the renderer. */
    public final float wheelRadius;
    /** Worm sign added per tick while driving on sand in the desert. */
    public final int wormSign;
    public final Vec3[] seats;

    VehicleKind(String id, float width, float height, float maxHealth, float speed, float slowSpeed,
            float turnRate, float wheelRadius, int wormSign, Vec3... seats) {
        this.id = id;
        this.width = width;
        this.height = height;
        this.maxHealth = maxHealth;
        this.speed = speed;
        this.slowSpeed = slowSpeed;
        this.turnRate = turnRate;
        this.wheelRadius = wheelRadius;
        this.wormSign = wormSign;
        this.seats = seats;
    }

    public boolean flies() {
        return this == ORNITHOPTER;
    }
}
