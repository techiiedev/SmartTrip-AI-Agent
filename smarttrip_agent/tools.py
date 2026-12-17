import re
import requests

HEADERS = {"User-Agent": "SmartTripAI-StudentProject/1.0"}

def _clean_html(text: str) -> str:
    """Removes Wikipedia HTML highlight tags like <span class='searchmatch'>."""
    return re.sub(r"<[^>]+>", "", text)

def search_attractions(city: str) -> dict:
    """Fetches real tourist attractions in the given city using Wikipedia Geo/Search API."""
    url = "https://en.wikipedia.org/w/api.php"
    params = {
        "action": "query",
        "list": "search",
        "srsearch": f"tourist attractions monuments in {city}",
        "format": "json",
        "srlimit": 6,
    }

    try:
        resp = requests.get(url, params=params, headers=HEADERS, timeout=10).json
        results = [item['title'] for item in resp.get("query", {}).get("search",[])]
        return{
            "city": city,
            "source": "Wikipedia Live API",
            "attractions": results
        }
    except Exception as e:
        return {
            "city": city,
            "error": str(e),
            "attractions": []
        }


def get_place_details(place_name: str) -> dict:
    """Fetches a real summary description of a tourist attraction from Wikipedia REST API."""
    
    formatted_title = place_name.strip().replace(" ", "_")
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{formatted_title}"
    try:
        resp = requests.get(url, headers=HEADERS, timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            return{
                "place_name": data.get("title", place_name),
                "description": data.get("extract", "No description available."),
                "source": "Wikipedia REST API",
            }
        #Fallback search if exact title didn't match
        search_url = "https://en.wikipedia.org/w/api.php"
        s_resp = requests.get(
            search_url,
            params={
                "action": "query",
                "list": "search",
                "srsearch": place_name,
                "format": "json",
                "srlimit": 1,
            },
            headers=HEADERS,
            timeout=10,
        ).json()
        snippet = s_resp["query"]["search"][0]["snippet"]
        return{
            "place_name": place_name,
            "description": snippet,
            "source": "Wikipedia Search"
        }
    except Exception as e:
        return{
            "place_name": place_name,
            "description": f"Could not fetch details: {e}"
        }

def calculate_expense_breakdown(total_budget: float) -> dict:
    """Divides the budget into accommodation, food, transportation, activities, and miscellaneous expenses."""
    accommodation = round(total_budget * (5 / 15), 2)
    food = round(total_budget * (3 / 15), 2)
    transportation = round(total_budget * (3 / 15), 2)
    activities = round(total_budget * (2 / 15), 2)
    miscellaneous = round(total_budget - (accommodation + food + transportation + activities), 2)
    return {
        "Accommodation": accommodation,
        "Food": food,
        "Transportation": transportation,
        "Activities": activities,
        "Miscellaneous": miscellaneous,
        "Total": total_budget,
    }

def get_travel_duration(days: int) -> dict:
    """Returns the number of days available for the trip."""
    return {
        "days": days,
        "planning_note": f"Organize sightseeing, food, and shopping evenly across {days} full days.",
    }

def create_daily_schedule(day: int, places: list[str]) -> dict:
    """Organizes selected places into a daily travel schedule."""
    return {
        "day": day,
        "scheduled_activities": places,
        "structure": f"Day {day}: Morning sightseeing, afternoon local cuisine, evening sightseeing/market visit.",
    }


def suggest_local_food(city: str, dietary_preference: str = "both") -> dict:
    """Fetches real local dishes and food recommendations for a city via Wikipedia API.

    Args:
        city: Name of the destination city (e.g., 'Jaipur', 'Goa').
        dietary_preference: Filter for food type — 'veg', 'non-veg', or 'both'.
    """
    pref = dietary_preference.strip().lower()
    if pref in ("veg", "vegetarian"):
        query = f"famous traditional vegetarian dishes food cuisine of {city}"
    elif pref in ("non-veg", "nonveg", "non vegetarian"):
        query = f"famous traditional non-vegetarian meat seafood dishes cuisine of {city}"
    else:
        query = f"famous traditional veg and non-veg food dishes cuisine of {city}"
        pref = "both"

    url = "https://en.wikipedia.org/w/api.php"
    params = {
        "action": "query",
        "list": "search",
        "srsearch": query,
        "format": "json",
        "srlimit": 6,
    }
    try:
        resp = requests.get(url, params=params, headers=HEADERS, timeout=10).json()
        dishes = [
            f"{item['title']}: {_clean_html(item['snippet'])}"
            for item in resp.get("query", {}).get("search", [])
        ]
        return {
            "city": city,
            "dietary_preference": pref,
            "source": "Wikipedia Live API",
            "local_food": dishes,
        }
    except Exception as e:
        return {
            "city": city,
            "dietary_preference": pref,
            "error": str(e),
            "local_food": [],
        }


def suggest_shopping_places(city: str) -> dict:
    """Fetches real shopping markets and bazaars in a city using OpenStreetMap Nominatim API with Wikipedia fallback."""
    url = "https://nominatim.openstreetmap.org/search"
    params = {
        "q": f"market bazaar in {city}",
        "format": "json",
        "limit": 6,
    }
    try:
        resp = requests.get(url, params=params, headers=HEADERS, timeout=10).json()
        markets = [item.get("display_name") for item in resp if item.get("display_name")]

        # Fallback to Wikipedia if OpenStreetMap returns no results
        if not markets:
            wiki_resp = requests.get(
                "https://en.wikipedia.org/w/api.php",
                params={
                    "action": "query",
                    "list": "search",
                    "srsearch": f"famous shopping markets bazaars in {city}",
                    "format": "json",
                    "srlimit": 5,
                },
                headers=HEADERS,
                timeout=10,
            ).json()
            markets = [
                f"{item['title']}: {_clean_html(item['snippet'])}"
                for item in wiki_resp.get("query", {}).get("search", [])
            ]
            source = "Wikipedia Live API (fallback)"
        else:
            source = "OpenStreetMap Nominatim API"

        return {"city": city, "source": source, "shopping_places": markets}
    except Exception as e:
        return {"city": city, "error": str(e), "shopping_places": []}

def calculate_travel_budget(days: int, travellers: int, total_budget: float) -> dict:
    """Calculates the available travel budget per day and per traveller in INR.

    Args:
        days: Total number of days for the trip (must be at least 1).
        travellers: Total number of people travelling (must be at least 1).
        total_budget: Overall trip budget in Indian Rupees (INR).
    """
    safe_days = max(days, 1)
    safe_travellers = max(travellers, 1)
    safe_budget = max(total_budget, 0.0)

    per_day = round(safe_budget / safe_days, 2)
    per_traveller = round(safe_budget / safe_travellers, 2)
    per_traveller_per_day = round(safe_budget / (safe_days * safe_travellers), 2)

    return {
        "total_budget_inr": round(safe_budget, 2),
        "days": safe_days,
        "travellers": safe_travellers,
        "budget_per_day_inr": per_day,
        "budget_per_traveller_inr": per_traveller,
        "budget_per_traveller_per_day_inr": per_traveller_per_day,
    }

def get_weather_forecast(city: str) -> dict:
    """Fetches current real-time weather for a city using the free Open-Meteo API (no API key needed)."""
    try:
        # Step 1: Convert city name to latitude & longitude
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_resp = requests.get(
            geo_url, params={"name": city, "count": 1}, headers=HEADERS, timeout=10
        ).json()
        results = geo_resp.get("results")
        if not results:
            return {"city": city, "error": "City coordinates not found."}

        lat = results[0]["latitude"]
        lon = results[0]["longitude"]

        # Step 2: Fetch live weather forecast
        weather_url = "https://api.open-meteo.com/v1/forecast"
        w_resp = requests.get(
            weather_url,
            params={
                "latitude": lat,
                "longitude": lon,
                "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
                "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max",
                "forecast_days": 3,
                "timezone": "auto",
            },
            headers=HEADERS,
            timeout=10,
        ).json()

        current = w_resp.get("current", {})
        daily = w_resp.get("daily", {})
        return {
            "city": city,
            "source": "Open-Meteo Live API",
            "current_temp_c": current.get("temperature_2m"),
            "humidity_percent": current.get("relative_humidity_2m"),
            "wind_speed_kmh": current.get("wind_speed_10m"),
            "next_3_days_max_c": daily.get("temperature_2m_max"),
            "next_3_days_min_c": daily.get("temperature_2m_min"),
            "rain_probability_percent": daily.get("precipitation_probability_max"),
        }
    except Exception as e:
        return {"city": city, "error": str(e)}


def suggest_packing_list(weather_summary: str, trip_interests: str) -> dict:
    """Returns structured packing categories based on weather and user trip interests."""
    return {
        "weather_context": weather_summary,
        "interests": trip_interests,
        "note": "Use the live temperature, rain chance, and activities to recommend specific clothing, footwear, and essentials.",
    }

def get_local_travel_tips(city: str) -> dict:
    """Fetches practical local travel tips, transport options, etiquette, and safety advice for a city."""
    url = "https://en.wikipedia.org/w/api.php"
    params = {
        "action": "query",
        "list": "search",
        "srsearch": f"{city} tourism transport safety local customs",
        "format": "json",
        "srlimit": 4,
    }
    try:
        resp = requests.get(url, params=params, headers=HEADERS, timeout=10).json()
        tips = [
            f"{item['title']}: {_clean_html(item['snippet'])}"
            for item in resp.get("query", {}).get("search", [])
        ]
        return {
            "city": city,
            "source": "Wikipedia Live API",
            "context_snippets": tips,
            "checklist_to_cover": [
                "Best local transport (metro, auto, cab apps, rentals)",
                "Safety & scam awareness tips",
                "Local dress code & cultural etiquette",
                "Key emergency numbers (112 general, 100 police, 108 ambulance in India)",
            ],
        }
    except Exception as e:
        return {"city": city, "error": str(e), "context_snippets": []}
