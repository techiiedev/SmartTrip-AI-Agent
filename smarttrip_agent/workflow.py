from google.adk import Workflow
from google.adk.workflow import START, JoinNode

from .sub_agents import (
    destination_explorer,
    budget_planner,
    local_experience_advisor,
    weather_and_packing_agent,
    itinerary_planner,
    travel_review_agent,
)

join_results = JoinNode(name="join_results")


def format_results(node_input: dict) -> str:
    """Combines outputs received from all parallel agents at the JoinNode."""
    attractions = node_input.get(destination_explorer.name, "No attractions found.")
    budget = node_input.get(budget_planner.name, "No budget summary available.")
    local_exp = node_input.get(
        local_experience_advisor.name, "No local food, shopping, or tips available."
    )
    weather = node_input.get(
        weather_and_packing_agent.name, "No weather or packing info available."
    )

    return f"""
    SMARTTRIP AI - COMBINED RESEARCH REPORT
    =======================================

    1. ATTRACTIONS & SIGHTSEEING
    {attractions}

    2. BUDGET BREAKDOWN
    {budget}

    3. LOCAL FOOD, SHOPPING & TRAVEL TIPS
    {local_exp}

    4. WEATHER & PACKING CHECKLIST
    {weather}

    =======================================
    Use all sections above to build a balanced day-wise travel itinerary
    and final trip summary.
    """


smarttrip_workflow = Workflow(
    name="smarttrip_workflow",
    edges=[
        (
            START,
            (
                destination_explorer,
                budget_planner,
                local_experience_advisor,
                weather_and_packing_agent,
            ),
            join_results,
            format_results,
            itinerary_planner,
            travel_review_agent,
        )
    ],
    max_concurrency=4,
)