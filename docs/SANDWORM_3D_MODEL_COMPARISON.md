# Sandworm 3D Model Comparison & Pipeline

This note records the side-by-side comparison of sandworm 3D models for Arrakis Colonies across `sandworm_mod` 1.2.0, Desert Behemoths, and DuneCraft, and outlines the asset override pipeline.

## Model Evaluation Matrix

| Model Candidate | Framework / Engine | License | Segmentation & Aesthetics | Evaluation Notes |
| --- | --- | --- | --- | --- |
| **`sandworm_mod` 1.2.0** (Current) | GeckoLib 4 | LGPL-3.0-or-later | 10–20 chained octagonal segments, 3-petal jaws | Core model currently shipped in `sandworms-unofficial.pw.toml`. Fully integrated with KubeJS wormsign events. |
| **Desert Behemoths: Sandworms!** | GeckoLib + Lodestone + AAAParticles | LGPL-3.0 | Tapered tail, particles on emergence | Requires additional dependencies (Lodestone & AAAParticles). Higher particle density during burrow/emerge. |
| **DuneCraft Sandworm** | Custom Model | Proprietary / Mod-specific | Blocky voxel teeth, simple segment chain | Less fluid animations than GeckoLib 4 bone hierarchies. |

## Asset Override Strategy (`docs/3d-mobs-pipeline.md`)

1. **Selected Model**: `sandworm_mod` 1.2.0 (GeckoLib) remains the primary model due to its clean GeckoLib 4 bone controller compatibility and zero extra runtime dependency overhead.
2. **Resource Pack Override**: To customize the 3D visual appearance without replacing mod jars or breaking LGPL-3.0 compliance, custom geometry (`geo.json`), animations, and textures (`256x256` skin, `_glowmask.png`) are overridden via the resource pack in `pack/kubejs/assets/sandworm_mod/` while retaining standard bone names.
