import pandas as pd
import os
import re

PROCESSED_PATH = "data/processed/"

def clean_code(code):
    if not isinstance(code, str):
        return ""

    code = re.sub(r"#.*", "", code)
    code = re.sub(r"\s+", " ", code)

    return code.strip().lower()


def preprocess():
    print("🔄 Loading labeled datasets...")

    train_df = pd.read_csv(PROCESSED_PATH + "train_labeled.csv")
    test_df = pd.read_csv(PROCESSED_PATH + "test_labeled.csv")

    print("📊 Train:", train_df.shape)
    print("📊 Test:", test_df.shape)

    print("🧹 Cleaning code...")

    train_df["code"] = train_df["code"].apply(clean_code)
    test_df["code"] = test_df["code"].apply(clean_code)

    train_df = train_df[train_df["code"] != ""]
    test_df = test_df[test_df["code"] != ""]

    train_df.to_csv(PROCESSED_PATH + "train_cleaned.csv", index=False)
    test_df.to_csv(PROCESSED_PATH + "test_cleaned.csv", index=False)

    print("✅ Preprocessing completed!")


if __name__ == "__main__":
    preprocess()