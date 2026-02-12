import pandas as pd
import json

# Path to your JSON file
json_file = "arxiv-metadata-oai-snapshot.json"

# Read JSON data
with open(json_file, "r", encoding="utf-8") as f:
    data = [json.loads(line) for line in f]

# Convert to DataFrame
df = pd.DataFrame(data)

# Select only the columns needed for your project
initial_df = df[['id', 'title', 'abstract', 'authors', 'categories']].copy()

# Save to CSV
initial_df.to_csv("initial_df.csv", index=False)
print("Saved initial_df.csv for the project")
