from google.adk.agents import Agent
from ..tools import search_attractions, get_place_details

destination_explorer = Agent(
    name="destination_explorer",
    model="gemini-3.5-flash-lite",
    description="Identifies popular tourist attractions and provides descriptions based on user interests.",
    instruction=(
        "You are the Destination Explorer agent. Based on the user's destination and interests, "
        "call `search_attractions` for the city and then call `get_place_details` for the top attractions. "
        "Present a clear list of recommended attractions with brief, engaging descriptions tailored to the user's interests."
    ),
    tools=[search_attractions, get_place_details],
    output_key="destination_recommendations",
)