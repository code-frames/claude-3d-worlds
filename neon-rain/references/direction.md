# Neon Rain direction

Use [the executable reference](../assets/neon-rain.html) for exact keys and shader equations. Monitor jumps are in seconds. Some effects begin before their labeled beats.

| Time | Landmark |
|---:|---|
| 0 | Rain Entry |
| 1.4 | Macro Asphalt |
| 5 | Empty Shibuya |
| 9 | 3D Title |
| 11.8 | Rain Wash |
| 15 | Neon Alley |
| 17.2 | Can Roll |
| 24.5 | Open Taxi |
| 27.2 | JR Overpass |
| 32.5 | Vertical Climb |
| 37.8 | Cloud Plunge |

## Camera and focus

Separate `flight` [seconds, xyz] from `camera` [seconds, eye xyz, vertical FOV, bank]. Use the low asphalt sightline before easing into the panorama at 2.1–3.75 s. Pull focus from 1 m to the subject at 1.4–2.3 s. Rack through 4.7 m toward the title at Z = −108. The light passes through near 10.9 s. Hand aim back at 11.85–13.33 s. Avoid an immediate lock to the ball.

Bias right by 0.46 m in the gutter and 0.95 m at the taxi. Raise aim by 1.84 m at the bridge and 1.45 m as the camera pitches up. Add 38° bank over 30.5–37.5 s. Finish at 86° vertical FOV. Let vapor occlude the light before the cut. Apply end-on trail compensation only in the climb, weighted by alignment with the view axis. Leave the street wake alone.

Keep the slanted opening streaks distinct from world rain and splash particles. Preserve the 28,000-drop pass and the smaller contact bursts. Sort translucent glass back to front. Composite the foreground into a color-only target when sampling opaque depth. If lamps pop, check the fade against light 25. If signs show squares, provide a local Japanese font before regenerating the atlas.

## Effects and construction

### Rebuild the street from its surfaces
Use the locally generated sign, road and facade atlases. Change shop lettering and matching sign dimensions together. Place blocks, stairs, cables and props with `group`, `shop`, `block`, `landmark` and `wire`. Move paths and event contacts together for the can at 17.2 s and taxi at 24.5 s. Keep wheel and prop ground contact, swept clearance below the overpass at 27.2 s and a clear vertical corridor for the climb.

### Preserve wet optics
Tie sign emission to actual lamps. Preserve the ranked set of 24 lights and smooth cutoff at the next rank. The fog pass integrates cones, steam, wake and lightning. Do not use full-frame additive tint for the pavement. Retain the reflected camera and the wet pass until 30.5 s. The street-shadow switch drives the local cube at 12.5–30.5 s. The sunrise probes apply only during the ascent, leaving the street in night light.

Keep the 110° shutter and increase counts before 0.8 s and from 29.5 s. Rain streak coverage also integrates shutter samples inside the lens shader. When overriding the camera shutter, inspect streak length separately. Retain the 38 s prior-scene time offset if linking the glacier. Inspect the 1.4 s macro, 5 s crossing, 9 s title, 15 s alley, moving props, 32.5 s climb and 37.8 s deck closure. Preserve the plasma silhouette through the terminal cloud march.

## Motion blur and grade

Use 110° throughout. The dense sampling windows are before 0.8 s and from 29.5 s. Preview takes 6 ordinary or 16 fast samples. Max takes 12 or 24. At 30 fps a 180° shutter spans 16.67 ms and 110° spans 10.19 ms. Sample around frame center with deterministic jitter. Keep endpoint guards. Disabling blur uses one sample.

Recompute the view, object positions, trail history, moving shadows where present and medium for each subframe. Keep bokeh depth-aware and integrate in linear light before bloom and display grading. If fast edges split into copies, increase sample count first. If the subject smears, check relative camera velocity and shutter angle. If a halo crosses an occluder, check depth rejection before reducing bloom. Avoid making any sample depend on the previous seek.

## Editing map

Line numbers refer to the bundled HTML. Search by symbol after editing.

| Line | Symbol |
|---:|---|
| 55 | `rail` |
| 69 | `flight` |
| 79 | `camera` |
| 115 | `view` |
| 1269 | `shadow` |
| 1274 | `skyPass` |
| 1283 | `world` |
| 1568 | `title` |
| 1584 | `sphere` |
| 1611 | `ribbon` |
| 1641 | `rainPass` |
| 1717 | `wash` |
| 1738 | `fogPass` |
| 1866 | `applyFog` |
| 1890 | `resolve` |
| 1946 | `highlights` |
| 1952 | `kawase` |
| 1957 | `grade` |
| 2031 | `renderShadows` |
| 2051 | `drawView` |
| 2087 | `drawForeground` |
| 2105 | `sample` |
| 2153 | `render` |
