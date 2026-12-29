# AKASH 3D Character — Mobile Cloud Build

This repository builds a first procedural 3D prototype in GitHub Actions. No local computer or Blender installation is required.

## Run
1. Open the Actions tab.
2. Select **Build Akash 3D Character**.
3. Press **Run workflow**.
4. When complete, open the run and download the **Akash-3D-Prototype** artifact.

## What this first prototype contains
- Stylized male 3D blockout with blue shirt, jeans, hair and face details.
- Humanoid armature and basic bone hierarchy.
- Starter animation actions: idle, walk cycle, run, talk gesture, sit pose, nod, head shake.
- Blender project and GLB exports.

## Honest limitations
This is a procedural prototype, not a photorealistic reconstruction of the supplied reference. The first version uses simple segmented geometry and basic bone parenting. It does not yet contain production-quality smooth skin weights, facial blendshapes, tongue/teeth rig, Bangla phoneme lip sync, or complete prop-contact actions such as eating and drinking. Those require a detailed character mesh and dedicated facial rigging. Do not treat a video render as a reusable rigged asset.
