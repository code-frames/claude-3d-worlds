# Glass Glacier direction

Use [the executable reference](../assets/glass-glacier.html) for exact keys and shader equations. Monitor jumps are in seconds. Some effects begin before their labeled beats.

| Time | Landmark |
|---:|---|
| 0 | Snow Clear |
| 3.5 | Basalt Fjord |
| 9 | Mirror Title |
| 11.8 | Mist Sweep |
| 14 | Plunge |
| 17.5 | Sub-Ice Keels |
| 22.3 | Water Breach |
| 26.5 | Aurora Climb |
| 29.5 | Summit Awe |
| 33.5 | Ridge Dive |
| 37.8 | Storm Rain |

## Camera and focus

Use distinct monotone rails for the ball and eye. The last two eye values are vertical FOV and bank in degrees. Ease aim onto (0, 1.6, −150) over 5.8–8.8 s and hand back to the ball over 12–13.5 s. The focus uniform follows eye-to-ball distance even during the aim change. Move the title and both rails together if its reflection slips. Keep the reflection window through the plunge near 14.3 s.

At entry, drive immersion by eye height from −0.12 to 0.08 m. On exit at 21.9–23.2 s broaden this to −1.85 through 0.6 m. Lift the aim by up to 5 m after the breach and release it over 26–29 s. Blend into night over 21.5–22.48 s. Keep the summit pause before the ridge dive.

Increase orb intensity from 5 to 13.5 underwater. The sphere is transparent to the depth buffer, so use the separate footprint for path absorption. If it flares underwater, check that mask and the medium transition first. Keep the normalized circle of confusion capped at 0.012. Preserve the opening snow and closing rain phase when extending the storm.

## Effects and construction

### Sculpt the ice
Edit `crags`, `peak` and `bergs` before the flight. Match above-water mass to submerged keels and retain closed indexed seams. `flight` carries time and xyz. `camera` adds vertical field of view and bank in degrees. Use the same surface plane for reflected eye, orientation, clipping and refraction. For a deeper dive lower the submerged rail keys and camera together. Retain the two smooth surface crossings. Check occlusion at 14, 17.5 and 22.3 s.

### Light both media
Use the shared sun and `sunlightSpace` for the direct highlight, ice shadow and shaft visibility. The local cubemap is active at 13.5–26.5 s. Solar shadows are gated before 22.5 s. If shifting the dive, move those windows and the transition to night with it. Keep reflection rendering above the lagoon, Snell refraction below it, and the different submerged attenuation. Control the aurora with the sky march rather than emissive ice.

The shutter remains 110° with higher sample counts before 1.8 s, from 22–23.2 s and from 30.8 s. The 12-tap lens uses normalized radii. Preserve the sRGB8 fallback and the exposure pyramid. Inspect the 3.5 s fjord, 9 s mirror title, 11.8 s mist, breach, 26.5 s aurora, 29.5 s summit and storm by 37.8 s. Retiming also requires changing embedded 38 s clamps and rain phase on the next cut.

## Motion blur and grade

Use 110° throughout. The dense sampling windows are before 1.8 s, 22–23.2 s and from 30.8 s. Preview takes 6 ordinary or 16 fast samples. Max takes 12 or 24. At 30 fps a 180° shutter spans 16.67 ms and 110° spans 10.19 ms. Sample around frame center with deterministic jitter. Keep endpoint guards. Disabling blur uses one sample.

Recompute the view, object positions, trail history, moving shadows where present and medium for each subframe. Keep bokeh depth-aware and integrate in linear light before bloom and display grading. If fast edges split into copies, increase sample count first. If the subject smears, check relative camera velocity and shutter angle. If a halo crosses an occluder, check depth rejection before reducing bloom. Avoid making any sample depend on the previous seek.

## Editing map

Line numbers refer to the bundled HTML. Search by symbol after editing.

| Line | Symbol |
|---:|---|
| 60 | `rail` |
| 74 | `flight` |
| 85 | `camera` |
| 98 | `view` |
| 398 | `shadow` |
| 430 | `skyPass` |
| 477 | `world` |
| 547 | `water` |
| 593 | `title` |
| 609 | `sphere` |
| 642 | `ribbon` |
| 664 | `particles` |
| 746 | `fogPass` |
| 791 | `resolve` |
| 855 | `kawase` |
| 860 | `grade` |
| 952 | `renderShadows` |
| 975 | `drawView` |
| 1021 | `sample` |
| 1048 | `render` |
