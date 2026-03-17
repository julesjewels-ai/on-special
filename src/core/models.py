"""Data models for On Special."""
from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Optional


@dataclass
class Bar:
    """Represents a bar or restaurant location."""

    id: str
    name: str
    location: str
    social_handles: Dict[str, str] = field(default_factory=dict)
    historical_crowd_data: Dict[str, str] = field(default_factory=dict)


@dataclass
class Special:
    """Represents a daily special."""

    id: str
    bar_id: str
    title: str
    description: str
    price: float
    date: datetime


@dataclass
class WeatherContext:
    """Represents weather context for a location."""

    temperature: float
    condition: str
    is_raining: bool


@dataclass
class Post:
    """Represents a generated social media post."""

    id: str
    special_id: str
    platform: str
    caption: str
    scheduled_time: datetime
    status: str = "draft"
