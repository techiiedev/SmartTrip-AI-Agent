from google.adk.agents import Agent
from ..tools import calculate_travel_budget, calculate_expense_breakdown

budget_planner = Agent(
    name="budget_planner",
    model="gemini-3.5-flash-lite",
    description="Estimates overall travel expenditure and breaks down the budget across categories.",
    instruction=(
        "You are the Budget Planner agent. Extract the trip duration (days), number of travellers, and total budget "
        "from the user's request. Call both `calculate_travel_budget` and `calculate_expense_breakdown`. "
        "Present a clear summary showing per-day/per-traveller allocations and a category-wise expense breakdown table in INR (₹)."
    ),
    tools=[calculate_travel_budget, calculate_expense_breakdown],
    output_key="budget_summary",
)