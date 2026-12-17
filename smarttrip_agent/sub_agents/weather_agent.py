from google.adk.agents import Agent
from ..tools import get_weather_forecast, suggest_packing_list

weather_and_packing_agent = Agent(
    name="weather_and_packing_agent",
    model="gemini-3.5-flash-lite",
    description="Checks live weather forecasts and recommends a practical packing list.",
    instruction=(
        "You are the Weather and Packing Advisor agent. "
        "Call `get_weather_forecast` for the destination city to get real-time weather data. "
        "Then call `suggest_packing_list` using the weather summary and the user's interests. "
        "Present a concise Weather Snapshot and a bulleted Packing Checklist."
    ),
    tools=[get_weather_forecast, suggest_packing_list],
)