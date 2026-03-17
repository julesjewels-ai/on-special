"""Tests for POSIntegration."""

from src.core.pos import POSIntegration


def test_record_sale() -> None:
    """Test recording a sale."""
    pos = POSIntegration()
    pos.record_sale("post_1", 10.0)
    pos.record_sale("post_1", 20.0)

    assert "post_1" in pos.sales
    assert len(pos.sales["post_1"]) == 2
    assert pos.sales["post_1"] == [10.0, 20.0]


def test_correlate_sales() -> None:
    """Test correlating sales."""
    pos = POSIntegration()
    pos.record_sale("post_1", 10.0)
    pos.record_sale("post_1", 20.0)

    total = pos.correlate_sales("post_1")
    assert total == 30.0

    empty_total = pos.correlate_sales("post_2")
    assert empty_total == 0.0
