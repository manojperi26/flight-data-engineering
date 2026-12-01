
import json
from pathlib import Path
from collections import Counter

project_root = Path(__file__).resolve().parents[2]

file_path = project_root / "data" / "cleaned" / "cleaned_flights.json"

with open(file_path, "r", encoding="utf-8") as file:
    flights = json.load(file)

print("Total flights:", len(flights))

# Check missing values
print("\nMissing values:")

for field in flights[0].keys():
    missing = sum(
        1 for flight in flights
        if flight[field] is None
    )
    print(field, ":", missing)

# Check duplicate aircraft IDs
icao_ids = [flight["icao24"] for flight in flights]
duplicates = sum(
    count - 1 for count in Counter(icao_ids).values()
    if count > 1
)

print("\nDuplicate records:", duplicates)

# Check invalid coordinates
invalid_latitude = sum(
    1 for flight in flights
    if flight["latitude"] is not None
    and not -90 <= flight["latitude"] <= 90
)

invalid_longitude = sum(
    1 for flight in flights
    if flight["longitude"] is not None
    and not -180 <= flight["longitude"] <= 180
)

print("Invalid latitudes:", invalid_latitude)
print("Invalid longitudes:", invalid_longitude)
