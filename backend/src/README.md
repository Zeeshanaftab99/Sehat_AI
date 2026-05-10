# SehatAI - Medical Report Explainer

An AI-powered web application that explains medical lab reports in simple, plain English using Retrieval-Augmented Generation (RAG).

## Problem

Patients receive lab reports filled with clinical terminology and have no idea what any of it means. SehatAI solves this by providing instant, plain-language explanations powered by AI.

## Features

- Upload PDF or image lab reports
- AI-generated plain English explanation
- Automatic flagging of abnormal values
- Suggested questions to ask your doctor
- General health tips based on findings
- Downloadable explanation report

## Tech Stack

- **Backend:** FastAPI (Python)
- **RAG Framework:** LangChain + ChromaDB
- **Embedding Model:** all-MiniLM-L6-v2 (HuggingFace)
- **LLM:** LLaMA 3.3 70B via Groq API
- **Frontend:** React.js + Tailwind CSS
- **PDF Parsing:** PyMuPDF

## Project Structure 


## Setup Instructions

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file in the backend folder: 

Build the knowledge base:
```bash
python build_kb.py
```

Run the backend:
```bash
uvicorn main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm start
```

## Usage

1. Run both backend and frontend
2. Open `http://localhost:3000`
3. Upload your medical report (PDF or image)
4. Click Analyze Report
5. Read your plain English explanation

## Disclaimer

This application is for educational purposes only. Always consult a qualified doctor for medical advice.  

