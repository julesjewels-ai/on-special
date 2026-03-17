"""Tests for Dashboard."""
from datetime import datetime

from src.core.dashboard import Dashboard
from src.core.models import Bar, Special


def test_manage_locations() -> None:
    """Test managing locations."""
    dashboard = Dashboard()
    bar = Bar(id="b1", name="Dive Bar", location="Uptown")
    dashboard.manage_locations([bar])
    assert "b1" in dashboard.bars
    assert dashboard.bars["b1"].name == "Dive Bar"


def test_submit_special() -> None:
    """Test submitting a special."""
    dashboard = Dashboard()
    bar = Bar(id="b1", name="Dive Bar", location="Uptown")
    special = Special(
        id="s1",
        bar_id="b1",
        title="Pint Night",
        description="$3 Pints",
        price=3.0,
        date=datetime.now(),
    )

    dashboard.submit_special(bar, special)
    assert len(dashboard.specials) == 1

    saved_bar, saved_special = dashboard.specials[0]
    assert saved_bar.id == "b1"
    assert saved_special.title == "Pint Night"
    assert "b1" in dashboard.bars
