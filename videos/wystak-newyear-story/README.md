# New Year story: "One customer. One year." (felt stop-motion, 20 s)

- `film.js` builds the felt café in Three.js. Each shot is a function of time (`renderAt(frame)`), stepped at 12 fps for a stop-motion look. Output is 24 fps, 1080x1920.
- Run: `npm install`, then `node run.js 6`, `node run.js 0,1`, `node run.js 5,4`, `node run.js 2,3` (one process each; about 90-150 s in parallel). Frames land in `frames/<shot>_<frame>.jpg`; join them at 12 fps in shot order.
- `sound/mix.py` places only the key sounds, with silence between them (no background beds). Music plays only over the last 5 s: `sound/jingle.py` writes and renders the last line of "Auld Lang Syne" (traditional, public domain) on music box with FluidSynth and the FluidR3 soundfont, and its last note lands with the sign. It reads the recordings below as 48 kHz stereo WAVs from `sound/rec/` (not in git). `sound/final.wav` is the finished track.

## Sound sources
- Internet Archive, public domain: fireworks `aporee_32648_37527`, rain on a window `aporee_50854_58015`, cups `aporee_66902_77410`.
- Internet Archive, CC0: shop bell `old-fashioned-door-bell`.
- CC0, from the Ubuntu package `minetest-data`: wood chops (Sheyvan), softened into the taps and the sign's knock.
- Mixkit 2357 (phone alert, points and sent pops), already in `videos/loyalty-evolution-reel/`.
- Fireworks: real bursts from the recording above, timed to the bursts in the picture, with a generated launch whistle, low thump and crackle.
