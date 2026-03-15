import csv
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from config import DATA_DIR
from db import get_db


def init_db():
    schema_path = Path(__file__).parent / "schema.sql"
    with open(schema_path, "r", encoding="utf-8") as f:
        schema_sql = f.read()
    with get_db() as conn:
        conn.executescript(schema_sql)


def seed_reviews():
    sample_path = DATA_DIR / "sample_reviews.csv"
    if not sample_path.exists():
        print("Sample dataset not found:", sample_path)
        return

    with get_db() as conn:
        with open(sample_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = [
                (
                    r["product_id"],
                    r["reviewer_id"],
                    int(r["rating"]),
                    r["review_text"],
                    r.get("label", None),
                    None,
                )
                for r in reader
            ]
        conn.executemany(
            """
            INSERT INTO reviews (product_id, reviewer_id, rating, review_text, predicted_label, trust_score)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            rows,
        )


if __name__ == "__main__":
    init_db()
    seed_reviews()
    print("Database initialized and demo data inserted.")
