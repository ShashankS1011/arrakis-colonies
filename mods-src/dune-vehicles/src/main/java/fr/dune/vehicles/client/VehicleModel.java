package fr.dune.vehicles.client;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import java.io.IOException;
import java.io.Reader;
import java.util.HashMap;
import java.util.Map;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.CubeListBuilder;
import net.minecraft.client.model.geom.builders.LayerDefinition;
import net.minecraft.client.model.geom.builders.MeshDefinition;
import net.minecraft.client.model.geom.builders.PartDefinition;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.packs.resources.ResourceManager;

/**
 * Builds a ModelPart tree from vehicle_models/&lt;name&gt;.json. The file uses (right, up, forward) pixels
 * with the origin on the ground; model space is mirrored on all three axes.
 */
final class VehicleModel {
    final ModelPart root;
    final Map<String, ModelPart> bones = new HashMap<>();

    private VehicleModel(ModelPart root) {
        this.root = root;
    }

    static VehicleModel load(ResourceManager resources, ResourceLocation location) {
        try (Reader reader = resources.openAsReader(location)) {
            return build(JsonParser.parseReader(reader).getAsJsonObject());
        } catch (IOException e) {
            throw new IllegalStateException("Cannot load vehicle model " + location, e);
        }
    }

    private static VehicleModel build(JsonObject json) {
        MeshDefinition mesh = new MeshDefinition();
        Map<String, PartDefinition> parts = new HashMap<>();
        Map<String, float[]> pivots = new HashMap<>();
        Map<String, String> parents = new HashMap<>();
        for (JsonElement element : json.getAsJsonArray("bones")) {
            JsonObject bone = element.getAsJsonObject();
            String name = bone.get("name").getAsString();
            String parent = bone.has("parent") && !bone.get("parent").isJsonNull()
                    ? bone.get("parent").getAsString() : null;
            float[] pivot = floats(bone.getAsJsonArray("pivot"));
            float[] rot = bone.has("rot") ? floats(bone.getAsJsonArray("rot")) : new float[3];
            CubeListBuilder cubes = CubeListBuilder.create();
            for (JsonElement cubeElement : bone.getAsJsonArray("cubes")) {
                JsonObject cube = cubeElement.getAsJsonObject();
                float[] min = floats(cube.getAsJsonArray("min"));
                float[] size = floats(cube.getAsJsonArray("size"));
                float[] uv = floats(cube.getAsJsonArray("uv"));
                cubes.texOffs((int) uv[0], (int) uv[1]).addBox(
                        -(min[0] + size[0] - pivot[0]),
                        -(min[1] + size[1] - pivot[1]),
                        -(min[2] + size[2] - pivot[2]),
                        size[0], size[1], size[2]);
            }
            float[] base = parent == null ? new float[3] : pivots.get(parent);
            PartPose pose = PartPose.offsetAndRotation(
                    -(pivot[0] - base[0]), -(pivot[1] - base[1]), -(pivot[2] - base[2]), rot[0], rot[1], rot[2]);
            PartDefinition owner = parent == null ? mesh.getRoot() : parts.get(parent);
            parts.put(name, owner.addOrReplaceChild(name, cubes, pose));
            pivots.put(name, pivot);
            parents.put(name, parent);
        }
        JsonArray texture = json.getAsJsonArray("texture");
        VehicleModel model = new VehicleModel(
                LayerDefinition.create(mesh, texture.get(0).getAsInt(), texture.get(1).getAsInt()).bakeRoot());
        for (String name : parts.keySet()) {
            model.bones.put(name, model.find(name, parents));
        }
        return model;
    }

    private ModelPart find(String name, Map<String, String> parents) {
        String parent = parents.get(name);
        return (parent == null ? root : find(parent, parents)).getChild(name);
    }

    private static float[] floats(JsonArray array) {
        float[] values = new float[array.size()];
        for (int i = 0; i < values.length; i++) {
            values[i] = array.get(i).getAsFloat();
        }
        return values;
    }
}
