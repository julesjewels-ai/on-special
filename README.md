# On Special – AI Social Agent for Bars & Restaurants

AI agent that turns a bar's daily specials into ready-to-post social content across Instagram, Facebook, and Google. Bar owner drops tonight's specials into a dashboard; the agent writes captions, schedules posts, and adjusts messaging based on weather, local events, and historical crowd data. Tracks which posts correlate with same-night POS sales spikes. $99/mo single location, $299/mo multi-location. Start with 10 bars in one neighborhood, validate with foot-traffic-to-post correlation.

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- Redis
- React
- OpenAI
- Celery
- Docker

## Features

- Single-input specials dashboard
- AI caption generation per platform
- Multi-platform post scheduling
- Weather and local event context injection
- POS integration for sales correlation
- Historical performance analytics
- Multi-location management
- Automated A/B caption testing

## Quick Start

```bash
# Clone and setup
git clone <repo-url>
cd on-special-–-ai-social-agent-for-bars-&-restaurants
make install

# Run the application
make run
```

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

## Development

```bash
make install  # Create venv and install dependencies
make run      # Run the application
make test     # Run tests
make clean    # Remove cache files
```

## Testing

```bash
pytest tests/ -v
```
