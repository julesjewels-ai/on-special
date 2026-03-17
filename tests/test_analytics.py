"""Tests for Analytics."""

from src.core.analytics import Analytics


def test_track_foot_traffic_correlation() -> None:
    """Test tracking foot traffic correlation."""
    analytics = Analytics()
    result = analytics.track_foot_traffic_correlation("post_1")
    assert result["post_id"] == "post_1"
    assert 0.0 <= result["correlation"] <= 1.0


def test_get_historical_performance() -> None:
    """Test getting historical performance."""
    analytics = Analytics()
    result = analytics.get_historical_performance("bar_1")
    assert result["bar_id"] == "bar_1"
    assert "best_day" in result
    assert "avg_engagement_rate" in result
    assert "top_special" in result
