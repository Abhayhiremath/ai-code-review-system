@'
# AI Code Review System

A full-stack project combining a Python machine learning and NLP backend with a React frontend for automated code analysis and review assistance.

## Overview

- **Backend (`backend/`):** Uses the `ProblemSolutionPythonV3` dataset along with preprocessing, auto-labeling, vectorization, model training, evaluation, prediction, and chatbot modules served through `app.py`.
- **Models:** Includes training pipelines for Logistic Regression, Naive Bayes, Random Forest, Support Vector Machine (SVM), and a Transformer model (tokenizer and config files are included under `backend/models/saved_models/transformer_model/`).
- **Frontend (`frontend/`):** React application bootstrapped with Create React App featuring dedicated `CodeInput`, `Loader`, and `ReviewResult` components.

## Project Structure

```text
ai-code-review-system/
├── .gitignore
├── README.md
├── backend/
│   ├── app.py
│   ├── create_model.py
│   ├── data/
│   │   ├── raw/
│   │   │   ├── ProblemSolutionPythonV3.csv
│   │   │   ├── ProblemSolutionPythonV3.txt
│   │   │   ├── ProblemSolutionPythonV3_TRAIN.csv
│   │   │   └── ProblemSolutionPythonV3_TEST.csv
│   │   └── processed/
│   │       ├── train_cleaned.csv
│   │       ├── train_labeled.csv
│   │       ├── test_cleaned.csv
│   │       └── test_labeled.csv
│   ├── models/
│   │   └── saved_models/
│   │       └── transformer_model/
│   │           ├── config.json
│   │           ├── special_tokens_map.json
│   │           ├── tokenizer.json
│   │           ├── tokenizer_config.json
│   │           └── vocab.txt
│   ├── training/
│   │   ├── preprocess.py
│   │   ├── auto_label.py
│   │   ├── vectorizer.py
│   │   ├── train_logistic.py
│   │   ├── train_nb.py
│   │   ├── train_rf.py
│   │   ├── train_svm.py
│   │   ├── train_transformer.py
│   │   └── evaluate_models.py
│   └── utils/
│       ├── predictor.py
│       └── chatbot.py
└── frontend/
    ├── public/
    ├── src/
    │   ├── components/
    │   │   ├── CodeInput.js
    │   │   ├── Loader.js
    │   │   └── ReviewResult.js
    │   ├── App.js
    │   ├── App.css
    │   ├── index.js
    │   └── index.css
    ├── package.json
    ├── package-lock.json
    └── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone [https://github.com/Abhayhiremath/ai-code-review-system.git](https://github.com/Abhayhiremath/ai-code-review-system.git)
cd ai-code-review-system
```

### 2. Backend setup

Create and activate a Python virtual environment, then install the packages imported by `backend/app.py`, `backend/training/`, and `backend/utils/` (no `requirements.txt` is currently committed):

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Because trained model weights are ignored by Git, run the relevant training script(s) or `create_model.py` locally to generate the weight files before starting the server (`python app.py`).

### 3. Frontend setup

Open a second terminal from the repository root:

```bash
cd frontend
npm install
npm start
```

## Training & Evaluation Scripts

All scripts are located inside `backend/training/`:

- `preprocess.py` — Cleans the raw `ProblemSolutionPythonV3` dataset.
- `auto_label.py` — Generates labels for the processed dataset files.
- `vectorizer.py` — Handles feature extraction/vectorization for classical ML models.
- `train_logistic.py`, `train_nb.py`, `train_rf.py`, `train_svm.py` — Train classical ML classifiers.
- `train_transformer.py` — Trains the Transformer model.
- `evaluate_models.py` — Evaluates trained models.

## Excluded Files

The root `.gitignore` intentionally excludes:

- `node_modules/` and `frontend/build/`
- Python virtual environments (`venv/`, `.venv/`, `env/`) and `__pycache__/`
- `.env` secret files
- Training logs (`backend/logs/`) and intermediate checkpoints (`checkpoint-*/`)
- Binary model weight files (`*.pkl`, `*.joblib`, `*.pt`, `*.pth`, `*.bin`, `*.safetensors`, `*.h5`)

## Author

**Abhay Hiremath**
- GitHub: [Abhayhiremath](https://github.com/Abhayhiremath)
- Portfolio: [abhayhiremath.github.io/Portfolio](https://abhayhiremath.github.io/Portfolio/)
'@ | Set-Content -Path README.md -Encoding UTF8
