# SmartTrip AI: Multi-Agent Travel Planning Assistant

**SmartTrip AI** is a modular, multi-agent travel planning application built with Python and the **Google Agent Development Kit (ADK)**. Instead of relying on a single monolithic prompt, it orchestrates **6 specialized AI agents**, **11 custom Python tools**, and **live public APIs** inside an explicit **Graph Workflow** featuring parallel execution, `JoinNode` synchronization, deterministic data aggregation, day-wise itinerary generation, and an automated quality-assurance review stage.

---

## Key Highlights

- **Explicit Graph Workflow (`Workflow` API):** True parallel fan-out (`max_concurrency=4`), barrier synchronization via `JoinNode`, Python function formatting node, and sequential downstream processing from `START` to `END`.
- **Live External APIs (Zero Extra API Keys Required):**
  - **Wikipedia Action & REST APIs** — real-time tourist attractions, landmark summaries, local food recommendations (with **Veg / Non-Veg / Both** filtering), and practical travel/safety tips.
  - **OpenStreetMap Nominatim API** — real-world shopping markets and bazaars with automatic Wikipedia fallback.
  - **Open-Meteo Geocoding & Forecast API** — live temperature, humidity, wind speed, and 3-day precipitation probability.
- **Deterministic Budget Engine:** Pure Python arithmetic for per-day, per-traveller, and category-wise expense breakdowns in INR (₹)—preventing LLM calculation errors.
- **Automated Quality Audit:** A dedicated `travel_review_agent` validates budget consistency, dietary preferences, pacing, and completeness before delivering the final travel plan.

---

## System Architecture & Workflow Graph

```text
START
  ├── budget_planner                    (2 tools)
  ├── food_and_local_experience_advisor (3 tools)
  ├── weather_and_packing_agent         (2 tools)
  └── destination_explorer              (2 tools)
        │
        ▼
   join_results        (JoinNode — waits for all 4 parallel branches)
        │
        ▼
   format_results      (Python function node — merges research outputs)
        │
        ▼
   itinerary_planner   (2 tools — builds day-wise schedule)
        │
        ▼
   travel_review_agent (Final QA, budget & pacing verification)
        │
        ▼
       END
```

### ADK Developer UI Execution Graph

![SmartTrip AI ADK Workflow Graph](docs/workflow_graph.png)

*(Save your exported ADK Developer UI graph screenshot at `docs/workflow_graph.png` to display it here.)*

---

## Agents & Tools Breakdown

| Agent / Node | Type | Tools Assigned | Responsibility |
| :--- | :--- | :--- | :--- |
| `destination_explorer` | Parallel Agent | `search_attractions(city)`<br>`get_place_details(place_name)` | Fetches popular attractions and detailed summaries via Wikipedia APIs. |
| `budget_planner` | Parallel Agent | `calculate_travel_budget(days, travellers, total_budget)`<br>`calculate_expense_breakdown(total_budget)` | Computes per-day/per-traveller allocations and category-wise expenses (Accommodation, Food, Transportation, Activities, Miscellaneous). |
| `food_and_local_experience_advisor` | Parallel Agent | `suggest_local_food(city, dietary_preference)`<br>`suggest_shopping_places(city)`<br>`get_local_travel_tips(city)` | Recommends local dishes (`veg`, `non-veg`, or `both`), real shopping markets via OpenStreetMap, and transport/safety tips. |
| `weather_and_packing_agent` | Parallel Agent | `get_weather_forecast(city)`<br>`suggest_packing_list(weather_summary, trip_interests)` | Fetches live weather via Open-Meteo and builds a tailored packing checklist. |
| `join_results` | `JoinNode` | — | Synchronizes all 4 parallel branches before proceeding. |
| `format_results` | Function Node | — | Combines all branch outputs into a unified research report. |
| `itinerary_planner` | Sequential Agent | `get_travel_duration(days)`<br>`create_daily_schedule(day, places)` | Organizes attractions, food, and markets into a balanced day-by-day itinerary. |
| `travel_review_agent` | Sequential Agent | — | Audits budget accuracy, completeness, dietary alignment, and daily pacing; appends final QA notes. |

---

## Project Structure

```text
AI_AGENTS/
├── docs/
│   └── workflow_graph.png          # Exported graph from ADK Developer UI
├── smarttrip_agent/
│   ├── __init__.py
│   ├── .env                        # Gemini API key (keep private / gitignored)
│   ├── agent.py                    # Exposes root_agent = smarttrip_workflow
│   ├── tools.py                    # All 11 custom Python & live API tools
│   ├── workflow.py                 # Graph Workflow definition (START -> END)
│   └── sub_agents/
│       ├── __init__.py
│       ├── destination_agent.py
│       ├── budget_agent.py
│       ├── local_experience_agent.py
│       ├── weather_agent.py
│       ├── itinerary_agent.py
│       └── review_agent.py
├── requirements.txt                # Python dependencies
├── .gitignore
└── README.md
```

---

## Prerequisites

- **Python:** Version `3.10` or higher (tested on Python `3.13`)
- **pip:** Latest Python package installer
- **Google Gemini API Key:** Free key from [Google AI Studio](https://aistudio.google.com/)
- **Internet Connection:** Required for Gemini LLM calls and live public APIs (Wikipedia, OpenStreetMap, Open-Meteo)

---

## Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/techiiedev/<your-repo-name>.git
cd AI_AGENTS
```

### 2. Create & Activate a Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
You can install packages directly via `pip`:
```bash
pip install --upgrade pip
pip install google-adk requests
```

*(Optional)* Create a `requirements.txt` file for reproducible installs:
```text
google-adk
requests
```
And install from it anytime using:
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file inside the `smarttrip_agent/` directory:
```env
GOOGLE_GENAI_USE_VERTEXAI=FALSE
GOOGLE_API_KEY=your_actual_gemini_api_key_here
```

### 5. Recommended `.gitignore`
Before pushing to GitHub, create a `.gitignore` file in the project root so secrets and virtual environments are never committed:
```gitignore
venv/
__pycache__/
*.pyc
.env
smarttrip_agent/.env
```

---

## Running the Application

Start the Google ADK Developer UI from the **parent directory** containing `smarttrip_agent/` (with your virtual environment activated):

```bash
adk web
```

1. Open the local URL shown in your terminal (default: `http://127.0.0.1:8000`).
2. Select **`smarttrip_agent`** from the top-left agent dropdown.
3. Submit a travel request in the chat panel.
4. Open the **Events / Traces / Graph** view to monitor live parallel execution across all agents from `START` to `END`.

---

## Sample Prompts

### Jaipur Heritage & Food Trip
> Plan a trip with the following requirements:
> - **Destination:** Jaipur
> - **Duration:** 3 Days
> - **Total Budget:** ₹15,000
> - **Number of Travellers:** 2
> - **Dietary Preference:** Veg
> - **Interests:** Historical Places, Food and Shopping

### Goa Beach & Adventure Trip
> Plan a trip with the following requirements:
> - **Destination:** Goa
> - **Duration:** 4 Days
> - **Total Budget:** ₹25,000
> - **Number of Travellers:** 3
> - **Dietary Preference:** Both (Veg & Non-Veg)
> - **Interests:** Beaches, Local Food and Adventure

---

## Tech Stack

- **Language:** Python 3.13
- **Multi-Agent Framework:** Google Agent Development Kit (`google-adk`)
- **LLM Model:** Gemini (`gemini-3.5-flash-lite`)
- **HTTP Client:** `requests`
- **External APIs:**
  - Wikipedia Action & REST APIs
  - OpenStreetMap Nominatim API
  - Open-Meteo Geocoding & Forecast API

---

## Future Enhancements

- Integrate real-time hotel and flight pricing APIs
- Export finalized itineraries directly to downloadable PDF or calendar (`.ics`) format
- Add persistent user preferences and multi-city route optimization
- Support interactive budget sliders and currency conversion

---

## Author

**Devesh Upadhyay**
- GitHub: [@techiiedev](https://github.com/techiiedev)