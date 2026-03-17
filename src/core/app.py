"""Core application logic for On Special – AI Social Agent for Bars & Restaurants."""

from datetime import datetime

from src.core.agent import SocialAgent
from src.core.analytics import Analytics
from src.core.dashboard import Dashboard
from src.core.models import Bar, Special, WeatherContext
from src.core.pos import POSIntegration


class App:
    """Main application class."""

    def __init__(self) -> None:
        """Initialize the application."""
        self.name = "On Special – AI Social Agent for Bars & Restaurants"
        self.dashboard = Dashboard()
        self.agent = SocialAgent()
        self.pos = POSIntegration()
        self.analytics = Analytics()

    def run(self) -> None:
        """Run the main application logic."""
        print(f"Welcome to {self.name}\n")

        # 1. Setup Bar
        bar = Bar(id="bar_001", name="The Rusty Anchor", location="Downtown", social_handles={"instagram": "@rustyanchor"})
        self.dashboard.manage_locations([bar])

        # 2. Setup Special
        special = Special(
            id="spec_001",
            bar_id=bar.id,
            title="Taco Tuesday",
            description="3 for $5 street tacos all night",
            price=5.00,
            date=datetime.now(),
        )
        self.dashboard.submit_special(bar, special)

        # 3. Setup Context
        weather = WeatherContext(temperature=85.0, condition="Sunny", is_raining=False)
        events = ["Local Baseball Game"]

        # 4. Generate & Schedule Posts
        posts = self.agent.generate_captions(special=special, weather=weather, events=events)
        print("\nGenerated Posts:")
        for post in posts:
            self.agent.schedule_post(post)

        # 5. Simulate POS Sales Correlation
        if posts:
            first_post_id = posts[0].id
            print("\nSimulating POS sales...")
            self.pos.record_sale(post_id=first_post_id, amount=15.00)
            self.pos.record_sale(post_id=first_post_id, amount=25.50)

            total_sales = self.pos.correlate_sales(post_id=first_post_id)
            print(f"Total correlated sales for post {first_post_id}: ${total_sales:.2f}")

            # 6. Simulate Analytics
            self.analytics.track_foot_traffic_correlation(post_id=first_post_id)

        print("\nApp execution finished.")
