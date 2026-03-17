#!/usr/bin/env python3
"""
On Special – AI Social Agent for Bars & Restaurants

AI agent that turns a bar's daily specials into ready-to-post social content across Instagram, Facebook, and Google. Bar owner drops tonight's specials into a dashboard; the agent writes captions, sch
"""

import argparse
from src.core.app import App


def main() -> None:
    """Main entry point with CLI support."""
    parser = argparse.ArgumentParser(description="On Special – AI Social Agent for Bars & Restaurants")
    parser.add_argument("--version", action="version", version="0.1.0")
    args = parser.parse_args()

    app = App()
    app.run()


if __name__ == "__main__":
    main()
