import pandas as pd
import numpy as np

# Task 1 — Load and Explore
def load_and_explore():
    try:
        df = pd.read_csv("data/trends_clean.csv")

        print(f"Loaded data: {df.shape}\n")

        print("First 5 rows:")
        print(df.head(), "\n")

        avg_score = df["score"].mean()
        avg_comments = df["num_comments"].mean()

        print(f"Average score   : {avg_score:,.2f}")
        print(f"Average comments: {avg_comments:,.2f}\n")

        return df

    except FileNotFoundError:
        print("Error: data/trends_clean.csv not found")
        return None


# Task 2 — NumPy Analysis
def numpy_analysis(df):
    print("--- NumPy Stats ---")

    scores = df["score"].to_numpy()
    comments = df["num_comments"].to_numpy()

    mean_score = np.mean(scores)
    median_score = np.median(scores)
    std_score = np.std(scores)

    max_score = np.max(scores)
    min_score = np.min(scores)

    print(f"Mean score   : {mean_score:,.2f}")
    print(f"Median score : {median_score:,.2f}")
    print(f"Std deviation: {std_score:,.2f}")
    print(f"Max score    : {max_score:,}")
    print(f"Min score    : {min_score}\n")

    # Category with most stories
    category_counts = df["category"].value_counts()
    top_category = category_counts.idxmax()
    top_count = category_counts.max()

    print(f"Most stories in: {top_category} ({top_count} stories)\n")

    # Most commented story
    max_comments_idx = np.argmax(comments)
    most_commented = df.iloc[max_comments_idx]

    print(f'Most commented story: "{most_commented["title"]}" — {most_commented["num_comments"]:,} comments\n')


# Task 3 — Add New Columns
def add_columns(df):
    avg_score = df["score"].mean()

    # Engagement formula
    df["engagement"] = df["num_comments"] / (df["score"] + 1)

    # Popular flag
    df["is_popular"] = df["score"] > avg_score

    return df


# Task 4 — Save Result
def save_data(df):
    output_path = "data/trends_analysed.csv"
    df.to_csv(output_path, index=False)
    print(f"Saved to {output_path}")


# Main execution
def main():
    df = load_and_explore()

    if df is None:
        return

    numpy_analysis(df)

    df = add_columns(df)

    save_data(df)


if __name__ == "__main__":
    main()