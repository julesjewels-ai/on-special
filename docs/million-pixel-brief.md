# THE MILLION DOLLAR GRID — Creative Brief

**Project codename:** GRID/1M
**Format:** $1,000,000 pixel-marketplace campaign site
**Prepared by:** Virtual mastermind session, June 2026
**Status:** Concept brief → prototype roadmap

---

## 1. Concept

### The core idea

A single 1,000 × 1,000 pixel canvas — one million pixels — where every pixel
costs exactly $1. Buyers claim a region, upload artwork (or pick colors), and
attach a link plus hover text. The grid is the product, the billboard, and the
story: when it sells out, the site has generated $1,000,000 and become a
permanent, zoomable monument to everyone who bought in.

This is a deliberate reboot of the 2005 Million Dollar Homepage, rebuilt for
2026: the original proved the economics; ours wins on *experience*. The 2005
page was a flat GIF mosaic. GRID/1M is a living, explorable object — closer to
a digital sculpture than a banner farm.

**Why it can work again:**

- The price is the marketing. "$1 per pixel, one million pixels" explains
  itself in one sentence — earned media does the heavy lifting.
- Scarcity is real and visible. The grid fills up in public, in real time.
  Every purchase shrinks the remaining canvas, which is itself a countdown.
- Low floor, high ceiling. A student can spend $1; a brand can spend $100,000
  for a landmark position. Both appear on the same artifact.

### What a buyer gets

| Element | Detail |
| --- | --- |
| Pixels | Color or image-mapped region of the grid |
| Link | Outbound URL, rel-attributed, moderated |
| Hover card | Name/handle, 140-char message, optional logo |
| Permanence | Grid is archived and served for a guaranteed 10 years |
| Certificate | Shareable "deed" page + image with coordinates (e.g. `GRID/1M — Block (412, 87)`) |

---

## 2. Experience enhancements

### 2.1 Zoomed-in viewing

- **Deep-zoom tiled rendering** (Google-Maps-style tile pyramid: the grid is
  pre-rendered at 6–8 zoom levels and served as 256×256 WebP tiles from a CDN).
  Smooth pinch/scroll zoom from "whole grid" down to individual pixels.
- **Minimap + coordinate search:** jump to any coordinate, owner name, or
  brand. Each region has a permalink (`grid.example/at/412,87`) so owners can
  share their exact spot.
- **Hover/tap reveals** the owner card without leaving the canvas.

### 2.2 3D animated pixel visualization

- The flat grid can be toggled into a **3D "relief" mode**: each pixel extrudes
  into a voxel whose height maps to purchase recency, price tier, or click
  popularity. The grid becomes a slowly breathing cityscape.
- Built with **WebGL (Three.js / react-three-fiber) using instanced rendering**
  — one draw call can handle 1M instanced cubes on desktop GPUs; mobile falls
  back to a heightmap-displaced plane (one mesh, same visual effect, ~free).
- **Purchase moments are theatrical:** when a block sells, its voxels ripple
  upward and settle, broadcast live to everyone viewing (WebSocket event).
  Watching the grid get bought is the show.

### 2.3 Viewing from different angles

- Orbit/tilt camera in 3D mode (constrained: 0–60° tilt, full 360° orbit) so
  the grid reads as a physical object on a plinth.
- **Cinematic flyover mode:** an idle-state auto-camera glides across the
  skyline — perfect for the homepage hero, livestream embeds, and a
  twice-daily rendered video posted to social ("Day 37 flyover").
- **"My block" camera bookmark:** every owner gets a saved camera angle
  featuring their pixels, baked into their shareable certificate.

---

## 3. Scaling beyond the first million

Sequenced so each stage is only unlocked by selling out the previous one —
scarcity is never diluted retroactively.

1. **Stage 1 — The Face (this campaign).** 1,000×1,000 grid, $1/pixel,
   $1M total. The flat grid is canonically "Face One."
2. **Stage 2 — The Cube.** The sold-out face becomes one side of a
   1,000×1,000×6 **cube** (rendered in the existing 3D engine). Five new faces
   open at escalating prices ($2/pixel face two, $3 face three…). Original
   buyers keep the prestige position: Face One is the cube's "front."
   Total potential: $20M across the cube without changing the tech stack.
3. **Stage 3 — Depth (voxels).** Behind each face, sell voxel *layers* —
   the grid gains literal depth, explorable by slicing the camera through it.
   Layers can be themed (a charity layer, a time-capsule layer sealed for 10
   years).
4. **Stage 4 — Districts/API.** Open a partner API so brands, cities, or
   events can commission satellite grids ("The Festival Grid") on white-label
   terms — the agency-revenue tail.

The discipline: **never mint new inventory while current inventory is
unsold.** The roadmap is announced up front so early buyers know their face
appreciates in narrative value as the structure grows.

---

## 4. Virtual mastermind group

| Role | Owner of | Key responsibilities | Concrete first step |
| --- | --- | --- | --- |
| **Product / Technical Lead** | The grid itself | Architecture (tile pipeline, WebGL renderer, real-time purchase events), inventory integrity (no double-sold pixels), uptime, 10-year archival plan | Build a spike: render 1M instanced voxels at 60fps in the browser and a transactional "claim region" API with row-level locking. Two weeks, pass/fail. |
| **Creative Designer** | The experience | Art direction, motion design, the 3D "purchase moment," brand identity, the certificate/deed artifact, Awwwards submission quality bar | Produce 3 art-direction boards (e.g. *Monument*, *Arcade*, *Observatory*) with motion tests, and pick one in a 1-week design sprint. |
| **Payment Systems Specialist** | The money | Stripe integration, fraud/chargeback policy, refund rules, tax (digital-goods VAT/GST by region), reconciliation between payments and pixel inventory | Stand up Stripe Checkout in test mode wired to a reservation flow: pixels lock for 15 minutes at checkout, release on abandonment. Document the chargeback playbook. |
| **Marketing Strategist** | The story | The 100-day campaign calendar, PR (the "$1M webpage is back" pitch), influencer seeding, daily content engine (flyover videos, sold-block announcements), referral program | Draft the press embargo kit and pre-sell 5 anchor buyers (one Landmark, four Districts) so launch day opens at ~25% sold — momentum is the product. |
| **Distribution Lead** | Reach & channels | SEO/permalink strategy, social embeds (live grid widget), partnerships (newsletters, podcasts, creator collabs), affiliate/referral plumbing, community (Discord) | Build the embeddable live-grid widget (iframe + oEmbed) and place it with 10 launch partners; instrument referral codes end-to-end. |

Operating cadence: 30-minute daily standup during the 100-day window; the
marketing calendar (§7) is the shared heartbeat.

---

## 5. Prototype roadmap

### Phase 0 — Spike (weeks 1–2)
- WebGL feasibility test (1M voxels, mobile fallback).
- Transactional claim API prototype (PostgreSQL, `SELECT … FOR UPDATE` on
  region rows; regions stored as rectangles, not per-pixel rows).
- Stripe Checkout test-mode round trip.

### Phase 1 — MVP (weeks 3–8)
**Must ship:**
- 2D deep-zoom grid with hover cards, permalinks, coordinate search.
- Region picker → upload artwork → moderation queue → live on grid.
- Checkout with 15-minute pixel reservation.
- Real-time "sold" events (WebSocket) + live counter of pixels remaining.
- Owner dashboard: edit link/artwork (artwork edits re-enter moderation).
- Admin: moderation, refunds, region revocation (ToS violations).

**Deliberately deferred to fast-follow (weeks 9–12):** 3D relief mode,
flyover videos, referral program, certificates.

### Payment integration requirements
- **Processor:** Stripe (Checkout + Radar). Apple Pay / Google Pay / Link
  enabled — impulse $1–$100 purchases live or die on one-tap payment.
- **Security:** no card data touches our servers (Stripe-hosted checkout,
  SAQ-A PCI scope). Webhook-driven fulfillment with idempotency keys; pixels
  are granted only on `payment_intent.succeeded`. Rate limiting + Radar rules
  against card-testing (a $1 product is a card-testing magnet — set a $5
  minimum order, see §6).
- **Pricing model:** one-time purchase, $1/pixel list price, sold in blocks
  (§6). Stripe fees (~2.9% + 30¢) mean tiny orders are margin-negative —
  another reason for the $5 floor. All prices USD; Stripe handles currency
  presentment. Refunds: 14 days if artwork hasn't been published; none after.
- **Compliance:** Stripe Tax for VAT/GST on digital goods; ToS forbids
  illegal/adult/deceptive content with revoke-without-refund clause.

### Go-to-market strategy
1. **Pre-launch (2 weeks):** waitlist + teaser (the empty grid, slowly
   breathing in 3D). Press embargo: "The Million Dollar Homepage is back,
   and this time it's a sculpture." Anchor buyers pre-committed.
2. **Launch (day 1):** open at ~25% sold (anchors + waitlist early access).
   Live counter, livestreamed grid on YouTube/Twitch.
3. **Sustain (days 2–99):** the daily-mechanic calendar (§7) gives press and
   social a reason to come back every single day.
4. **Climax (day 100):** final-block live event; the grid "freezes" in a
   ceremony and Stage 2 (the Cube) is teased.

---

## 6. Inventory & purchase structure

**Unit of sale:** a *block* = 10×10 pixels = 100 pixels = **$100**.
(Blocks keep artwork legible, simplify inventory to 10,000 units, and match
the proven MDH model.) The grid = **10,000 blocks total**.

The brief's example tiers (100 × 1,000-block bundles, etc.) would require 10×
more inventory than exists, so the ladder below is rebalanced to sum exactly
to 10,000 blocks while maximizing both headline revenue and grassroots reach:

| Tier | Size (blocks) | Pixels | Price | Qty available | Blocks consumed | Revenue potential |
| --- | --- | --- | --- | --- | --- | --- |
| **Monolith** | 1,000 | 100,000 | $100,000 | 2 | 2,000 | $200,000 |
| **District** | 500 | 50,000 | $50,000 | 3 | 1,500 | $150,000 |
| **Avenue** | 200 | 20,000 | $20,000 | 8 | 1,600 | $160,000 |
| **Plaza** | 100 | 10,000 | $10,000 | 12 | 1,200 | $120,000 |
| **Corner** | 50 | 5,000 | $5,000 | 20 | 1,000 | $100,000 |
| **Storefront** | 20 | 2,000 | $2,000 | 40 | 800 | $80,000 |
| **Billboard** | 10 | 1,000 | $1,000 | 60 | 600 | $60,000 |
| **Poster** | 5 | 500 | $500 | 80 | 400 | $40,000 |
| **Tile** | 1 | 100 | $100 | unlimited until sold out | 900 | $90,000 |
| **Total** | | 1,000,000 | | | **10,000** | **$1,000,000** |

**Why this shape maximizes the offer:**
- The two Monoliths are PR events in themselves ("Who bought 10% of the
  internet's new million-dollar page?") and anchor 20% of revenue in 2 sales.
- Quantities *increase* as size decreases — a classic scarcity pyramid. Big
  tiers sell out first and visibly, creating urgency cascades downward
  ("Districts are gone; Avenues nearly gone").
- 900 Tile blocks (~9% of the grid) protect the grassroots story: thousands
  of small names on the monument, not just brands.
- **Order rules:** maximum 1 Monolith per buyer; maximum 1,000 blocks per
  buyer across all tiers (no one may own >10% of the grid). Minimum order
  $5 — single pixels ($1) exist only as a promotional mechanic on designated
  calendar days (§7), sold in capped daily drops of 2,000 pixels to contain
  card-testing fraud and per-transaction fee drag.

---

## 7. The 100-day campaign clock

**Hard deadline:** 100 days from launch. Whatever is unsold at midnight on
Day 100 is *retired forever* — rendered as permanent "static" on the grid.
The deadline is credible because it's destructive: unsold pixels aren't
discounted later, they're gone. (Goal, obviously: sell out before Day 100.)

Daily mechanics run on a repeating weekly rhythm with escalating arcs:

| Weekly slot | Mechanic |
| --- | --- |
| **Mon — Referral Day** | 50% referral commission (paid in account credit) on any purchase via your link |
| **Tue — Tier Spotlight** | One tier gets a perk, e.g. "20% bonus pixels free with any Billboard (10-block) purchase" |
| **Wed — Dollar Drop** | 2,000 single pixels released at $1 each, first-come (the viral/TikTok day) |
| **Thu — Creator Day** | A commissioned artist livestreams designing a buyer's block; co-marketing with their audience |
| **Fri — Flash Window** | 6-hour window: free upgrade one tier up (buy a Poster, get Billboard placement) |
| **Sat — Community Canvas** | Collaborative charity block: $1 entries color a shared region; proceeds matched to charity |
| **Sun — The Flyover** | Cinematic 3D render of the week's growth posted everywhere + "block of the week" award |

**Escalation arcs:** Day 1 launch event · Day 25 "Quarter Sold" milestone
drop (Cube teaser) · Day 50 half-time show (live auction of one reserved
showcase Avenue) · Days 90–100 "Final Ten" — one final mechanic per day,
countdown clock on every page, ending in the Day-100 freeze ceremony,
livestreamed.

Rule of discipline: mechanics give **bonus value, never price cuts on the
core $1/pixel price**. The dollar is sacred — discounting it breaks the
headline.

---

## 8. Awwwards-grade quality bar

Target: genuine Site of the Year candidacy, scored against the official
weighted criteria.

**Design (40%)** — Art direction *Monument*: the grid presented as a physical
object — dark gallery environment, single dramatic light source, the canvas
glowing like stained glass as it fills. Custom variable typeface for the
counter. A strict two-surface palette (environment vs. canvas) so buyer
artwork provides all the color — the chaos of the grid *is* the palette, and
the design frames it like a gallery frames a Pollock.

**Usability (30%)** — Core Web Vitals as a launch gate: LCP < 2.0s via
static-first hero (the 3D scene streams in after first paint), tile pyramid
on CDN, instanced rendering with device-tier fallbacks (full voxels →
heightmap → static render). Full keyboard navigation of the grid, screen-
reader region descriptions ("Block 412,87 — owned by …"), `prefers-reduced-
motion` honored everywhere, one-tap checkout. The 3D layer is progressive
enhancement, never a wall.

**Creativity (20%)** — The signature interactions: the live purchase ripple,
the orbiting monument, the slice-through camera (Stage 3 tease), and the
Day-100 freeze ceremony. Nobody has watched a million-dollar artifact get
built pixel-by-pixel in real time, in 3D, with a hard deadline. That's the
"never seen this before" moment juries reward.

**Content (10%)** — Every block is a story: hover cards, the "Why I bought
pixel (412, 87)" micro-interview series, daily flyovers, transparent live
revenue counter. Copy voice: monumental but wry ("One dollar. One pixel.
Forever-ish.").

---

## Next steps

1. **Week 1–2:** Phase-0 spikes (WebGL feasibility, claim API, Stripe round
   trip) — go/no-go gate.
2. **Week 1 (parallel):** Creative sprint → pick art direction; legal review
   of ToS, content policy, refund/chargeback policy, "10-year guarantee"
   wording.
3. **Week 3:** Lock the tier table and 100-day calendar; begin anchor-buyer
   outreach (target: 2 Monoliths + 3 Districts soft-committed pre-launch).
4. **Week 8:** MVP feature-complete; closed beta with waitlist top-100.
5. **Launch:** open at ~25% sold, clock starts, daily cadence begins.

**Primary risks to manage:** card-testing fraud on low-price SKUs ($5 floor +
Radar), content moderation at scale (pre-publication queue, human review for
blocks ≥ Avenue), and the "ghost town" failure mode if launch momentum stalls
(mitigated by anchor pre-sales and the destructive deadline).
