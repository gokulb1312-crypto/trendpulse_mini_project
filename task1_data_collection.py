import requests
import time
import json
import os
from datetime import datetime

stories_url = 'https://hacker-news.firebaseio.com/v0/topstories.json'
item_url = 'https://hacker-news.firebaseio.com/v0/item/{id}.json'
headers = {"User-Agent": "TrendPulse/1.0"}

categories = {
    "technology": ["AI", "software", "tech", "code", "computer", "data", "cloud", "API", "GPU", "LLM"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["NFL", "NBA", "FIFA", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

MAX_PER_CATEGORY = 25
MAX_IDS = 500


# Step 1: Fetch top story IDs
def fetch_top_stories():
    try:
        response = requests.get(stories_url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.json()[:MAX_IDS]
    except requests.exceptions.RequestException as e:
        print(f"Error fetching top stories: {e}")
        return []


# Step 2: Fetch story details
def fetch_story_details(story_id):
    try:
        response = requests.get(item_url.format(id=story_id), headers=headers, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching story {story_id}: {e}")
        return None


# Step 3: Categorize story
def categorize_story(title):
    if not title:
        return None

    title_lower = title.lower()

    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in title_lower:
                return category

    return None


# Step 4: Collect and categorize data
def collect_data():
    top_stories = fetch_top_stories()
    categorized_data = {cat: [] for cat in categories}

    for story_id in top_stories:
        story = fetch_story_details(story_id)

        if not story or "title" not in story:
            continue

        category = categorize_story(story["title"])

        if category and len(categorized_data[category]) < MAX_PER_CATEGORY:
            categorized_data[category].append(story)

        # Stop early if all categories filled
        if all(len(v) >= MAX_PER_CATEGORY for v in categorized_data.values()):
            break

        time.sleep(2)

    return categorized_data


# Step 5: Extract required fields
def extract_fields(categorized_data):
    extracted_data = []
    collected_at = datetime.now().isoformat()

    for category, stories in categorized_data.items():
        for story in stories:
            extracted_data.append({
                "post_id": story.get("id"),
                "title": story.get("title"),
                "category": category,
                "score": story.get("score", 0),
                "num_comments": story.get("descendants", 0),
                "author": story.get("by", "unknown"),
                "collected_at": collected_at
            })

    return extracted_data


# Step 6: Save to JSON
def save_to_json(data):
    if not os.path.exists("data"):
        os.makedirs("data")

    filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    return filename


# Main function
def main():
    print("Fetching and processing HackerNews stories...")

    categorized = collect_data()
    extracted = extract_fields(categorized)

    if not extracted:
        print("No stories collected.")
        return

    filepath = save_to_json(extracted)

    print(f"Collected {len(extracted)} stories. Saved to {filepath}")


if __name__ == "__main__":
    main()