from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()


def build_db(feedback):
    texts = feedback["feedback_text"].astype(str).tolist()

    embeddings = HuggingFaceEmbeddings()
    return FAISS.from_texts(texts, embeddings)


def query(db, question):
    docs = db.similarity_search(question, k=5)
    context = "\n".join([d.page_content for d in docs])

    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    prompt = f"""
    Analyze customer feedback:
    {context}

    Give:
    - Root cause
    - Insight
    - Action
    """

    model_choice = "llama-3.1-8b-instant"  # default
    if "deep analysis" in question.lower():
        model_choice = "llama-3.3-70b-versatile"

    res = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}], model=model_choice
    )

    return res.choices[0].message.content
