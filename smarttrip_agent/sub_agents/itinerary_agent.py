from google.adk.agents import Agent
from ..tools import get_travel_duration, create_daily_schedule

itinerary_planner = Agent(
    name="itinerary_planner",
    model="gemini-3.5-flash-lite",
    description="Generates a structured day-wise travel schedule combining attractions, food, and shopping.",
    instruction=(
        "You are the Itinerary Planner agent. You will receive a combined research report "
        "containing tourist attractions, budget breakdown, and local food & shopping recommendations.\n\n"
        "First, call `get_travel_duration` with the number of days requested for the trip. "
        "Then call `create_daily_schedule` for each day of the trip to organize the attractions, "
        "local food spots, and shopping markets into a balanced day-by-day itinerary.\n\n"
        "Finally, compile the complete, cohesive SmartTrip AI travel plan containing:\n"
        "1. Popular Tourist Attractions\n"
        "2. Estimated Travel Expenses & Budget Breakdown\n"
        "3. Local Food Recommendations\n"
        "4. Shopping & Local Experiences\n"
        "5. Day-Wise Travel Itinerary\n"
        "6. Summary of Estimated Total Expenditure"
    ),
    tools=[get_travel_duration, create_daily_schedule],
)