"""AI Social Agent for generating and scheduling posts."""
import uuid
from typing import Dict, List, Optional
from datetime import datetime

from src.core.models import Post, Special, WeatherContext


class SocialAgent:
    """Agent responsible for writing captions and scheduling posts."""

    def __init__(self) -> None:
        """Initialize the SocialAgent."""
        self.platforms = ["instagram", "facebook", "google"]

    def adjust_messaging(self, weather: Optional[WeatherContext], events: List[str]) -> str:
        """Adjust messaging based on context (weather, events)."""
        context_notes = []
        if weather:
            if weather.is_raining:
                context_notes.append("Cozy up inside out of the rain")
            elif weather.temperature > 80:
                context_notes.append("Beat the heat with a cold drink")

        if events:
            context_notes.append(f"Pre-game or post-game for {', '.join(events)}")

        return ". ".join(context_notes) if context_notes else "Join us tonight"

    def generate_captions(
        self, special: Special, weather: Optional[WeatherContext] = None, events: Optional[List[str]] = None
    ) -> List[Post]:
        """Generate captions for each platform."""
        events = events or []
        messaging_context = self.adjust_messaging(weather, events)

        posts = []
        for platform in self.platforms:
            # Mocking AI generation
            if platform == "instagram":
                caption = f"📸 {special.title}! Only ${special.price}. {special.description}. {messaging_context}! #Special"
            elif platform == "facebook":
                caption = f"Tonight's Special: {special.title} for ${special.price}. {special.description}. {messaging_context}."
            else:  # google
                caption = f"New Special: {special.title} - ${special.price}. {messaging_context}."

            post = Post(
                id=str(uuid.uuid4()),
                special_id=special.id,
                platform=platform,
                caption=caption,
                scheduled_time=special.date,  # default schedule to the special's date
            )
            posts.append(post)

        return posts

    def schedule_post(self, post: Post) -> None:
        """Schedule a post on the respective platform."""
        # Mocking scheduling
        post.status = "scheduled"
        print(f"[{post.platform.upper()}] Post scheduled for {post.scheduled_time}: {post.caption}")
