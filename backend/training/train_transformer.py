import pandas as pd
from datasets import Dataset
from transformers import AutoTokenizer, AutoModelForSequenceClassification, Trainer, TrainingArguments
import torch
import os

# Paths
PROCESSED_PATH = "data/processed/"
MODEL_PATH = "models/saved_models/transformer_model"

# Load cleaned data
print("🔄 Loading datasets...")
train_df = pd.read_csv(PROCESSED_PATH + "train_cleaned.csv")
test_df = pd.read_csv(PROCESSED_PATH + "test_cleaned.csv")

print("📊 Train:", train_df.shape)
print("📊 Test:", test_df.shape)

# Convert to HuggingFace dataset
train_dataset = Dataset.from_pandas(train_df)
test_dataset = Dataset.from_pandas(test_df)

# Load tokenizer
print("🔄 Loading tokenizer...")
tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased")

# Tokenization function
def tokenize(example):
    return tokenizer(
        example["code"],
        truncation=True,
        padding="max_length",
        max_length=128
    )

print("⚙️ Tokenizing datasets...")
train_dataset = train_dataset.map(tokenize, batched=True)
test_dataset = test_dataset.map(tokenize, batched=True)

# Set PyTorch format
train_dataset.set_format(type="torch", columns=["input_ids", "attention_mask", "label"])
test_dataset.set_format(type="torch", columns=["input_ids", "attention_mask", "label"])

# Load model
print("🔄 Loading model...")
model = AutoModelForSequenceClassification.from_pretrained(
    "distilbert-base-uncased",
    num_labels=2
)

# Create output directory
os.makedirs(MODEL_PATH, exist_ok=True)

# Training arguments (FIXED VERSION)
training_args = TrainingArguments(
    output_dir=MODEL_PATH,
    num_train_epochs=2,
    per_device_train_batch_size=8,
    per_device_eval_batch_size=8,
    logging_dir="logs",
    save_strategy="epoch",
    eval_strategy="epoch"   # ✅ FIXED (compatible)
)

# Trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=test_dataset
)

# Train model
print("🚀 Training Transformer...")
trainer.train()

# Save model + tokenizer
print("💾 Saving model...")
model.save_pretrained(MODEL_PATH)
tokenizer.save_pretrained(MODEL_PATH)

print("✅ Transformer training completed!")
print(f"📁 Saved at: {MODEL_PATH}")