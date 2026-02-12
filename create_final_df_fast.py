import pandas as pd

# Load initial dataframe
df = pd.read_csv("initial_df.csv")

# Fill missing values
df = df.fillna("")

# Create final_text column (IMPORTANT)
df["final_text"] = (
    df["title"] + " " +
    df["abstract"] + " " +
    df["authors"] + " " +
    df["categories"]
)

# Save final dataframe
df.to_csv("final_df.csv", index=False)

print("✅ final_df.csv created with final_text column")
