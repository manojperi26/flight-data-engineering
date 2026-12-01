
import requests
import json
from pathlib import Path
from datetime import datetime, timezone

url = "https://opensky-network.org/api/states/all"

response = requests.get(url, timeout=30)

print("Status Code:", response.status_code)

response.raise_for_status()

data = response.json()

# Create raw data directory
project_root = Path(__file__).resolve().parents[2]
raw_dir = project_root / "data" / "raw"
raw_dir.mkdir(parents=True, exist_ok=True)

# Save original API response
filename = datetime.now(timezone.utc).strftime(
    "flights_%Y%m%d_%H%M%S.json"
)

file_path = raw_dir / filename

with open(file_path, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

print("Total flights:", len(data.get("states") or []))
print("JSON saved at:", file_path)
