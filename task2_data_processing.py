import pandas as pd
import os

# -----------------------------
# FILE PATH
# -----------------------------
input_file = "data/trends_20240115.json"   # change date if needed
output_file = "data/trends_clean.csv"

# -----------------------------
# LOAD JSON
# -----------------------------
try:
    df = pd.read_json(input_file)
    print(f"Loaded {len(df)} stories from {input_file}")
except Exception as e:
    print(f"Error loading file: {e}")
    exit()

# -----------------------------
# REMOVE DUPLICATES
# -----------------------------
df = df.drop_duplicates(subset=["post_id"])
print(f"After removing duplicates: {len(df)}")

# -----------------------------
# REMOVE MISSING VALUES
# -----------------------------
df = df.dropna(subset=["post_id", "title", "score"])
print(f"After removing nulls: {len(df)}")

# -----------------------------
# FIX DATA TYPES
# -----------------------------
df["score"] = pd.to_numeric(df["score"], errors="coerce").fillna(0).astype(int)
df["num_comments"] = pd.to_numeric(df["num_comments"], errors="coerce").fillna(0).astype(int)

# -----------------------------
# REMOVE LOW QUALITY STORIES
# -----------------------------
df = df[df["score"] >= 5]
print(f"After removing low scores: {len(df)}")

# -----------------------------
# CLEAN TEXT (TITLE)
# -----------------------------
df["title"] = df["title"].astype(str).str.strip()

# -----------------------------
# SAVE CLEANED DATA
# -----------------------------
if not os.path.exists("data"):
    os.makedirs("data")

df.to_csv(output_file, index=False)

print(f"\n Saved {len(df)} rows to {output_file}")

# -----------------------------
# SUMMARY: STORIES PER CATEGORY
# -----------------------------
print("\n Stories per category:")
print(df["category"].value_counts())