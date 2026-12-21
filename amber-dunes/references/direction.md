# Amber Dunes direction

Use [the executable reference](../assets/amber-dunes.html) for exact keys and shader equations. Monitor jumps are in seconds. Some effects begin before their labeled beats.

| Time | Landmark |
|---:|---|
| 0 | Dust Wipe |
| 1.2 | Cliff Fins |
| 4.8 | Dune Spine |
| 9.2 | 3D Title |
| 12 | Sandblast |
| 16.5 | Fulgurite Macro |
| 22.2 | Sandfall Canyon |
| 25.4 | Dust Vortex |
| 30.2 | Bridge 1 |
| 32.8 | Bridge 2 |
| 36.2 | Haboob Wall |
| 37.9 | Glacier Wipe |

## Camera and focus

Read `rail` as [seconds, x, height control, forward distance]. The final Z is negative distance plus orbital displacement. Swing 90° from side to rear over 2.2–4.3 s. Pull back 3 m for the ridge and let the title occupy the stable part of the glide. Rack through 8 m at 7.5 s, then use the plane at Z = −140. Tighten the chase from 7.7 to 4.1 m and ride the slipface at terrain height + 0.217 m. Ease the camera onto the lateral surf line independently so it can see the wake.

Keep the opening quiet. Ramp surface shear with smoothstep(2.7, 3.9, time) and ejecta with the same ramp at birth time. Preserve the strongest half-second of proximity. Make the 13.8–19.88 s skim continuous. Keep the 2.38 m spiral to one turn at 24.4–26.4 s. Move the vortex camera envelope with it. Open vertical FOV from 36° to 42°, then 56° for the skim and 82° for the bridges. Snap both shadow cascades to texels. If the wall clips through foreground rock, limit its march by terrain depth.

The warm-to-white wipe can still jump at a cut to a snow shot. Compare both sides before relying on the nominal #f0d4a4 target. Keep the final conversion in linear light.

## Effects and construction

### Reshape the route
Use `height(x,d)`, `bend(d)` and `sandWing` together. The distance parameter advances along negative world Z. Keep lee slopes sheltered, ripples oriented to wind and near relief below the orb. Place isolated formations with `scarp` and `mesa`, then shape both sides with `slot`. If moving a crest, update the matching ridge and top expressions in the volumetric plume. Check the camera as well as orb clearance at each bridge.

Use the rail for the 4.8 s dune spine, 9.2 s title, 16.5 s fulgurite, 22.2 s canyon, 25.4 s vortex, and bridges at 30.2 and 32.8 s. Replace the title text and its mask together. Derive uTrailPos and uOrbProx from past flight positions. Make suspended dust linger above the ballistic grains. Only distort heat behind hot surfaces and protect the protagonist at depth edges.

### Preserve optical checks
Preserve the solar map, local shadow window, phase-weighted 32/64 step dust and separate advancing wall march. Keep the fixed subpixel lens taps and the hard repeatability check in `verifyOfflineFrame`. Offline seeks may rerender several times. Report a failed comparison and its time. Do not strip the check to speed up export. Fast shutter applies through 2.4 s and from 28.5 s. Inspect the 36.2 s haboob and 37.9 s snow handoff for holes. Align wind and particle direction with the next scene when joining shots.

## Motion blur and grade

Use 180° normally and 110° in fast sections. The dense sampling windows are through 2.4 s and from 28.5 s. Preview takes 6 ordinary or 16 fast samples. Max takes 12 or 24. At 30 fps a 180° shutter spans 16.67 ms and 110° spans 10.19 ms. Sample around frame center with deterministic jitter. Keep endpoint guards. Disabling blur uses one sample.

Recompute the view, object positions, trail history, moving shadows where present and medium for each subframe. Keep bokeh depth-aware and integrate in linear light before bloom and display grading. If fast edges split into copies, increase sample count first. If the subject smears, check relative camera velocity and shutter angle. If a halo crosses an occluder, check depth rejection before reducing bloom. Avoid making any sample depend on the previous seek.

## Editing map

Line numbers refer to the bundled HTML. Search by symbol after editing.

| Line | Symbol |
|---:|---|
| 812 | `depth` |
| 816 | `world` |
| 1214 | `titleProgram` |
| 1248 | `dust` |
| 1344 | `grains` |
| 1445 | `ribbon` |
| 1502 | `skyPass` |
| 1515 | `fogPass` |
| 1685 | `resolve` |
| 1820 | `kawase` |
| 1830 | `gather` |
| 1845 | `grade` |
| 1944 | `spline` |
| 1968 | `rail` |
| 1976 | `position` |
| 1990 | `frameState` |
| 2099 | `render` |
| 2238 | `verifyOfflineFrame` |
