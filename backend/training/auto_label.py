import pandas as pd
import os

RAW_PATH = "data/raw/"
OUTPUT_PATH = "data/processed/"

def label_code(code):
    """
    Simple labeling logic (you can improve later)
    """
    if isinstance(code, str):
        if "for" in code or "while" in code or "def" in code:
            return 1   # good code
    return 0   # bad code


def auto_label():
    print("🔄 Loading raw dataset...")

    train_df = pd.read_csv(RAW_PATH + "ProblemSolutionPythonV3_TRAIN.csv")
    test_df = pd.read_csv(RAW_PATH + "ProblemSolutionPythonV3_TEST.csv")

    print("📊 Train:", train_df.shape)
    print("📊 Test:", test_df.shape)

    # Rename column
    train_df = train_df.rename(columns={"Python Code": "code"})
    test_df = test_df.rename(columns={"Python Code": "code"})

    # Keep only code
    train_df = train_df[["code"]]
    test_df = test_df[["code"]]

    # Apply labeling
    print("🏷️ Labeling data...")
    train_df["label"] = train_df["code"].apply(label_code)
    test_df["label"] = test_df["code"].apply(label_code)

    os.makedirs(OUTPUT_PATH, exist_ok=True)

    train_df.to_csv(OUTPUT_PATH + "train_labeled.csv", index=False)
    test_df.to_csv(OUTPUT_PATH + "test_labeled.csv", index=False)

    print("✅ Auto labeling completed!")


if __name__ == "__main__":
    auto_label()