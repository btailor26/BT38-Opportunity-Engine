# Physical hand-to-object insert

**Status: EXPERIMENTAL · FAILED VISUAL APPROVAL · UNAVAILABLE FOR PRODUCTION.**

Rejected on 14 December 2026. Preserve the source and commands below for historical research only. Do not select or use this prototype for production, client deliverables or as a fallback. The joint-driven Blender method, including the later high-detail revision, did not match the approved *The Last Star* photographic artwork in anatomy, materials, lighting or scene detail. An upscaled 1080 × 1920 export did not meet the native detail benchmark. This rejection does not change the permanent BT38 formula or production architecture. Only a separately tested and approved method may enter production.

Historical prototype for developing tabletop hand/prop contact in the existing BT38 production engine. Optional Blender geometry renderer; reuses the engine's existing video encoder and QA. No Internet, paid tool, live customer data, imagery, cutout or automated publication.

## Rig and scene contract
- Build the tabletop, folded paper, wrapping, ribbon, inner cardboard wall, brass ornament, forearm and individual finger chains as 3D objects.
- The mouth is a hollow ring mesh, not a flat image or a disappearance mask. The fixed orthographic lens, lights, coloured meshes and camera depth govern physically consistent occlusion and changing light/shadows. No Ken Burns move.
- At the start, grip target and star use the same coordinate throughout the carry. The thumb and index have independent joint data. Approach the mouth along its axis, cross the rim, open the grip, let the star settle inside and withdraw empty.
- For another story: preserve the rig, model the target opening/prop, adjust the approach keys in mouth coordinates and the object clearance before starting. Changing the model geometry requires repeating the contact audit. This pilot uses procedural hand geometry, not a photoreal digital double.
- Keep this close-up as an insert. Do not infer facial or full-body character quality from it, or represent the motion proof as an approved release master.

## Historical reproduction commands (not for production)
From the production-engine root:
```sh
mkdir -p /tmp/hand-placement/frames
blender -b -t 7 --python capabilities/hand_placement/build.py -- /tmp/hand-placement/frames render
python capabilities/hand_placement/export.py /tmp/hand-placement/frames /tmp/hand-placement/placement.mp4
```
The renderer outputs 150 distinct 432 × 768 poses at 30 fps and the existing export step scales the insert to 1080 × 1920, 30 fps progressive H.264 / AAC. The cue mix is not the full story narration. Run `proof` in place of `render` to inspect sampled poses without encoding a clip. Use the export QC JSON and inspect the decoded movie at the approach, rim, release and exit before reuse.
