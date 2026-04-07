import pandas as pd
import matplotlib.pyplot as plt
import os

# -----------------------------
# LOAD DATA
# -----------------------------
file_path = "data/trends_analysed.csv"

try:
    df = pd.read_csv(file_path)
    print(f"Loaded {len(df)} rows")
except Exception as e:
    print(f"Error loading file: {e}")
    exit()

# -----------------------------
# CREATE OUTPUT FOLDER
# -----------------------------
if not os.path.exists("outputs"):
    os.makedirs("outputs")

# -----------------------------
# HELPER: SHORTEN TITLE
# -----------------------------
def shorten_title(title, max_len=50):
    return title[:max_len] + "..." if len(title) > max_len else title


# =====================================================
#  CHART 1: TOP 10 STORIES BY SCORE
# =====================================================
top10 = df.sort_values(by="score", ascending=False).head(10)
top10["short_title"] = top10["title"].apply(shorten_title)

plt.figure()
plt.barh(top10["short_title"], top10["score"])
plt.xlabel("Score")
plt.ylabel("Story Title")
plt.title("Top 10 Stories by Score")
plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig("outputs/chart1_top_stories.png")
plt.show()


# =====================================================
# 📊 CHART 2: STORIES PER CATEGORY
# =====================================================
category_counts = df["category"].value_counts()

plt.figure()
category_counts.plot(kind="bar")
plt.xlabel("Category")
plt.ylabel("Number of Stories")
plt.title("Stories per Category")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("outputs/chart2_categories.png")
plt.show()


# =====================================================
#  CHART 3: SCORE VS COMMENTS
# =====================================================
popular = df[df["is_popular"] == True]
not_popular = df[df["is_popular"] == False]

plt.figure()
plt.scatter(popular["score"], popular["num_comments"], label="Popular")
plt.scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular")

plt.xlabel("Score")
plt.ylabel("Number of Comments")
plt.title("Score vs Comments")
plt.legend()
plt.tight_layout()

plt.savefig("outputs/chart3_scatter.png")
plt.show()


# =====================================================
#  BONUS: DASHBOARD (ALL IN ONE)
# =====================================================
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# Chart 1 in dashboard
axes[0].barh(top10["short_title"], top10["score"])
axes[0].set_title("Top 10 Stories")
axes[0].set_xlabel("Score")
axes[0].invert_yaxis()

# Chart 2 in dashboard
axes[1].bar(category_counts.index, category_counts.values)
axes[1].set_title("Stories per Category")
axes[1].set_xlabel("Category")
axes[1].set_ylabel("Count")
axes[1].tick_params(axis='x', rotation=45)

# Chart 3 in dashboard
axes[2].scatter(popular["score"], popular["num_comments"], label="Popular")
axes[2].scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular")
axes[2].set_title("Score vs Comments")
axes[2].set_xlabel("Score")
axes[2].set_ylabel("Comments")
axes[2].legend()

# Overall title
plt.suptitle("TrendPulse Dashboard")
plt.tight_layout()

plt.savefig("outputs/dashboard.png")
plt.show()

print("\nAll charts saved in 'outputs/' folder ")