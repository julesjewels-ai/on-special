"""Tests for SocialAgent."""
from datetime import datetime

from src.core.agent import SocialAgent
from src.core.models import Special, WeatherContext


def test_adjust_messaging() -> None:
    """Test messaging adjustment logic."""
    agent = SocialAgent()

    weather = WeatherContext(temperature=60.0, condition="Raining", is_raining=True)
    events = ["Local Game"]

    msg = agent.adjust_messaging(weather, events)
    assert "Cozy up inside out of the rain" in msg
    assert "Pre-game or post-game for Local Game" in msg

    weather_hot = WeatherContext(temperature=90.0, condition="Sunny", is_raining=False)
    msg_hot = agent.adjust_messaging(weather_hot, [])
    assert "Beat the heat with a cold drink" in msg_hot


def test_generate_captions() -> None:
    """Test generating captions."""
    agent = SocialAgent()
    special = Special(
        id="s1",
        bar_id="b1",
        title="Burger Night",
        description="Half price burgers",
        price=6.0,
        date=datetime.now(),
    )

    posts = agent.generate_captions(special)
    assert len(posts) == 3
    platforms = [p.platform for p in posts]
    assert "instagram" in platforms
    assert "facebook" in platforms
    assert "google" in platforms


def test_schedule_post() -> None:
    """Test scheduling post changes status."""
    agent = SocialAgent()
    special = Special(
        id="s1",
        bar_id="b1",
        title="Burger Night",
        description="Half price burgers",
        price=6.0,
        date=datetime.now(),
    )
    posts = agent.generate_captions(special)

    post = posts[0]
    assert post.status == "draft"

    agent.schedule_post(post)
    assert post.status == "scheduled"
