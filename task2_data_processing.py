import pandas as pd
import os

# File paths
Input_file = "data/trends_20260406.json"
Output_file = "data/trends_clean.csv"


def load_data(file_path):
    """Load JSON file into DataFrame"""
    try:
        df = pd.read_json(file_path)
        print(f"Loaded {len(df)} stories from {file_path}")
        return df
    except Exception as e:
        print(f"Error loading file: {e}")
        return pd.DataFrame()


def clean_data(df):
    """Perform all cleaning steps"""
    
    # --- Remove duplicates ---
    before = len(df)
    df = df.drop_duplicates(subset="post_id")
    print(f"After removing duplicates: {len(df)}")

    # --- Remove missing values ---
    df = df.dropna(subset=["post_id", "title", "score"])
    print(f"After removing nulls: {len(df)}")

    # --- Fix data types ---
    df["score"] = df["score"].astype(int)
    
    # num_comments may have missing values → fill with 0 before casting
    if "num_comments" in df.columns:
        df["num_comments"] = df["num_comments"].fillna(0).astype(int)

    # --- Remove low-quality stories ---
    df = df[df["score"] >= 5]
    print(f"After removing low scores: {len(df)}")

    # --- Clean text (strip whitespace) ---
    df["title"] = df["title"].str.strip()

    return df


def save_data(df, file_path):
    """Save cleaned DataFrame to CSV"""
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        df.to_csv(file_path, index=False)
        print(f"\nSaved {len(df)} rows to {file_path}")
    except Exception as e:
        print(f"Error saving file: {e}")


def print_summary(df):
    """Print stories per category"""
    print("\nStories per category:")
    if "category" in df.columns:
        print(df["category"].value_counts())
    else:
        print("No category column found.")


def main():
    df = load_data(Input_file)

    if df.empty:
        print("No data to process.")
        return

    df_clean = clean_data(df)

    save_data(df_clean, Output_file)

    print_summary(df_clean)


# Entry point
if __name__ == "__main__":
    main()