# rotere - portfolio image pack

Images for the rotere article. Every file is a PNG exported at 2x (the 1x size is half
the pixel size listed). No added text: the only words are rotere's own screen text.

## How this maps to a norns script

- **The screen is the product's UI.** rotere draws on norns' 128 x 64 OLED, so every
  screen image is the real `redraw()` output, replayed through Weft's Cairo renderer with
  the norns font (pixel-exact, same as the device). The pixels are then scaled up whole
  (nearest neighbour), so each screen pixel is a sharp square.
- **Screen levels to light** use Grey Area's light model (its face page's screen canvas),
  so the greys match Grey Area's own screenshots.
- **Light and dark.** The OLED has no light mode: it is always lit pixels on black, so the
  screen images have one version only, and the black round them is the screen's own glass.
  The whole-norns views come from Grey Area's face page, which does have themes: the light
  one (Paper) is the default file and the dark one (Black) has the `-dark` suffix.
- **The norns** in the device views is Grey Area's drawn norns, not a photo.
- **No mobile layout**: a norns script has one fixed screen.
- **Simple UI pieces**: the transparent PNGs are the whole-norns device views. The screen
  element crops keep the screen's black, because the lit pixels are white and grey and
  would vanish on a light page without it.
- **Real data**: every state was reached with the keys and encoders a player uses (K2 drops
  a ball at a random note from the scale, from a fixed seed). No cpu readout or other dev
  overlay.

## Files

### Full views (1440 x 900 at 2x) - also suit the Full slot

| File | Pixels | Light/dark | What it shows | Slot |
| --- | --- | --- | --- | --- |
| `rotere-full-main.png` | 2880 x 1800 | dark only (OLED) | the main view: six balls tumbling in the hexagon, spin top left, gravity (G) and mass (M) meters right | Full |
| `rotere-full-k1-held.png` | 2880 x 1800 | dark only (OLED) | K1 held: the readouts dim and sides + open show bottom left | Full |
| `rotere-full-octagon.png` | 2880 x 1800 | dark only (OLED) | an octagon full of 24 balls spinning backwards, several flashing on a hit | Full |
| `rotere-full-triangle.png` | 2880 x 1800 | dark only (OLED) | a triangle at low gravity, balls riding into its corners | Full |

### Screen states, tight (the whole screen at 10x, nothing round it)

| File | Pixels | Light/dark | What it shows | Slot |
| --- | --- | --- | --- | --- |
| `rotere-screen-main.png` | 1280 x 640 | dark only (OLED) | the main view, as in `full-main` | Figure (letterboxed) |
| `rotere-screen-empty.png` | 1280 x 640 | dark only (OLED) | empty state: the hexagon turning with nothing in it | Figure |
| `rotere-screen-k1-held.png` | 1280 x 640 | dark only (OLED) | K1 held | Figure |
| `rotere-screen-square.png` | 1280 x 640 | dark only (OLED) | a square with ten balls | Figure |
| `rotere-screen-square-closed.png` | 1280 x 640 | dark only (OLED) | the square with K1 held, open 0% | Figure |
| `rotere-screen-square-open.png` | 1280 x 640 | dark only (OLED) | the square twisted open 45%, balls falling out | Figure |
| `rotere-screen-octagon.png` | 1280 x 640 | dark only (OLED) | the full octagon spinning backwards | Figure |
| `rotere-screen-triangle.png` | 1280 x 640 | dark only (OLED) | the triangle at low gravity | Figure |

### Whole norns (transparent round it)

| File | Pixels | Light/dark | What it shows | Slot |
| --- | --- | --- | --- | --- |
| `rotere-device-main.png` | 2280 x 1494 | light (Grey Area Paper) | the whole norns running rotere's main view | Wide, Full (site frames it) |
| `rotere-device-main-dark.png` | 2280 x 1494 | dark (Grey Area Black) | the same in the black theme | Wide, Full |

### Elements (16x, 2 screen pixels of black round each)

| File | Pixels | Light/dark | What it shows | Slot |
| --- | --- | --- | --- | --- |
| `rotere-element-spin.png` | 496 x 176 | dark only (OLED) | the spin readout: clockwise arrow and 3.0 | Figure (inline detail) |
| `rotere-element-spin-reverse.png` | 496 x 176 | dark only (OLED) | the spin readout turned counter-clockwise | Figure (inline detail) |
| `rotere-element-gravity.png` | 560 x 176 | dark only (OLED) | the gravity meter (G), 12 segments | Figure (inline detail) |
| `rotere-element-mass.png` | 560 x 176 | dark only (OLED) | the mass meter (M) | Figure (inline detail) |
| `rotere-element-k1-layer.png` | 656 x 304 | dark only (OLED) | the K1 layer text: 4 side, open 0% | Figure (inline detail) |
| `rotere-element-tombola.png` | 992 x 896 | dark only (OLED) | the spinning hexagon with its balls, no readouts | Figure |
| `rotere-element-hits.png` | 992 x 496 | dark only (OLED) | balls flashing bigger and brighter as they hit the octagon's floor | Figure |
| `rotere-element-empty.png` | 960 x 992 | dark only (OLED) | the empty hexagon (empty state) | Figure |

### State: twisting the walls open (K1 + E3)

| File | Pixels | Light/dark | What it shows | Slot |
| --- | --- | --- | --- | --- |
| `rotere-state-open-before.png` | 1280 x 800 | dark only (OLED) | before: the square closed, open 0% | Figure |
| `rotere-state-open-after.png` | 1280 x 800 | dark only (OLED) | after: each wall twisted on its centre, open 45%, balls falling out | Figure |

### Slot sizes

| File | Pixels | Light/dark | What it shows | Slot |
| --- | --- | --- | --- | --- |
| `rotere-cover-main.png` | 1280 x 854 | dark only (OLED) | the main view; the hexagon is centred, so a centred square crop keeps it | Cover |
| `rotere-figure-k1-held.png` | 1280 x 800 | dark only (OLED) | K1 held, on the screen's black | Figure |
| `rotere-wide-device.png` | 1920 x 1200 | light (Grey Area Paper) | the whole norns on Grey Area's page colour | Wide |
| `rotere-wide-device-dark.png` | 1920 x 1200 | dark (Grey Area Black) | the same in the black theme (a black norns on a near-black page, low contrast by nature) | Wide |
| `rotere-full-*.png` | 2880 x 1800 | dark only (OLED) | see Full views above | Full |

### Promo images (one flat warm grey background, soft shadows, no text)

| File | Pixels | Light/dark | What it shows | Slot |
| --- | --- | --- | --- | --- |
| `rotere-promo-hero.png` | 2880 x 1800 | light background, black norns | hero: the whole norns, centred, running the full octagon | Full |
| `rotere-promo-cover.png` | 1280 x 854 | light background, black norns | the hero, smaller, so it stays whole in a centred square crop | Cover |
| `rotere-promo-detail.png` | 1920 x 1200 | light background, black norns | close-up: the norns' screen end, the octagon's pixels big, the body running off the frame | Wide |
| `rotere-promo-shapes.png` | 1920 x 1200 | light background | four screens as tiles: triangle, square, hexagon, octagon | Wide |

### Video (`video/`, silent, 30 fps, H.264)

| File | Size | Length | What happens | Slot |
| --- | --- | --- | --- | --- |
| `video/rotere-video-main.mp4` | 1280 x 854 | 20 s | the light (Grey Area Paper) norns, framed exactly as `rotere-promo-cover.png`, no camera move. On screen: an empty hexagon spins, K2 drops eight balls one by one, they tumble, E1 turns the spin down through zero to reverse, K1 + E2 takes it to a square, K1 + E3 twists the walls open and the balls fall out, then it closes empty | Cover |
| `video/rotere-video-square.mp4` | 1080 x 1080 | 20 s | the same play-through, framed on the screen throughout | Cover (square crop) |
| `video/rotere-video-loop.mp4` | 1920 x 1080 | 5 s | close on the screen, eight balls tumbling in the hexagon; the last 10 frames fade under the first, so it loops | Cover, Wide |

No added text. The screen is the recording approach, not a screen capture: rotere runs in
the offline harness, every 1/30 s of its own `redraw()` is rendered exactly as the stills are,
then Remotion frames it in Grey Area's drawn norns (the main video in the light norns, the square and the loop in the black one). Compositions `rotere`, `rotere-square`
and `rotere-loop` in `video/build/remotion/`. The shared `~/Github/demo-videos` setup lives
on the Mac and is built round browser frames, so this has its own small Remotion project.

## How they were made

The scripts are in `build/`:

1. `build/scenes.lua` drives rotere with keys and encoders to each state. Weft's preview tool
   renders it, from a Weft checkout (the device's Cairo 1.16, so in Weft's bullseye image or
   an equivalent; these were made in an Ubuntu focal container, Cairo 1.16.0):
   `python3 tools/norns-harness/screens.py <rotere> --scenes <rotere>/docs/portfolio-media/build/scenes.lua --out <shots>`,
   then write each PNG's bytes to `<name>.png.raw` (8192 bytes, one level per pixel).
2. `build/shoot.mjs` opens Grey Area's built face page (`grey-area/face/dist`, served on
   127.0.0.1:5557) with Playwright, stands in for matron with one frame per state, hides the
   page's own UI and saves the device and the screen canvas:
   `node shoot.mjs <captures> <shots>/0*.png`, and again with `DSF=6 THEMES=black` for the
   octagon into a hi-res folder.
3. `python3 build/make.py <captures> <hi-res> <out>` lays out every file above.

Video:

1. `video/build/frames.lua` is the play-through, recorded with Weft's `screens.lua` (one
   call log per frame, 600 of them), then `python3 video/build/render_frames.py <logs> <weft>/tools/norns-harness`
   in the same Cairo 1.16 container.
2. A blank-screen device: `shoot.mjs` with an all-zero frame (`DSF=6 THEMES=black`).
3. `python3 video/build/prepare.py <logs> <blank device png> video/build/remotion` fills its `public/`,
   and `python3 video/build/cover_bg.py <blank paper device png> video/build/remotion/public/cover-light.png`
   adds the main video's still part (the blank Paper device: `THEMES=paper` in step 2).
4. In `video/build/remotion`: `npm install`, `npx remotion browser ensure`, then
   `npx remotion render src/index.ts rotere main-2x.mp4 --codec=h264 --scale=2 --crf=12`, then
   `ffmpeg -i main-2x.mp4 -vf scale=1280:854:flags=lanczos -c:v libx264 -crf 18 -pix_fmt yuv420p -movflags +faststart -an ../rotere-video-main.mp4`
   (rendered at 2x and scaled down, so the screen matches the cover's).
   `rotere-square` and `rotere-loop` render straight: `npx remotion render src/index.ts rotere-square ../rotere-video-square.mp4 --codec=h264`. `npm run studio` previews them.

The balls' positions come from Lua's `math.random`, which differs between Linux and macOS,
so a Mac run gives the same states with the balls elsewhere.

## Not captured, and why

- **A photo of rotere on a real norns.** Can't be taken in the cloud; the device views are
  Grey Area's drawn norns. The maintainer is shooting some.
- **A light theme for the screen.** norns' OLED has none (see above).
- **Mobile views.** No mobile layout.
- **Sound.** The videos are silent, as asked; rotere is a sequencer, so with sound they
  would say more. That needs a recording from a real norns.
