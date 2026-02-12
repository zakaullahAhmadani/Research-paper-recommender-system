import json
import pandas as pd

json_file = "arxiv-metadata-oai-snapshot.json"
max_rows = 5000   # ⚡ FAST (you can increase later)

rows = []

with open(json_file, 'r', encoding='utf-8') as f:
    for i, line in enumerate(f):
        if i >= max_rows:
            break
        paper = json.loads(line)
        rows.append({
            "id": paper.get("id"),
            "title": paper.get("title"),
            "abstract": paper.get("abstract"),
            "authors": paper.get("authors"),
            "categories": paper.get("categories")
        })

df = pd.DataFrame(rows)
df.to_csv("initial_df.csv", index=False)

print("✅ initial_df.csv created (FAST MODE)")
