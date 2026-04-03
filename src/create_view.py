from database import get_engine
from sqlalchemy import text


def create_view():
    engine = get_engine()

    with engine.connect() as conn:
        with open("sql/master_view.sql", "r") as f:
            query = f.read()

        conn.execute(text(query))  # ✅ FIX
        conn.commit()  # ✅ REQUIRED

    print("✅ Master view created")


if __name__ == "__main__":
    create_view()
