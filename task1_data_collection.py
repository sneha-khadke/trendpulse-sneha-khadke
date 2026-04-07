import requests
import time
import os
import json
from datetime import datetime

# -----------------------------
# CONFIG
# -----------------------------
BASE_URL = "https://hacker-news.firebaseio.com/v0"
HEADERS = {"User-Agent": "TrendPulse/1.0"}

# Categories with keywords
CATEGORIES = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

MAX_PER_CATEGORY = 25


# -----------------------------
# FETCH TOP STORY IDS
# -----------------------------
def fetch_top_story_ids(limit=500):
    try:
        response = requests.get(f"{BASE_URL}/topstories.json", headers=HEADERS)
        response.raise_for_status()
        return response.json()[:limit]
    except Exception as e:
        print(f"Error fetching top stories: {e}")
        return []


# -----------------------------
# FETCH STORY DETAILS
# -----------------------------
def fetch_story(story_id):
    try:
        url = f"{BASE_URL}/item/{story_id}.json"
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Failed to fetch story {story_id}: {e}")
        return None


# -----------------------------
# CATEGORY ASSIGNMENT
# -----------------------------
def categorize(title):
    title_lower = title.lower()

    for category, keywords in CATEGORIES.items():
        for keyword in keywords:
            if keyword in title_lower:
                return category

    return None  # skip if no match


# -----------------------------
# MAIN SCRIPT
# -----------------------------
def main():
    print("Fetching top stories...")
    story_ids = fetch_top_story_ids()

    collected_data = []
    category_count = {cat: 0 for cat in CATEGORIES}

    for category in CATEGORIES:
        print(f"\nProcessing category: {category}")

        for story_id in story_ids:
            if category_count[category] >= MAX_PER_CATEGORY:
                break

            story = fetch_story(story_id)

            if not story or "title" not in story:
                continue

            assigned_category = categorize(story["title"])

            if assigned_category == category:
                data = {
                    "post_id": story.get("id"),
                    "title": story.get("title"),
                    "category": category,
                    "score": story.get("score", 0),
                    "num_comments": story.get("descendants", 0),
                    "author": story.get("by", "unknown"),
                    "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }

                collected_data.append(data)
                category_count[category] += 1

        # Sleep AFTER finishing each category
        time.sleep(2)

    # -----------------------------
    # SAVE TO FILE
    # -----------------------------
    if not os.path.exists("data"):
        os.makedirs("data")

    filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(collected_data, f, indent=4)

    print(f"\n Collected {len(collected_data)} stories.")
    print(f"Saved to {filename}")


# -----------------------------
# RUN SCRIPT
# -----------------------------
if __name__ == "__main__":
    main()