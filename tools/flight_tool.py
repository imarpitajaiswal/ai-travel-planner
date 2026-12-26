import os
import re
import requests

def search_flights(query):
    """Retrieve current flight-status records, not bookable fares."""
    route = re.search(r"\b([A-Za-z]{3})\s*(?:to|->|→)\s*([A-Za-z]{3})\b", query)
    key = os.getenv("AVIATIONSTACK_API_KEY")
    if not route:
        return "No flight lookup performed. Include a route using airport codes, e.g. DEL to BOM."
    if not key:
        return "Flight-status provider is not configured. No live flight information is available."
    try:
        response = requests.get("https://api.aviationstack.com/v1/flights", params={
            "access_key":key, "dep_iata":route[1].upper(), "arr_iata":route[2].upper(), "limit":5
        }, timeout=15)
        response.raise_for_status()
        payload = response.json()
        if "error" in payload or not isinstance(payload.get("data"), list):
            return "Flight-status provider did not return usable data."
        records = []
        for f in payload["data"][:5]:
            airline = (f.get("airline") or {}).get("name","Unknown")
            departure = (f.get("departure") or {}).get("airport","Unknown")
            arrival = (f.get("arrival") or {}).get("airport","Unknown")
            records.append(f"Airline: {airline}; Departure: {departure}; Arrival: {arrival}; Status: {f.get('flight_status','Unknown')}")
        return ("Current flight status only; fares and booking availability are not verified.\n" + "\n".join(records)) if records else "No matching flight-status records returned."
    except (requests.RequestException, ValueError):
        return "Flight-status lookup failed. Do not treat estimates as live availability."
