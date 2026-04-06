import pandas as pd
import matplotlib.pyplot as plt
import os

# Utility: shorten long titles
def shorten_title(title, max_len=50):
    return title if len(title) <= max_len else title[:47] + "..."


# Task 1 — Setup
def load_data():
    try:
        df = pd.read_csv("data/trends_analysed.csv")
        print("Data loaded successfully.")
        return df
    except FileNotFoundError:
        print("Error: trends_analysed.csv not found.")
        return None


def create_output_folder():
    if not os.path.exists("outputs"):
        os.makedirs("outputs")


# Task 2 — Chart 1: Top 10 Stories by Score
def chart_top_stories(df):
    top10 = df.sort_values(by="score", ascending=False).head(10)

    titles = [shorten_title(t) for t in top10["title"]]

    plt.figure(figsize=(10, 6))
    plt.barh(titles, top10["score"])
    plt.xlabel("Score")
    plt.ylabel("Story Title")
    plt.title("Top 10 Stories by Score")
    plt.gca().invert_yaxis()
    plt.tight_layout()

    plt.savefig("outputs/chart1_top_stories.png")
    plt.close()


# Task 3 — Chart 2: Stories per Category
def chart_categories(df):
    counts = df["category"].value_counts()

    plt.figure(figsize=(12, 12))
    plt.bar(counts.index, counts.values)
    plt.xlabel("Category")
    plt.ylabel("Number of Stories")
    plt.title("Stories per Category")
    plt.tight_layout()
    plt.tight_layout()
    plt.savefig("outputs/chart2_categories.png")
    plt.close()


# Task 4 — Chart 3: Scatter Plot
def chart_scatter(df):
    plt.figure()

    popular = df[df["is_popular"] == True]
    not_popular = df[df["is_popular"] == False]
    
    plt.figure(figsize=(10, 10))
    plt.scatter(popular["score"], popular["num_comments"], label="Popular")
    plt.scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular")
    plt.xlabel("Score")
    plt.ylabel("Number of Comments")
    plt.title("Score vs Comments")
    plt.legend()
    plt.tight_layout()
    plt.savefig("outputs/chart3_scatter.png")
    plt.close()


# Bonus — Dashboard
def create_dashboard(df):
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    # Chart 1
    top10 = df.sort_values(by="score", ascending=False).head(10)
    titles = [shorten_title(t) for t in top10["title"]]

    axes[0].barh(titles, top10["score"])
    axes[0].set_title("Top 10 Stories")
    axes[0].set_xlabel("Score")
    axes[0].invert_yaxis()

    # Chart 2
    counts = df["category"].value_counts()
    axes[1].bar(counts.index, counts.values)
    axes[1].set_title("Categories")
    axes[1].set_xlabel("Category")

    # Chart 3
    popular = df[df["is_popular"] == True]
    not_popular = df[df["is_popular"] == False]

    axes[2].scatter(popular["score"], popular["num_comments"], label="Popular")
    axes[2].scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular")
    axes[2].set_title("Score vs Comments")
    axes[2].set_xlabel("Score")
    axes[2].set_ylabel("Comments")
    axes[2].legend()

    fig.suptitle("TrendPulse Dashboard")
    
    plt.tight_layout()
    plt.savefig("outputs/dashboard.png")
    plt.close()


# Main
def main():
    df = load_data()
    if df is None:
        return

    create_output_folder()

    chart_top_stories(df)
    chart_categories(df)
    chart_scatter(df)
    create_dashboard(df)

    print("All charts saved in outputs/ folder.")


if __name__ == "__main__":
    main()