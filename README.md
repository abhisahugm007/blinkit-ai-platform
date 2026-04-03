# Blinkit AI Decision Platform

A unified analytics + ML + GenAI (RAG) platform for Blinkit-style operations data.

This project provides:
- **Business dashboard** (revenue, spend, ROAS, orders, delivery delay signals)
- **Delivery delay risk prediction** (classification model)
- **AI Business Assistant** powered by **RAG over customer feedback** + a hosted LLM (Groq)

---

## What’s inside

### 1) Analytics dashboard (Streamlit)
The Streamlit app presents daily business KPIs (Revenue, Spend, ROAS), trend charts, and basic operational alerts.

### 2) Delivery delay risk prediction
A simple ML pipeline trains an **XGBoost classifier** that estimates probability of a late delivery using:
- `hour`
- `day_of_week`
- `is_weekend`
- `area` (label-encoded)

The trained model is saved as `model.pkl` and used by the Streamlit “Prediction” tab.

### 3) AI Chat (RAG)
The “AI Chat” tab answers business questions using:
- **Business context** from the SQL view `master_view` (revenue, ROAS, delay summary)
- **Customer feedback context** retrieved by FAISS similarity search over embedded `feedback_text`
- A Groq-hosted LLM (default: `llama-3.1-8b-instant`)

---

## Tech stack

- **Python** (project code)
- **Streamlit** (UI)
- **Pandas** (data processing)
- **Plotly** (charts)
- **PostgreSQL** (data store)
- **SQLAlchemy** + `psycopg2-binary` (DB access)
- **scikit-learn** (train/test split, preprocessing)
- **XGBoost** (classification model)
- **LangChain Community** + **FAISS** (vector store)
- **HuggingFace embeddings** (via `HuggingFaceEmbeddings`)
- **Groq API** (LLM inference)

---

## Project structure

- `src/app.py` — Streamlit entrypoint (Dashboard / Prediction / AI Chat)
- `src/dashboard.py` — dashboard page
- `src/database.py` — PostgreSQL engine from environment variables
- `src/db_setup.py` — loads CSV files from `data/` into PostgreSQL tables
- `src/create_view.py` + `sql/master_view.sql` — creates `master_view`
- `src/ml/train_model.py` — trains the delay risk model and writes `model.pkl`
- `src/ml/predict.py` — loads `model.pkl` and predicts risk
- `src/rag/build_vector_db.py` — builds FAISS index from feedback and saves into `vector_db/`
- `src/rag/rag_pipeline.py` — retrieval + prompt + Groq LLM call
- `data/` — input datasets (CSV)
- `vector_db/` — saved FAISS index (generated)

---

## Prerequisites

- **Python 3.10+** recommended
- **PostgreSQL** running locally or remotely
- A **Groq API key**

---

## Environment variables

Create a `.env` file in the project root (same folder as `requirements.txt`):

```env
# Groq
GROQ_API_KEY=your_groq_key_here

# PostgreSQL connection
DB_HOST=localhost
DB_PORT=5432
DB_NAME=blinkit
DB_USER=postgres
DB_PASSWORD=postgres
```

Notes:
- `src/config.py` reads `GROQ_API_KEY`.
- `src/database.py` reads `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`.

---

## Setup (Windows)

From the repository root:

```powershell
# 1) Create + activate venv
python -m venv venv
venv\Scripts\activate

# 2) Install dependencies
pip install -r requirements.txt
```

---

## Load data into PostgreSQL

This project expects these tables to exist in PostgreSQL:
- `blinkit_customers`
- `blinkit_orders`
- `blinkit_order_items`
- `blinkit_products`
- `blinkit_marketing_performance`
- `blinkit_customer_feedback`

To create/replace those tables from the CSVs in `data/`:

```powershell
python src\db_setup.py
```

---

## Create the analytics view (`master_view`)

The dashboard and RAG pipeline query from `master_view`.
Create it by running:

```powershell
python src\create_view.py
```

---

## Build the vector database (FAISS)

To enable AI Chat retrieval over customer feedback, build the FAISS index:

```powershell
python -m src.rag.build_vector_db
```

This creates/updates the folder `vector_db/`.

---

## Train the ML model (delay risk)

Train the XGBoost model and generate `model.pkl`:

```powershell
python -m src.ml.train_model
```

---

## Run the Streamlit app

```powershell
streamlit run src\app.py
```

Open the URL printed by Streamlit (usually `http://localhost:8501`).

---

## Typical first-time run order

1. Configure `.env`
2. `python src\db_setup.py`
3. `python src\create_view.py`
4. `python -m src.rag.build_vector_db`
5. `python -m src.ml.train_model`
6. `streamlit run src\app.py`

---

## Example questions for “AI Chat”

- “Why is ROAS dropping this month?”
- “Which issues are customers complaining about the most?”
- “What actions should we take to reduce delivery delays?”

---

## Troubleshooting

- **DB connection errors**: verify `.env` values and that PostgreSQL is reachable.
- **`master_view` not found**: run `python src\create_view.py` after loading CSVs.
- **Prediction tab fails / model missing**: run `python -m src.ml.train_model` to generate `model.pkl`.
- **AI Chat fails**:
  - ensure `GROQ_API_KEY` is set
  - ensure `vector_db/` exists (run `python -m src.rag.build_vector_db`)

---

## Data

CSV inputs are located in `data/`:
- `blinkit_orders.csv`
- `blinkit_marketing_performance.csv`
- `blinkit_customer_feedback.csv`
- `blinkit_customers.csv`
- `blinkit_order_items.csv`
- `blinkit_products.csv`

---

## License

Add your license information here (if applicable).
