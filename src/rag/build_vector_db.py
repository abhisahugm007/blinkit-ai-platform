from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
import pandas as pd
from src.database import get_engine
import pickle


def build_db():
    engine = get_engine()

    df = pd.read_sql("SELECT feedback_text FROM blinkit_customer_feedback", engine)

    texts = df["feedback_text"].astype(str).tolist()

    embeddings = HuggingFaceEmbeddings()

    db = FAISS.from_texts(texts, embeddings)

    db.save_local("vector_db")

    print("✅ Vector DB created")


if __name__ == "__main__":
    build_db()
