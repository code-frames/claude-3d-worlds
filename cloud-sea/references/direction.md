# Cloud Sea direction

Use [the executable reference](../assets/cloud-sea.html) for exact keys and shader equations. Monitor jumps are in seconds. Some effects begin before their labeled beats.

| Time | Landmark |
|---:|---|
| 0 | Storm Exit |
| 1.4 | Cloud Breach |
| 5 | Cloud Ocean |
| 9.8 | 3D Title |
| 12.2 | Vapor Shear |
| 16.2 | Cloud Canyon |
| 19 | Bridge Tunnel |
| 25.5 | Crimson Sunset |
| 30.8 | Sonic Boom |
| 32.5 | Earth Limb |
| 36.5 | Zenith Lock |
| 38 | Outro Cut |

## Camera and focus

Read `flight` as [seconds, orb xyz, pitch, heading, roll, vertical FOV, chase distance, screen x, screen y]. Angles are degrees and screen offsets use half picture height. Derive the eye by subtracting chase distance times the forward vector plus lens-scaled lateral and vertical offsets from the target. Keep monotone tangents at reversals. Match the incoming 86° vapor view separately from the 84° opening rail. Unbank from 38° to zero at 3.2 s and settle into 46°.

Let the chase distance grow to 43 m at 9.8 s. Cross the lettering near 11.4 s and disperse it into cloud grains. Reverse bank from +22° at 15.4 s to −23° at 16.2 s. Tighten to 14 m in the tunnel at 19 s. Widen to 64° across the peaks. Ease toward center and pull in 14% before ignition.

At 30.80 s pin the pressure sphere to `burstOrigin`. Maintain incoming vertical velocity for the initial rise. In `launchTime`, stretch the first 0.190611137021 s to 0.68 s and recover unit speed by 32.8 s. If moving the camera, recompute the first positive intersection of eye distance from the burst with 58 × elapsed seconds. Retime the entire sample, including vapor and trail. Keep the 40 ms recoil delay, damped 18 rad/s oscillation and 0.28° buffet. Use 54° to 79° for the launch. Close to 48° and 8.0857 m for the black-sky hold. Fade bokeh over 34–35.6 s.

## Effects and construction

### Sculpt an illuminated corridor

Use `volumeTexture` and `ridgeNoise` to shape density and the granite silhouettes. Place tower lobes in world space and keep their bounds large enough for erosion. Continue regional coverage beyond the tile. For an indigo channel, lower the sun and cool the shadow scatter together. Leave a warm rim on the sun side. Apply sunset over 24.5–31.5 s and transition to space by altitude from 450 to 4600 m.

March 64 Preview or 112 Max steps in `cloudPass`. Preview can reuse nearby lighting probes within one ray. Never carry extinction across rays or frames. Retain the separate incoming fog and resolve while the deck is sealed. If the orb shines through a bank check the accumulated transmittance and front depth in `composite`.

### Make a tunnel variant

Move the route and bank clearance together. Sample 16 positions at 0.041 s intervals for `uCarvePath`. Carve within 64 m of the ball before 3.2 s and at 18.05–20.85 s. Shift these gates if moving the tunnel. Keep `tailScale` at 0.75 for the reference. Shorten by path duration when increasing speed. Keep the pressure-shell intersection after lens filtering and before temporal accumulation. Inspect the 1.4 s breach, 12.2 s shear, 19 s tunnel, 25.5 s sunset, 30.8 s launch, 31.48 s contact and 37.95 s lock.

## Motion blur and grade

Use 110° throughout. The dense sampling windows are before 3.2 s, [14.5, 21.5) and [30.70, 35.6) s. Preview takes 6 ordinary or 16 fast samples. Max takes 12 or 24. At 30 fps a 180° shutter spans 16.67 ms and 110° spans 10.19 ms. Sample around frame center with deterministic jitter. Keep endpoint guards. Disabling blur uses one sample.

Recompute the view, object positions, trail history, moving shadows where present and medium for each subframe. Keep bokeh depth-aware and integrate in linear light before bloom and display grading. If fast edges split into copies, increase sample count first. If the subject smears, check relative camera velocity and shutter angle. If a halo crosses an occluder, check depth rejection before reducing bloom. Avoid making any sample depend on the previous seek.

## Editing map

Line numbers refer to the bundled HTML. Search by symbol after editing.

| Line | Symbol |
|---:|---|
| 55 | `rail` |
| 72 | `flight` |
| 112 | `orb` |
| 130 | `launchTime` |
| 144 | `view` |
| 401 | `sky` |
| 639 | `cloudPass` |
| 743 | `composite` |
| 782 | `title` |
| 802 | `sphere` |
| 846 | `ribbon` |
| 881 | `spray` |
| 967 | `fogPass` |
| 1031 | `incomingResolve` |
| 1051 | `resolve` |
| 1099 | `highlights` |
| 1105 | `kawase` |
| 1110 | `grade` |
| 1198 | `sample` |
| 1297 | `render` |
