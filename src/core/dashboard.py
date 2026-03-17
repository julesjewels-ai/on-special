"""Dashboard for managing bars and specials."""
from typing import Dict, List, Tuple
from src.core.models import Bar, Special


class Dashboard:
    """Dashboard for submitting specials and managing locations."""

    def __init__(self) -> None:
        """Initialize the dashboard."""
        self.bars: Dict[str, Bar] = {}
        self.specials: List[Tuple[Bar, Special]] = []

    def manage_locations(self, new_bars: List[Bar]) -> None:
        """Add and manage bar locations."""
        for bar in new_bars:
            self.bars[bar.id] = bar
            print(f"Added/Updated location: {bar.name} ({bar.location})")

    def submit_special(self, bar: Bar, special: Special) -> None:
        """Submit a new special to the dashboard."""
        if bar.id not in self.bars:
            self.bars[bar.id] = bar

        self.specials.append((bar, special))
        print(f"Submitted special '{special.title}' for {bar.name}")
