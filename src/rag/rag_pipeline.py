from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from groq import Groq
import os
from dotenv import load_dotenv
import pandas as pd
from database import get_engine

load_dotenv()


def load_vector_db():
    embeddings = HuggingFaceEmbeddings()
    return FAISS.load_local(
        "vector_db", embeddings, allow_dangerous_deserialization=True
    )


def get_business_context():
    engine = get_engine()

    df = pd.read_sql("SELECT * FROM master_view", engine)

    context = f"""
    Business Summary:
    Total Revenue: {df['revenue'].sum()}
    Avg ROAS: {df['roas'].mean()}
    Avg Delay: {df['avg_delay'].mean()}
    """

    return context


def ask_question(question):
    db = load_vector_db()

    docs = db.similarity_search(question, k=5)

    feedback_context = "\n".join([d.page_content for d in docs])

    business_context = get_business_context()

    prompt = f"""
    You are a business analyst AI.

    BUSINESS DATA:
    {business_context}

    CUSTOMER FEEDBACK:
    {feedback_context}

    QUESTION:
    {question}

    Answer in structured format:
    1. Root Cause
    2. Key Issues
    3. Business Impact
    4. Recommended Actions
    """

    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    response = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}], model="llama-3.1-8b-instant"
    )

    return response.choices[0].message.content
