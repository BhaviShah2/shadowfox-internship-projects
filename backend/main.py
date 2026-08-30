"""
main.py
FastAPI backend serving three ML/AI projects:
1. Boston House Price Prediction (XGBoost regression)
2. Loan Approval Prediction (Random Forest classification)
3. PDF Chatbot (LangChain RAG pipeline with Groq LLM)

Run with: uvicorn main:app --reload --port 8000
"""

import os
import uuid
import joblib
import pandas as pd
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

from pdf_chatbot_backend.loader import load_pdf
from pdf_chatbot_backend.chunker import split_documents
from pdf_chatbot_backend.embedder import build_vectorstore
from pdf_chatbot_backend.retriever import get_retriever
from pdf_chatbot_backend.chatbot import build_qa_chain, ask_question

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

app = FastAPI(title="ML Internship Projects API")

# Allow the Streamlit frontend (running on a different port) to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

MODELS_DIR = os.path.join(os.path.dirname(__file__), "models")

# ---- Load models once at startup ----
boston_model = joblib.load(os.path.join(MODELS_DIR, "boston_xgboost_model.pkl"))
loan_model = joblib.load(os.path.join(MODELS_DIR, "loan_model.pkl"))
loan_scaler_path = os.path.join(MODELS_DIR, "scaler.pkl")
loan_scaler = joblib.load(loan_scaler_path) if os.path.exists(loan_scaler_path) else None

# In-memory store for PDF chatbot sessions: {session_id: qa_chain}
pdf_sessions = {}


@app.get("/")
def health_check():
    return {"status": "ok", "message": "ML Internship Projects API is running"}


# =========================================================
# 1. BOSTON HOUSE PRICE PREDICTION
# =========================================================

class BostonInput(BaseModel):
    CRIM: float
    ZN: float
    INDUS: float
    CHAS: int
    NOX: float
    RM: float
    AGE: float
    DIS: float
    RAD: float
    TAX: float
    PTRATIO: float
    B: float
    LSTAT: float


@app.post("/predict/boston")
def predict_boston(data: BostonInput):
    row = data.dict()
    # Engineered features (must match training)
    row["RM_LSTAT"] = row["RM"] * row["LSTAT"]
    row["RM_PTRATIO"] = row["RM"] * row["PTRATIO"]

    input_df = pd.DataFrame([row])
    prediction = boston_model.predict(input_df)[0]

    return {"predicted_price_usd": round(float(prediction) * 1000, 2)}


# =========================================================
# 2. LOAN APPROVAL PREDICTION
# =========================================================

class LoanInput(BaseModel):
    Gender: str            # "Male" / "Female"
    Married: str            # "Yes" / "No"
    Dependents: str          # "0" / "1" / "2" / "3+"
    Education: str            # "Graduate" / "Not Graduate"
    Self_Employed: str         # "Yes" / "No"
    ApplicantIncome: float
    CoapplicantIncome: float
    LoanAmount: float
    Loan_Amount_Term: float
    Credit_History: float
    Property_Area: str        # "Urban" / "Semiurban" / "Rural"


@app.post("/predict/loan")
def predict_loan(data: LoanInput):
    if loan_scaler is None:
        raise HTTPException(
            status_code=500,
            detail="scaler.pkl not found in models/ folder. Cannot make accurate predictions."
        )

    row = {
        "ApplicantIncome": data.ApplicantIncome,
        "CoapplicantIncome": data.CoapplicantIncome,
        "LoanAmount": data.LoanAmount,
        "Loan_Amount_Term": data.Loan_Amount_Term,
        "Credit_History": data.Credit_History,
        "Gender_Male": 1 if data.Gender == "Male" else 0,
        "Married_Yes": 1 if data.Married == "Yes" else 0,
        "Dependents_1": 1 if data.Dependents == "1" else 0,
        "Dependents_2": 1 if data.Dependents == "2" else 0,
        "Dependents_3+": 1 if data.Dependents == "3+" else 0,
        "Education_Not Graduate": 1 if data.Education == "Not Graduate" else 0,
        "Self_Employed_Yes": 1 if data.Self_Employed == "Yes" else 0,
        "Property_Area_Semiurban": 1 if data.Property_Area == "Semiurban" else 0,
        "Property_Area_Urban": 1 if data.Property_Area == "Urban" else 0,
    }

    input_df = pd.DataFrame([row])
    input_scaled = loan_scaler.transform(input_df)

    prediction = loan_model.predict(input_scaled)[0]
    probability = loan_model.predict_proba(input_scaled)[0]

    return {
        "approved": bool(prediction == 1),
        "probability_approved": round(float(probability[1]), 4)
    }


# =========================================================
# 3. PDF CHATBOT (RAG)
# =========================================================

class AskRequest(BaseModel):
    session_id: str
    question: str


@app.post("/pdf/upload")
async def upload_pdf(file: UploadFile = File(...)):
    session_id = str(uuid.uuid4())
    temp_path = f"temp_{session_id}.pdf"

    with open(temp_path, "wb") as f:
        f.write(await file.read())

    try:
        documents = load_pdf(temp_path)
        chunks = split_documents(documents)
        vectorstore = build_vectorstore(chunks)
        retriever = get_retriever(vectorstore, k=3)
        qa_chain = build_qa_chain(vectorstore, retriever, api_key=GROQ_API_KEY)

        pdf_sessions[session_id] = qa_chain
    finally:
        os.remove(temp_path)

    return {"session_id": session_id, "message": "PDF processed successfully"}


@app.post("/pdf/ask")
def ask_pdf(data: AskRequest):
    qa_chain = pdf_sessions.get(data.session_id)
    if qa_chain is None:
        raise HTTPException(status_code=404, detail="Session not found. Upload a PDF first.")

    answer, sources = ask_question(qa_chain, data.question)

    source_chunks = [
        {
            "page": doc.metadata.get("page", "N/A"),
            "content_preview": doc.page_content[:300]
        }
        for doc in sources
    ]

    return {"answer": answer, "sources": source_chunks}