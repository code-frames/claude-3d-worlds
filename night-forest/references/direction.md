# Night Forest direction

Use [the executable reference](../assets/night-forest.html) for exact keys and shader equations. Monitor jumps are in seconds. Some effects begin before their labeled beats.

| Time | Landmark |
|---:|---|
| 0 | Handoff |
| 2.2 | Water |
| 3.1 | Drop |
| 6.2 | Leaf |
| 10.5 | Root Macro |
| 13.9 | Split |
| 16.4 | Fork |
| 20.6 | Charge |
| 628/30 | Hold |
| 21.1 | Launch |
| 23.5 | Hard Hairpin |
| 24.9 | Arch |
| 26.94 | Log Dive |
| 28.37 | Bough |
| 30.8 | Canyon Turns |
| 34 | 2s Side Angle |
| 35.8 | Bark Wipe |

## Camera and focus

Hold the eye at (0, 2.45, 9) until 1.5 s. Suppress spline overshoot there. Descend toward the pond, bias aim to the water at 1.86–4.56 s, then trail the subject by 0.24 s during the recovery. Keep the fork in view by aiming between the trunk and the helix while the light makes two revolutions. Move the eye closer for the split and tilt up for the crown.

Carry the crane velocity out of 18.5 s through the Hermite arc to 20.93 s. The light holds until 21.10 s, but the camera keeps moving. Open the lens from 50° to 92° over the first 0.16 s of flight. Preserve the spring in `follow`, dive correction, side swing and final 42° lens. Interpolate focus in diopters. The aperture coefficient drops from 37 to 16 over 18–18.5 s to steady the chase.

Keep the space around the subject clear at 5 s and the trunk silhouette clean at 16 s. Leave out the overhanging blade and intersecting support. Keep the reduced post-launch trail length. If the light disappears too early, inspect actual depth and the trail history before adding glow.

## Effects and construction

### Direct a new forest
Preserve a readable cause and effect. Echo a close surface disturbance in a large environmental response. Change the species, understory and landmarks using `forest`, `woodlandLeaf`, `sideShoot` and `sentinel`. Place landmarks from `position(t)` or `chasePosition(t)` after changing the rail. Avoid changing the random sequence that builds unrelated cells. Prefer a separate seeded stream for added vegetation.

For a cedar ravine, move the early path and its world focus anchors together, bring two asymmetric rock shelves toward the edges and turn the downward mist into a channel along the slope. Change the vertical envelope in `fogPass` with the terrain. Keep the orb readable across the gap. For a sunlit treatment, add a directional shadow map and sample it in the fog. The night shaft mask is a procedural approximation.

### Preserve the fixes
- Frame zero is a live mesh at (960,540), visible radius about 74 px on #03060f. Keep the tapered Fresnel response, opening shutter jitter, reciprocal-depth focus racks and foreground rejection. Never restore the painted full-screen liquid override.
- At the pond, match the eight-segment dew support to the actual left trunk centerline. Leave the last 35 cm clear, including during flex. Preserve the fall from 0.76 m above water and the 3.10 s contact. Change ripple height and both derivatives together. Keep the pond and bead visible through the 11 s approach.
- Build close hardwood with the welded SDF, Surface Nets, Taubin smoothing, baked hemisphere AO, crag relief and fractured triplanar plates with parallax self-shadowing. Recheck clearance after changing the field. Keep the two real occlusions and the original 4π arc at 12.5–18.5 s when retaining this choreography.
- Keep `bendPlant` shared between depth and color. Use full 3D speed for the 3.5–13 m/s blend, 0.88–1.85 m reach and 0.17–0.98 radian bend. Retain fast-only recovery, subdued hanging motion, separate charge flutter and the camera-forward 6 m cull bias with 26 m range. Fade sky contribution before the far plane. Keep the crossing trunks exempt.
- Charge in stages from 18.5 s. Hold the periphery at frames 628–632 with live liquid. Clamp shutter samples at frame 633. Use one 13.5 m/s arrival for branches, mist, 108 detached leaves, droplets and the depth-tested shell. Recoil starts 0.05 s later.
- Verify the arch at 24.9, log at 26.94, bough at 28.37 and swing at 33.12–33.60 s. Keep the separate chase sprays. Crossings at 34.10, 34.77 and 35.24 precede full bark from 35.88 through the endpoint. The next shot owns the reveal. At the cut the camera is (15.8,2.15260,−261.94351) m at 42° vertical FOV. The orb is (9,1.98274,−261.99) m traveling at −21 m/s along Z.

The reference starts in Offline Export. At 20.90 s the shutter changes from 180° to 110°. Cubemap faces are 512²/1024² with 12/20 taps. Preview marches fog at half resolution with bilateral reconstruction. Export uses 64 full-resolution steps.

## Motion blur and grade

Use 180° normally and 110° in fast sections. The dense sampling windows are from 20.90 s. Preview takes 6 ordinary or 16 fast samples. Max takes 12 or 24. At 30 fps a 180° shutter spans 16.67 ms and 110° spans 10.19 ms. Sample around frame center with deterministic jitter. Keep endpoint guards. Disabling blur uses one sample.

Recompute the view, object positions, trail history, moving shadows where present and medium for each subframe. Keep bokeh depth-aware and integrate in linear light before bloom and display grading. If fast edges split into copies, increase sample count first. If the subject smears, check relative camera velocity and shutter angle. If a halo crosses an occluder, check depth rejection before reducing bloom. Avoid making any sample depend on the previous seek.

## Editing map

Line numbers refer to the bundled HTML. Search by symbol after editing.

| Line | Symbol |
|---:|---|
| 301 | `spray` |
| 411 | `helix` |
| 469 | `chasePosition` |
| 1157 | `depth` |
| 1178 | `world` |
| 1446 | `wake` |
| 1475 | `sparks` |
| 1545 | `fogPass` |
| 1596 | `resolve` |
| 1659 | `kawase` |
| 1669 | `gather` |
| 1686 | `grade` |
| 1769 | `spline` |
| 1776 | `exploration` |
| 1785 | `position` |
| 1798 | `follow` |
| 1809 | `frameState` |
| 1972 | `render` |
