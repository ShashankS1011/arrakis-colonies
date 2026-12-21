package fr.dune.vehicles.client;

import fr.dune.vehicles.DuneVehicles;
import fr.dune.vehicles.VehicleKind;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.EventBusSubscriber;
import net.neoforged.neoforge.client.event.EntityRenderersEvent;
import net.neoforged.neoforge.client.event.RegisterGuiLayersEvent;

@EventBusSubscriber(modid = DuneVehicles.MODID, bus = EventBusSubscriber.Bus.MOD, value = Dist.CLIENT)
final class ClientSetup {
    private ClientSetup() {
    }

    @SubscribeEvent
    static void renderers(EntityRenderersEvent.RegisterRenderers event) {
        for (VehicleKind kind : VehicleKind.values()) {
            event.registerEntityRenderer(DuneVehicles.type(kind), context -> new VehicleRenderer(context, kind));
        }
    }

    @SubscribeEvent
    static void layers(RegisterGuiLayersEvent event) {
        event.registerAboveAll(DuneVehicles.id("hud"), VehicleHud::render);
    }
}
