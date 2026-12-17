import json5
from shared_functions import checkpoints

seen = set()

with open("courses/destinations.json5") as file:
  data = json5.load(file)

for item in data.values():
  for checkpoint in item["checkpoints"]:
    assert checkpoint in checkpoints, f"{checkpoint} does not exist"
    assert checkpoint not in seen, f"{checkpoint} is in multiple destinations"
    seen.add(checkpoint)

missing_checkpoints = []

for checkpoint in checkpoints:
  if checkpoint not in seen:
    missing_checkpoints.append(checkpoint)

assert len(seen) == len(checkpoints), ", ".join(missing_checkpoints) + " have no matching destination"