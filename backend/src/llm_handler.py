from groq import Groq
from src.rag_pipeline import retrieve_context
import os

# Load API key directly
GROQ_API_KEY = "Your_API_Key"

client = Groq(api_key=GROQ_API_KEY)

def get_explanation(report_text: str) -> str:
    """Get AI explanation for a medical report using RAG + Groq"""

    # Step 1: Retrieve relevant medical knowledge
    print("🔍 Retrieving relevant medical knowledge...")
    context = retrieve_context(report_text)

    # Step 2: Build prompt
    prompt = f"""
You are SehatAI, a friendly and helpful medical assistant.
Your job is to explain lab reports in simple, easy to understand English.
Use the medical knowledge provided below to explain the report.
Do NOT make up values. Only explain what is in the report.
Always remind the patient to consult their doctor.

Medical Knowledge:
{context}

Patient Report:
{report_text}

Provide your response in this exact format:

## 📊 Report Summary
[Write 2-3 sentences summarizing the overall report]

## 🔬 Test by Test Explanation
[Explain each test value in simple words]

## ⚠️ Values Needing Attention
[List abnormal values and why they matter]

## 💬 Questions to Ask Your Doctor
[Give 3 specific questions based on this report]

## 🍎 General Health Tips
[Give 2-3 simple lifestyle tips based on findings]

⚠️ Disclaimer: This is for educational purposes only.
Always consult a qualified doctor for medical advice.
"""

    # Step 3: Call Groq LLM
    print("🤖 Generating explanation with Groq...")
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
        max_tokens=1500
    )

    return response.choices[0].message.content