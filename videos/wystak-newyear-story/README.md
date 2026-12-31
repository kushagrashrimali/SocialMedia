# New Year story: "One customer. One year." (felt stop-motion, 20 s)

- `film.js` builds the felt café in Three.js. Each shot is a function of time (`renderAt(frame)`), stepped at 12 fps for a stop-motion look. Output is 24 fps, 1080x1920.
- Run: `npm install`, then `node run.js 6`, `node run.js 0,1`, `node run.js 5,4`, `node run.js 2,3` (one process each; about 90-150 s in parallel). Frames land in `frames/<shot>_<frame>.jpg`; join them at 12 fps in shot order.
- `sound/mix.py` places natural sounds on the movements (no music). `sound/final.wav` is the finished track.

## Sound sources
- Internet Archive, public domain: fireworks `aporee_32648_37527`, rain on a window `aporee_50854_58015`, cups `aporee_66902_77410`, New Year crowd `aporee_34483_63226`.
- Internet Archive, CC0: shop bell `old-fashioned-door-bell`, cat `meow_20220616`.
- CC0, from the Ubuntu package `minetest-data`: snow footsteps (Ryding), wood chops (Sheyvan). Slowed and softened into felt steps, cloth and knocks.
- Mixkit 2357 (phone alert) and 1461 (soft air), already in `videos/loyalty-evolution-reel/`. The phone buzz is generated in code.
