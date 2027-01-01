# Wystak social media: content guidelines

The master rules for every new Wystak post on Instagram, LinkedIn and X. They sit on top of the brand, process and design lessons in the root `CLAUDE.md`; where the two meet, the stricter rule wins.

## 1. Folder system

```
wystak/WYSTAK-SOCIAL-MEDIA/
  01-Educate-and-Inform/                README.md, Posts/
  02-Product-and-Features/              README.md, Posts/
  03-Case-Studies-and-Success-Stories/  README.md, Posts/
  04-Promotional-and-Campaigns/         README.md, Posts/
  05-Festival-Greetings/                README.md, Posts/
  00-Old-Posts/                         posts made before this system (reference only)
  _common/                              shared slide renderer (common.py)
  CONTENT-GUIDELINES.md                 this file
  MARKETING-PLAYBOOK.md                 researched loyalty case studies, psychology and platform notes
```

- Every new post gets its own folder: `<category>/Posts/<YYYY-MM>-<format>-<topic>/`, for example `01-Educate-and-Inform/Posts/2027-01-carousel-why-regulars-stop/`. Format is one of `reel`, `carousel`, `story`, `single`.
- The folder holds everything for that post: `build.py` (or the HyperFrames project link for a reel), `assets/`, the finals (`slides/`, `frames/` or the MP4), and `copy.md` with the copy, caption, alt text, LinkedIn text if any, and the truth check.
- Never overwrite a post. If a folder name exists, add `-v2`, `-v3`.
- A reel's HyperFrames project still lives in `videos/<name>/` (it needs its own package setup). The post folder holds the script, `copy.md`, the final MP4 or a note pointing to `wystak/WYSTAK-SOCIAL-MEDIA/00-Old-Posts/instagram/reels/finals/`.
- A post built from the shared renderer points its `build.py` at `_common/`: from `<category>/Posts/<post>/build.py` that is `sys.path.insert(0, str(HERE.parents[2] / "_common"))`.
- Posts made before this system are in `00-Old-Posts/` (section 7). They are reference only; new posts never go there.

## 2. The five categories

| # | Category | Job | Sales level |
|---|---|---|---|
| 01 | Educate & Inform | Useful to a merchant who has never heard of Wystak | Low: Wystak only when it fits naturally |
| 02 | Product & Features | Show what Wystak does and how | Medium: real capabilities only |
| 03 | Case Studies & Success Stories | Show loyalty working for real businesses | Low to medium: facts must be sourced or real |
| 04 | Promotional & Campaigns | Awareness, enquiries, merchant sign-ups | High, but creative, never a plain ad |
| 05 | Festival Greetings | Warmth and brand familiarity | None: a greeting, not an ad |

Each category's `README.md` has its purpose, boundaries, examples and rules.

## 3. Formats (every category supports all four)

| Format | Size | Must define |
|---|---|---|
| Reel | 1080×1920 (9:16) | Hook in the first 1-3 s, scene-by-scene sequence, on-screen text, visual direction and footage, transitions and pacing, voiceover if any, ending and CTA, duration, caption. Follow the root `CLAUDE.md` reel process (reference, script, audio, storyboard, "go"). |
| Carousel | 1080×1350 | Copy and design for every slide; slide 1 is the hook; each slide adds value or tension; short copy; a rewarding last slide. Keep to 4-5 slides unless the idea needs more. |
| Story | 1080×1920 (9:16) | Each frame's content and design; frame 1 is interesting on its own; curiosity between frames; polls, quizzes or question stickers where they help; keep text inside the safe area (about 250 px clear top and bottom). |
| Single image | 1080×1350 (1080×1080 if asked) | One strong headline, short supporting line, clear hierarchy, a CTA only if needed, a visual idea over text. |

LinkedIn versions follow the LinkedIn process in `CLAUDE.md` (hook in the first two lines, 3-5 hashtags, links in the first comment).

## 4. Mandatory workflow for every new post

1. **Ask category and format, every time**, in one short question, even if the last post was the same:
   - Category: 1 Educate & Inform, 2 Product & Features, 3 Case Studies & Success Stories, 4 Promotional & Campaigns, 5 Festival Greetings.
   - Format: Reel, Carousel, Story, Single image.
2. **Gather only what is missing**: topic, objective, message or offer, audience, assets, references, real facts. Don't ask what the project or the conversation already answers.
3. **At least three creative directions.** Genuinely different approaches (for example curiosity, contrarian, storytelling, a visual metaphor, humour), each with its hook and a one-line visual idea. Score the hooks with `ig-reel/hookscore.py`. Don't default to the safest one. Wait for the user's pick.
4. **Copy, then stop.** Slide or frame copy, caption, alt text. The user edits or approves.
5. **Draft sheet, then stop.** Render every slide or frame on one contact sheet (a storyboard for reels). Revise until the user is happy.
6. **Final after "go".** Review spelling, message, alignment and consistency; run the retention test (section 6); export finals into the post's folder; commit and push; send the files.

## 5. Brand rules (summary; the full list is in `CLAUDE.md`)

- Keep the existing identity: the supplied three-card logo (never redrawn), violet #6b2ba6, navy, teal, paper; Poppins for body type. Each post still picks its own objects, layouts, grounds and display-type pairing (never reuse a post's design).
- Tagline: **ALL YOUR PASSES. ONE STACK.** Use it only where it fits; don't force the logo, tagline or a CTA into every creative.
- Audience: merchants (cafés, restaurants, salons, grocery and retail) in India; LinkedIn adds investors, partners, hires and founders.
- Product claims allowed: no app; tap (NFC) or scan the QR at the counter to join; the pass sits in Apple Wallet or Google Wallet (equal weight); points on the lock screen within seconds; the owner sees who comes back and who stopped. Anything else is checked in `wystak/WYSTAK_Project_Context.md` and the pitch deck, or asked about first.
- No invented statistics, prices, customers, testimonials or results. Fictional examples are labelled as such (sample café: Bean Theory). External facts need a reliable source, recorded in the post's truth check.
- Never: lost loyalty-card stories, phone-number collection, "Apple Pay is not in India", gendered pronouns, Paper Crane Coffee, real company logos.
- English only, plain sentences, Indian context (UPI, WhatsApp, kirana).

## 6. Hooks, attention and retention

The aim is to make people stop scrolling, stay, and remember Wystak.

**Hook techniques:** curiosity gap, unexpected statement, relatable problem, bold question, contrarian take, surprising (verifiable) fact, a story that opens on a conflict, a specific promise.

**Avoid as openers** unless the execution makes them fresh: "Did you know?", "In today's competitive world", "We are excited to announce", "Here are 5 tips". No clickbait the post cannot pay off. Don't open two posts with the same idea, and don't repeat a hook formula in consecutive posts.

**Per format:**
- Reels: grab in 1-3 s; no slow intro or logo opener; every scene earns its place; readable with the sound off; a real payoff.
- Carousels: slide 1 makes people swipe; progressive information; no paragraphs; no filler slides; a rewarding last slide.
- Stories: frame 1 says something interesting; each frame has one job; curiosity between frames; interactive stickers when they help; no run of promo frames.
- Single images: understood in a few seconds; one idea; a visual that makes someone pause.

**Copy:** write like a creative agency, not a brochure; simple, conversational, specific; wit and wordplay where they fit; relatable to Indian owners; no AI-sounding filler (run `ig-human` on captions).

**The retention test** (every "no" means rework before the final):
1. Would someone stop scrolling?
2. Does the opening create curiosity or interest?
3. Is there a reason to keep watching or swiping?
4. Does every slide, frame or scene add something?
5. Does the post deliver what the hook promised?
6. Is the ending satisfying or memorable?
7. Is it relevant to merchants (or the LinkedIn audience)?
8. Does it feel fresh next to the last few posts?

## 7. Old posts by category (in `00-Old-Posts/`)

| Post | Where it lives | Category |
|---|---|---|
| Launch carousel, object style ("Nobody is downloading your café's app") | `wystak/WYSTAK-SOCIAL-MEDIA/00-Old-Posts/instagram/carousels/launch/` | 04 Promotional |
| Launch carousel v1, phone mockups (8 slides) | `wystak/WYSTAK-SOCIAL-MEDIA/00-Old-Posts/instagram/carousels/launch-v1/` | 04 Promotional |
| Grocery carousel ("Your store is not on their list") | `wystak/WYSTAK-SOCIAL-MEDIA/00-Old-Posts/instagram/carousels/grocery/` | 04 Promotional (merchant acquisition, grocery) |
| Salon carousel ("When did your clients last visit?") | `wystak/WYSTAK-SOCIAL-MEDIA/00-Old-Posts/instagram/carousels/salon/` | 04 Promotional (merchant acquisition, salons) |
| LinkedIn: Introducing Wystak | `wystak/WYSTAK-SOCIAL-MEDIA/00-Old-Posts/linkedin/introducing-wystak/` | 04 Promotional (launch) |
| LinkedIn: Nobody is downloading your café's app | `wystak/WYSTAK-SOCIAL-MEDIA/00-Old-Posts/linkedin/nobody-downloads-your-app/` | 04 Promotional |
| LinkedIn: One pass, both wallets | `wystak/WYSTAK-SOCIAL-MEDIA/00-Old-Posts/linkedin/one-pass-both-wallets/` | 02 Product & Features |
| LinkedIn: Regulars without an app (myth) | `wystak/WYSTAK-SOCIAL-MEDIA/00-Old-Posts/linkedin/regulars-without-an-app/` | 02 Product & Features (myth-busting opener, product answer) |
| Pre-launch teaser single posts (torn paper, billboard v1-v4, post 2) | `00-Old-Posts/instagram/single-posts/prelaunch*/` | 04 Promotional (pre-launch awareness) |
| LinkedIn: pre-launch teaser | `00-Old-Posts/linkedin/prelaunch-teaser/` | 04 Promotional (pre-launch awareness) |
| Palm-tree reveal film | `videos/wystak-palm-reveal/`, `00-Old-Posts/instagram/reels/finals/wystak-palm-reveal.mp4` | 04 Promotional (brand reveal) |
| Launch reel | `videos/wystak-launch-reel/`, `wystak/WYSTAK-SOCIAL-MEDIA/00-Old-Posts/instagram/reels/finals/wystak-launch-reel.mp4` | 04 Promotional |
| Launch intro film | `videos/wystak-launch-intro/`, `reels/finals/launch-intro/` | 04 Promotional |
| Hype reel (no voiceover) | `videos/wystak-hype-reel/` | 04 Promotional |
| iPhone reel (McDonald's-style rhythm) | `videos/wystak-iphone-reel/` | 02 Product & Features |
| Loyalty evolution reel | `videos/loyalty-evolution-reel/`, `reels/finals/loyalty-evolution-reel.mp4` | 01 Educate & Inform (with a Wystak payoff) |
| Merchant advice reel (script only) | `wystak/WYSTAK-SOCIAL-MEDIA/00-Old-Posts/instagram/reels/scripts/loyalty-merchant-advice-reel.md` | 01 Educate & Inform |

Gaps so far: nothing yet in 03 Case Studies or 05 Festival Greetings, and Promotional holds most posts so far, so the next posts should lean to Educate, Case Studies and festivals.
