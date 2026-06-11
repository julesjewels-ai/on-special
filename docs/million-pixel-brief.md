# THE MILLION — Creative Brief
### A $1,000,000 pixel marketplace, run like a $1M advertising agency

*Brainstorm output from a facilitated creative session. Status: concept brief, pre-MVP.*

---

## 1. The Concept

**One grid. One million pixels. One dollar each. One hundred days.**

A 1,000 × 1,000 pixel canvas where every pixel is purchasable for $1. Each pixel
(or block of pixels) carries a color, an image region, a hyperlink, and a hover
caption. When the grid sells out, the canvas is frozen forever as a permanent
artifact of the internet in 2026 — a digital mosaic of a million tiny ads.

**The reframe that makes it an agency, not a gimmick:** we are not selling
pixels — we are selling *placement in a cultural event*. The Million Dollar
Homepage (2005) proved the mechanic; the press coverage, not the pixels, drove
the sales. So the product is structured like an ad agency campaign:

- **The inventory** is the grid (media buying).
- **The creative** is the live, animated, explorable canvas (the work).
- **The campaign** is the 100-day countdown with daily activations (the media plan).
- **The clients** are every buyer, from a $1 individual to a $10,000 brand anchor.

Positioning line: ***"The last billboard on the internet."***

Why it can work in 2026 when "pixel page" clones failed in 2006: the clones
copied the inventory but not the event. This version engineers the event —
scarcity tiers, a countdown, daily mechanics, and an Awwwards-grade artifact
people share because it's beautiful, not because it's cheap.

---

## 2. Experience Enhancements

The grid must feel like a *place*, not a spreadsheet of `<div>`s.

### 2.1 Deep zoom ("the satellite view")
- Google-Maps-style semantic zoom: at full zoom-out you see the mosaic as one
  image; zooming in progressively reveals block boundaries, then individual
  pixels, then metadata (owner, link, message, purchase date).
- Implemented as a tiled image pyramid (like map tiles) rendered over WebGL —
  the grid is a texture, not a million DOM nodes. Smooth 60fps pan/zoom on
  mobile is non-negotiable (Usability 30%).

### 2.2 3D animated pixel visualization ("the monolith view")
- A toggle lifts the flat canvas into 3D: each pixel becomes a voxel whose
  **height = purchase recency or price tier**, so the canvas becomes a living
  city skyline of who bought what, when.
- Idle animation: a slow "heartbeat" wave ripples across the voxels; a new
  purchase fires a visible light pulse at its coordinates in real time. Buying
  a pixel *visibly changes the world* — that moment is the shareable clip.

### 2.3 Orbit / multi-angle viewing
- Free orbit camera (drag to rotate, pinch to zoom) around the 3D structure,
  with three cinematic presets: **Flat** (top-down, the classic homepage),
  **Skyline** (45° isometric), **Street** (low angle gliding between voxel
  towers — buyers can screenshot "their tower" from street level).
- Every block gets a permanent share URL that encodes a camera position:
  `themillion.app/p/420,69?view=street` — buyers market the site for us.

---

## 3. Scaling Beyond the First Million

Don't dilute the original grid — **the sell-out is the product**. Scale by
adding *dimensions*, not pixels:

1. **The Cube (year 2).** The sold-out grid becomes Face 1 of a 1,000³ cube.
   Five more faces release one at a time, each only unlocking when the previous
   face sells out. Original Face-1 owners get first-refusal on the mirrored
   coordinate of each new face — instant resale/upgrade demand.
2. **Layers (the z-axis).** Above the permanent base layer, sell *temporal*
   layers: a translucent overlay where a region can be rented for 24 hours
   (takeovers, drops, announcements). Recurring revenue without ever
   devaluing a purchased pixel. This is the actual agency business: the base
   grid is the stunt; layer rentals are the media product.
3. **The Archive Hall.** Each completed face/era is frozen and placed in an
   explorable 3D gallery — a museum of grids. Scarcity compounds: "Face 1,
   2026" becomes the vintage.

Rule for all scaling: **never reprint a sold edition.** Every expansion is a
new edition with its own countdown event.

---

## 4. The Virtual Mastermind Group

| Role | Owner of | Key responsibilities | Concrete first step |
|---|---|---|---|
| **Product / Technical Lead** | The grid works | Architecture, WebGL render pipeline, real-time purchase sync, atomic inventory (two people must never buy the same pixel), uptime during traffic spikes | Build a spike: 1M-pixel WebGL canvas + tile server, load-test pan/zoom at 60fps on a mid-range phone |
| **Creative Designer** | The grid is beautiful | Art direction, the 3D voxel language, motion design, purchase-flow choreography, content moderation guidelines for uploaded art, Awwwards submission | Produce 3 visual-direction boards (Flat/Skyline/Street) and a motion prototype of the "purchase pulse" |
| **Payment Systems Specialist** | The dollar moves safely | Stripe integration, fraud/chargeback policy, KYC threshold for large blocks, refund policy for moderated content, tax/VAT handling, PCI scope | Open a Stripe account, model fees across the bundle tiers, and write the one-page refund & moderation policy |
| **Marketing Strategist** | People show up | The 100-day calendar, PR narrative ("the last billboard"), influencer seeding, referral mechanics, press kit, launch-day moment | Draft the press release dated *day 100* (sell-out announcement) and work backwards to the day-1 story |
| **Distribution Lead** | People keep showing up | SEO of the permanent artifact, the share-URL system, partnerships (newsletters, Product Hunt, indie-maker communities), affiliate program for the referral days | Map 50 communities/newsletters whose audiences buy novelty internet artifacts; secure 5 day-1 commitments |

Weekly cadence: 30-min standup against one metric — **pixels sold per day vs.
the 10,000/day pace needed to sell out in 100 days.**

---

## 5. Prototype Roadmap

### Phase 0 — Spike (weeks 1–2)
- WebGL grid rendering 1M pixels with tile-pyramid zoom.
- Atomic reservation: pixel locked on checkout-start, released after 10 min.

### Phase 1 — MVP (weeks 3–6)
1. Flat grid view with deep zoom (3D ships in Phase 2 — the mechanic must work before the spectacle).
2. Block picker: drag-select a region → see price → checkout.
3. Stripe Checkout purchase flow; pixel ownership record + image/link/caption upload.
4. Live counter ("987,344 pixels remaining") and real-time grid updates via WebSocket.
5. Moderation queue — nothing renders publicly until approved.
6. Share URLs per block.

### Phase 2 — The Spectacle (weeks 7–10)
- 3D voxel mode, orbit camera, purchase pulse animation, cinematic presets.
- Referral system (unique codes, tracked discounts) ahead of the campaign days that need it.
- Awwwards-grade polish pass (see §8 scorecard).

### Payment integration requirements
- **Processor:** Stripe (Checkout + Radar). Apple Pay/Google Pay mandatory —
  a $1–$20 impulse buy dies at a card form. PayPal as fallback for the
  novelty-buyer demographic.
- **Security:** Stripe-hosted fields (SAQ-A PCI scope), webhook-driven
  fulfillment (a pixel is only painted on `payment_intent.succeeded`),
  idempotency keys on every order, server-side price calculation only.
- **Fraud posture:** purchases ≥ $1,000 get manual review + verified business
  details (these buyers also get a human concierge — agency behavior, and it
  doubles as KYC). Chargeback on a rendered block → block reverts to unsold.
- **Pricing model:** $1/pixel flat, forever — purity of the hook beats yield
  optimization. Stripe's ~$0.30 fixed fee makes lone $1 sales ~33% fee; so the
  true minimum cart is **5 pixels ($5)**, with single $1 pixels sold only via
  a "pixel jar" mechanic (prepaid credits) or bundled at checkout. Margin
  comes from bundles, layer rentals (later), and the merch/print of the final
  canvas.

### Go-to-market
- **Week −2:** teaser — a blank grid with only the counter and a waitlist;
  seed 10 anchor brands at the 5,000–10,000px tiers pre-launch so day 1 opens
  with visible art on the canvas (nobody buys into an empty room).
- **Day 1:** Product Hunt + press push on the nostalgia story ("21 years after
  the Million Dollar Homepage, the internet gets one last billboard").
- **Days 1–100:** the campaign calendar (§7) *is* the marketing.
- **Day 100:** sell-out (or freeze) event, livestreamed; canvas minted into a
  print edition sold to pixel owners.

---

## 6. Bundle Structure & Purchase Limits

**Hard cap: 10,000 pixels (1% of the grid, $10,000) per buyer** — scarcity at
the top, no monopolies, and "only 10 brands can ever anchor this" is itself a
sales pitch.

Limited-quantity tiers (priced flat at $1/px — scarcity is in the *quantity*,
not a markup; perks make big tiers worth it):

| Tier | Block size | Qty available | Pixels | Revenue | Perk |
|---|---|---|---|---|---|
| **Monolith** | 10,000 px (100×100) | 10 | 100,000 | $100,000 | Concierge placement, tallest voxels in 3D, press-kit mention |
| **Landmark** | 5,000 px | 20 | 100,000 | $100,000 | Premium ring placement, animated hover state |
| **Billboard** | 1,000 px | 100 | 100,000 | $100,000 | Animated GIF region allowed |
| **Plaza** | 500 px | 200 | 100,000 | $100,000 | Custom hover caption styling |
| **Block** | 200 px | 500 | 100,000 | $100,000 | — |
| **Tile** | 100 px (10×10) | 1,500 | 150,000 | $150,000 | The "default" buy; classic homepage unit |
| **Patch** | 50 px | 2,000 | 100,000 | $100,000 | — |
| **Cluster** | 20 px | 5,000 | 100,000 | $100,000 | — |
| **Spark** | 10 px | 7,500 | 75,000 | $75,000 | — |
| **Quint** | 5 px | 10,000 | 50,000 | $50,000 | Minimum cart size |
| **Single** | 1 px | unlimited until full | 25,000 | $25,000 | Via prepaid credits / add-on at checkout |
| | | | **1,000,000** | **$1,000,000** | |

Design logic of the curve:
- **Top 5 tiers = 50% of revenue from just 830 buyers** — closeable by direct
  (agency-style) sales, de-risking the launch.
- **Tile (10×10) is deliberately the largest pool** — it's the iconic unit,
  the price of a t-shirt ($100), and the unit influencers will buy on camera.
- **Each tier's sell-out is a marketing event** ("all 10 Monoliths are gone")
  — eleven scarcity moments instead of one.
- Singles are the long tail and the story ("a million people *could* own this")
  but capped at 2.5% of the grid so they can't stall the sell-out.

---

## 7. The 100-Day Campaign Calendar

**Global mechanic:** sell-out target 10,000 px/day, tracked publicly as a
progress bar — the pace itself becomes content ("we're 3 days ahead of pace").
Discounts never touch the $1 headline price; they take the form of **bonus
pixels, referral credits, and unlock events** (protects the math and the story).

Weekly repeating rhythm:

| Day | Mechanic |
|---|---|
| **Mon — Referral Monday** | Refer a buyer → both get 50% bonus pixels on that purchase (referrals front-load the week) |
| **Tue — Tier Tuesday** | One mid tier gets a perk upgrade for 24h (e.g. Patches get animated hover) |
| **Wed — Coordinates Wednesday** | A hidden treasure pixel announced; whoever buys the block containing it wins a 100px Tile free |
| **Thu — Throwback Thursday** | Spotlight a 2005 Million Dollar Homepage buyer / internet-history story; nostalgia PR beat |
| **Fri — Block Party Friday** | Buy 10+ blocks (any tier) get +20% bonus pixels; group-buy tooling for communities |
| **Sat — Showcase Saturday** | Best pixel art of the week featured site-wide and on socials (owners share = free reach) |
| **Sun — Street View Sunday** | A cinematic 3D flythrough rendered of the week's new purchases, posted as video |

Tentpole events on top of the rhythm:
- **Day 1:** launch + anchor reveal. **Day 10:** first tier sell-out push.
- **Day 25 / 50 / 75:** "quarter milestones" — a region of the 3D view
  physically *rises* on stream as the milestone passes.
- **Day 90–99:** "final countdown" — remaining inventory map published daily;
  FOMO is the only mechanic needed by then.
- **Day 100:** the freeze. Live event; canvas locked; print edition opens.
- **If not sold out by day 100:** unsold pixels go permanently black — they
  become "the void," visible forever. (Scarcity must be real or the whole
  thing is fake. This rule is announced on day 1.)

---

## 8. Awwwards Site-of-the-Year Bar

Target: genuine SOTD → SOTM → SOTY candidacy. Build against the rubric:

| Criterion | Weight | How we score it |
|---|---|---|
| **Design** | 40% | One bold art direction: dark void + luminous voxel grid; custom display typeface for numerals (the counter is the hero); the canvas itself becomes the artwork as it fills — the site literally gets more beautiful every day |
| **Usability** | 30% | 60fps WebGL with graceful 2D fallback; checkout in ≤3 taps with wallet pay; full keyboard navigation of the grid + screen-reader coordinates ("pixel 412, 877 — owned by…"); Core Web Vitals green on mobile (tile pyramid keeps first paint < 1s) |
| **Creativity** | 20% | The purchase pulse, street-level orbit of voxel towers, share-URLs that encode camera angles, the live "heartbeat" of the grid — interactions no template site has |
| **Content** | 10% | The grid is user-generated content with a curation layer (Showcase Saturdays); copywriting voice: monumental, slightly absurd, never corporate ("You are buying one millionth of forever") |

Submission plan: enter for SOTD around day 30 (canvas ~30% full = visually
rich but still alive), so jury traffic converts into buyers — the award
campaign is also a sales channel.

---

## 9. Next Steps

1. **This week:** Tech spike (WebGL 1M-pixel grid + tile zoom) and the three
   visual-direction boards. Kill criterion: if mobile can't hold 60fps, the
   3D mode becomes desktop-only and we decide whether the concept survives.
2. **Week 2:** Stripe account + fee model across tiers; refund/moderation
   policy v1.
3. **Week 3:** Begin anchor-tier outreach (need 5 of 10 Monoliths soft-committed
   before public launch).
4. **Week 4:** Lock the 100-day calendar and day-100 freeze rule; draft the
   day-100 press release first, then the day-1 story.
5. **Go/no-go gate:** spike performant + ≥3 anchor commitments + payment flow
   end-to-end in test mode → green-light Phase 1 build.

**The one-sentence brief:** sell a million dollars of pixels by making the act
of buying a pixel feel like leaving a fingerprint on a monument — and make the
monument gorgeous enough that the internet's design community gives it an award
while it's still being built.
