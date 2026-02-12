import pandas as pd
import json

# Path to your JSON dataset
json_file = "arxiv-metadata-oai-snapshot.json"

# Open JSON file and read lines
data = []
with open(json_file, 'r', encoding='utf-8') as f:
    for line in f:
        paper = json.loads(line)
        data.append(paper)

# Create DataFrame
df = pd.DataFrame(data)

# Select relevant columns for the project
initial_df = df[['id', 'title', 'abstract', 'authors', 'categories']].copy()

# Save to CSV
initial_df.to_csv("initial_df.csv", index=False)
print("Saved initial_df.csv for the project")
