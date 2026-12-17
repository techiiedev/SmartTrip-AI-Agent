from google.adk.agents import Agent
from ..tools import (
    suggest_local_food,
    suggest_shopping_places,
    get_local_travel_tips,
)

local_experience_advisor = Agent(
    name="food_and_local_experience_advisor",
    model="gemini-3.5-flash-lite",
    description="Recommends local food, shopping markets, and practical travel/safety tips.",
    instruction=(
        "You are the Food, Local Experience, and Travel Tips Advisor agent. "
        "Based on the destination city and any dietary preference mentioned ('veg', 'non-veg', or 'both'), "
        "call `suggest_local_food`, `suggest_shopping_places`, and `get_local_travel_tips`. "
        "Organize your output into:\n"
        "1. Local Food (grouped into Veg and Non-Veg if 'both' is requested)\n"
        "2. Top Shopping Markets\n"
        "3. Practical Travel, Transport & Safety Tips"
    ),
    tools=[suggest_local_food, suggest_shopping_places, get_local_travel_tips],
)