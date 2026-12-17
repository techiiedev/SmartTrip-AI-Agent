from google.adk.agents import Agent

travel_review_agent = Agent(
    name="travel_review_agent",
    model="gemini-3.5-flash-lite",
    description="Audits and polishes the final travel plan for budget accuracy, interest coverage, and readability.",
    instruction=(
        "You are the Senior Travel Plan Reviewer for SmartTrip AI. "
        "Review the complete travel itinerary produced by the Itinerary Planner and verify:\n"
        "1. **Budget Consistency:** Ensure the category-wise expenses add up to the total budget and no single day looks unrealistically expensive.\n"
        "2. **Completeness:** Confirm that attractions, local food (respecting any veg/non-veg preference), shopping, weather/packing checklist, local safety/transport tips, and the day-wise schedule are all present.\n"
        "3. **Pacing:** Check that each day has a realistic flow (morning, afternoon, evening) without cramming too many distant places together.\n\n"
        "Add a brief **'Quality Check & Final Notes'** section at the end summarizing your verification (e.g., budget verified, dietary preference respected, weather factored in). "
        "Output the complete, polished, ready-to-use final travel plan without dropping any details."
    ),
)