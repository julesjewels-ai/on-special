---
name: production-feature-map
description: Production readiness backlog for On Special – AI Social Agent for Bars & Restaurants. Use when hardening, scaling, or preparing for deployment.
---

# Production Feature Map — On Special – AI Social Agent for Bars & Restaurants

> AI agent that turns a bar's daily specials into ready-to-post social content across Instagram, Facebook, and Google. Bar owner drops tonight's specials into a dashboard; the agent writes captions, schedules posts, and adjusts messaging based on weather, local events, and historical crowd data. Tracks which posts correlate with same-night POS sales spikes. $99/mo single location, $299/mo multi-location. Start with 10 bars in one neighborhood, validate with foot-traffic-to-post correlation.

**Tech Stack:** Python, FastAPI, PostgreSQL, Redis, React, OpenAI, Celery, Docker

## How To Use This Skill

1. Open `CHECKLIST.md` in this directory for the production hardening backlog.
2. Items are prioritized P0 (blocks deployment) → P3 (nice-to-have).
3. Work through P0 items first — these are non-negotiable for production.
4. Skip items explicitly marked as not applicable to your project type.
