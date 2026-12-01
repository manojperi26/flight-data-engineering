
import json
from pathlib import Path

project_root = Path(__file__).resolve().parents[2]

raw_dir = project_root / "data" / "raw"
processed_dir = project_root / "data" / "processed"

processed_dir.mkdir(parents=True, exist_ok=True)

json_files = sorted(raw_dir.glob("*.json"))
latest_file = json_files[-1]

with open(latest_file, "r", encoding="utf-8") as file:
    data = json.load(file)

flights = data.get("states") or []

extracted_flights = []

for flight in flights:
    record = {
        "icao24": flight[0],
        "callsign": flight[1].strip() if flight[1] else None,
        "origin_country": flight[2],
        "longitude": flight[5],
        "latitude": flight[6],
        "altitude": flight[7],
        "on_ground": flight[8],
        "velocity": flight[9],
        "heading": flight[10]
    }

    extracted_flights.append(record)

output_file = processed_dir / "extracted_flights.json"

with open(output_file, "w", encoding="utf-8") as file:
    json.dump(extracted_flights, file, indent=4)

print("Total extracted flights:", len(extracted_flights))
print("Saved to:", output_file)
