# Sunlit Ridge direction

Use [the executable reference](../assets/sunlit-ridge.html) for exact keys and shader equations. Monitor jumps are in seconds. Some effects begin before their labeled beats.

| Time | Landmark |
|---:|---|
| 0 | Wipe In |
| 1.1 | Sun Side |
| 3 | Cliff Burst |
| 6 | Pine Peek |
| 9 | 3D Title |
| 11.8 | Title Sweep |
| 15.8 | Meadow |
| 21 | Stream |
| 23.8 | Spring Cascade |
| 29.9 | Leaf Gust |
| 34.8 | Golden Ridge |
| 37.6 | Desert Wipe |

## Camera and focus

Use `rail` rows [seconds, x, y, z]. Start broadside at 21 m/s with the eye 6.8 m out. Ease from side to rear over 2.14–3.03 s. The chase radius settles at 5.1 m and tightens by 0.96 m over water. Reconstruct lag from 20 historical positions spaced 25 ms apart, weighted by age × exp(−11.8 × age). Keep the lateral sway out of the initial wipe. Let the eye fall below the subject on the climb and rise over it on the dive.

Open vertical FOV from 42° to 50°, settle at 44° for the letters, then reach 59° for the meadow and 56° for the stream. The widening through the dive peaks at 83°. Clamp roll to ±0.249 radians. Rack through 5.6 m at 7.2 s. Keep the larger aperture around the lettering and water skim, with a 14 px blur cap.

When shifting the 11.8 s sweep, move the pollen release with the glyph mask. Plant stems just under the terrain, bend them at fixed length in both shadow and color passes, then release leaves just after the 29.8 s canopy crossing. Rebuild the far ridge silhouettes independently of camera distance. Keep the last four frames dust-covered. The opening is a live bark render. For an exact cut to a separate forest take, compare its endpoint and substitute that frame in the edit if required.

## Effects and construction

### Shape the landscape
Use the 38 s Sunlit Ridge reference. The first 2.2 s continue `chasePosition(36+t)`. For a linked take retain the side camera spring, 35.936 trunk key and matching shutter. Let bark clear left as light enters from the right. For an independent opening change the continuation, crossing geometry and first rail keys together.

Change `ground`, `rim`, `sod`, `cliffPoint` and `chuteHeight` before placing foliage. Keep distant ridges separated by depth. Vary crown density and species with `crown` and `plant`. Build a stream bed first, then match surface height, spray and reflection. Redirect the rail near 15.8 s for a lateral meadow reveal or lower the camera near 21 s for brighter water glints. Retain clearance at the 23.8 s cascade.

### Keep light and lens coupled
Use the same sun vector in the sky, `solarUV`, shadow projection and the phase function. Keep the sun depth map and orb cubemap separate. `fogPass` integrates 32/64 samples up to scene depth with the sun visibility at each point. Increase scattering in the shafts before increasing bloom. Check the light against moving branches. `resolve` racks focus to the title then returns to the orb. If removing the card, also remove its focus pull and the associated wipe where appropriate.

The fast shutter applies through 2.5 s, at 29–33.5 s and from 36 s. Review the initial reveal, 3 s cliff burst, 6 s tree occlusion, 9 s title, 15.8 s meadow, 21 s stream, 23.8 s cascade, 29.9 s gust and 37.6 s dust handoff.

## Motion blur and grade

Use 180° normally and 110° in fast sections. The dense sampling windows are through 2.5 s, 29–33.5 s and from 36 s. Preview takes 6 ordinary or 16 fast samples. Max takes 12 or 24. At 30 fps a 180° shutter spans 16.67 ms and 110° spans 10.19 ms. Sample around frame center with deterministic jitter. Keep endpoint guards. Disabling blur uses one sample.

Recompute the view, object positions, trail history, moving shadows where present and medium for each subframe. Keep bokeh depth-aware and integrate in linear light before bloom and display grading. If fast edges split into copies, increase sample count first. If the subject smears, check relative camera velocity and shutter angle. If a halo crosses an occluder, check depth rejection before reducing bloom. Avoid making any sample depend on the previous seek.

## Editing map

Line numbers refer to the bundled HTML. Search by symbol after editing.

| Line | Symbol |
|---:|---|
| 540 | `chasePosition` |
| 948 | `depth` |
| 970 | `world` |
| 1358 | `wake` |
| 1392 | `sparks` |
| 1514 | `typeDust` |
| 1560 | `titleProgram` |
| 1611 | `skyPass` |
| 1622 | `fogPass` |
| 1648 | `resolve` |
| 1707 | `kawase` |
| 1717 | `gather` |
| 1732 | `grade` |
| 1854 | `spline` |
| 1864 | `rail` |
| 1876 | `position` |
| 1885 | `follow` |
| 1896 | `frameState` |
| 1972 | `render` |
