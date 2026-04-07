import pandas as pd
import numpy as np
import os

# -----------------------------
# LOAD DATA
# -----------------------------
file_path = "data/trends_clean.csv"

try:
    df = pd.read_csv(file_path)
    print(f"Loaded data: {df.shape}")
except Exception as e:
    print(f"Error loading file: {e}")
    exit()

# -----------------------------
# EXPLORE DATA
# -----------------------------
print("\n First 5 rows:")
print(df.head())

# Average score & comments
avg_score = df["score"].mean()
avg_comments = df["num_comments"].mean()

print(f"\n Average score   : {avg_score:,.0f}")
print(f"Average comments: {avg_comments:,.0f}")

# -----------------------------
# NUMPY ANALYSIS
# -----------------------------
scores = df["score"].values
comments = df["num_comments"].values

print("\n--- NumPy Stats ---")

print(f"Mean score   : {np.mean(scores):,.0f}")
print(f"Median score : {np.median(scores):,.0f}")
print(f"Std deviation: {np.std(scores):,.0f}")

print(f"Max score    : {np.max(scores):,}")
print(f"Min score    : {np.min(scores):,}")

# -----------------------------
# CATEGORY WITH MOST STORIES
# -----------------------------
category_counts = df["category"].value_counts()
top_category = category_counts.idxmax()
top_count = category_counts.max()

print(f"\n Most stories in: {top_category} ({top_count} stories)")

# -----------------------------
# MOST COMMENTED STORY
# -----------------------------
max_comments_idx = np.argmax(comments)
top_story = df.iloc[max_comments_idx]

print(f"\nMost commented story:")
print(f"\"{top_story['title']}\" — {top_story['num_comments']:,} comments")

# -----------------------------
# ADD NEW COLUMNS
# -----------------------------

# Engagement = comments per score
df["engagement"] = df["num_comments"] / (df["score"] + 1)

# Popular flag
df["is_popular"] = df["score"] > avg_score

# -----------------------------
# SAVE RESULT
# -----------------------------
output_file = "data/trends_analysed.csv"

if not os.path.exists("data"):
    os.makedirs("data")

df.to_csv(output_file, index=False)

print(f"\nSaved to {output_file}")