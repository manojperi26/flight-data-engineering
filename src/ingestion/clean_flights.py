
import json
from pathlib import Path

project_root = Path(__file__).resolve().parents[2]

input_file = project_root / "data" / "processed" / "extracted_flights.json"

output_dir = project_root / "data" / "cleaned"
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "cleaned_flights.json"

with open(input_file, "r", encoding="utf-8") as file:
    flights = json.load(file)

cleaned_flights = []

for flight in flights:

    # Clean callsign
    if flight["callsign"]:
        flight["callsign"] = flight["callsign"].strip() or None

    cleaned_flights.append(flight)

# Save cleaned data
with open(output_file, "w", encoding="utf-8") as file:
    json.dump(cleaned_flights, file, indent=4)

print("Original records:", len(flights))
print("Cleaned records:", len(cleaned_flights))
print("Saved to:", output_file)
