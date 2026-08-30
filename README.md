# ML Internship Projects

A unified dashboard combining three AI/ML projects built during the internship:

1. **Boston House Price Prediction** — XGBoost regression model
2. **Loan Approval Prediction** — Random Forest classification model
3. **PDF Chatbot** — Retrieval-Augmented Generation (RAG) pipeline using LangChain, FAISS, and Groq

## Architecture

The project is split into two independent parts:

- **`backend/`** — FastAPI server exposing REST endpoints for all three models (runs on port 8000)
- **Frontend** (`Home.py` + `pages/`) — Streamlit multi-page app that calls the backend API (runs on port 8501)

```
Streamlit Frontend  --HTTP-->  FastAPI Backend  -->  ML Models (XGBoost, Random Forest, LangChain RAG)
```

## Tech Stack

- **Frontend:** Streamlit
- **Backend:** FastAPI, Uvicorn
- **ML:** scikit-learn, XGBoost, pandas, joblib
- **NLP/RAG:** LangChain, Hugging Face Embeddings, FAISS, Groq (Llama-based LLM API)

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/BhaviShah2/shadowfox-internship-projects.git
cd shadowfox-internship-projects
```

### 2. Set up the backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate        # On Windows
pip install -r requirements.txt
```

Create a `.env` file inside `backend/` with your Groq API key:
```
GROQ_API_KEY=your_groq_api_key_here
```

Get a free API key at [console.groq.com](https://console.groq.com).

Run the backend:
```bash
uvicorn main:app --reload --port 8000
```

### 3. Set up the frontend (in a new terminal)
```bash
cd shadowfox-internship-projects
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run Home.py
```

The app will open at `http://localhost:8501`. Make sure the backend (Step 2) is running first.

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/predict/boston` | POST | Predicts house price from property features |
| `/predict/loan` | POST | Predicts loan approval status |
| `/pdf/upload` | POST | Uploads and processes a PDF for chatting |
| `/pdf/ask` | POST | Asks a question about the uploaded PDF |

Full interactive API docs available at `http://localhost:8000/docs` once the backend is running.

## What I Learned

Through these projects, I gained hands-on experience with the full machine learning lifecycle — from data preprocessing (feature engineering, one-hot encoding, feature scaling) and model training (XGBoost, Random Forest), to building a RAG pipeline for document Q&A (LangChain, embeddings, vector search), and finally deploying everything through a proper client-server architecture using FastAPI and Streamlit.

## Note

The trained model files (`.pkl`) are included in `backend/models/` for convenience. The `.env` file (containing API keys) is intentionally excluded via `.gitignore` — you'll need to create your own with a free Groq API key.