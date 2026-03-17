"""Tests for core models."""
from datetime import datetime

from src.core.models import Bar, Post, Special, WeatherContext


def test_bar_initialization() -> None:
    """Test initializing a Bar."""
    bar = Bar(id="1", name="Test Bar", location="NYC", social_handles={"instagram": "@testbar"})
    assert bar.name == "Test Bar"
    assert bar.location == "NYC"
    assert bar.social_handles["instagram"] == "@testbar"


def test_special_initialization() -> None:
    """Test initializing a Special."""
    now = datetime.now()
    special = Special(id="s1", bar_id="1", title="Beer", description="Cheap beer", price=2.0, date=now)
    assert special.title == "Beer"
    assert special.price == 2.0
    assert special.date == now


def test_weather_context_initialization() -> None:
    """Test initializing WeatherContext."""
    weather = WeatherContext(temperature=70.0, condition="Sunny", is_raining=False)
    assert weather.temperature == 70.0
    assert not weather.is_raining


def test_post_initialization() -> None:
    """Test initializing a Post."""
    now = datetime.now()
    post = Post(id="p1", special_id="s1", platform="instagram", caption="Great special!", scheduled_time=now)
    assert post.platform == "instagram"
    assert post.status == "draft"
