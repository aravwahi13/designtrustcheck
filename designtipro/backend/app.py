import sys
from pathlib import Path

from flask import Flask, render_template, request, jsonify

BACKEND_DIR = Path(__file__).resolve().parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from db import get_db
from model.predict import predict_review

app = Flask(__name__)


@app.route("/")
def index():
    with get_db() as conn:
        rows = conn.execute(
            "SELECT * FROM reviews ORDER BY created_at DESC LIMIT 20"
        ).fetchall()
    return render_template("index.html", reviews=rows)


@app.route("/analyze", methods=["POST"])
def analyze():
    product_id = request.form.get("product_id", "P-UNKNOWN").strip()
    reviewer_id = request.form.get("reviewer_id", "U-UNKNOWN").strip()
    rating = int(request.form.get("rating", 3))
    review_text = request.form.get("review_text", "").strip()

    label, trust_score = predict_review(review_text, rating)

    with get_db() as conn:
        conn.execute(
            """
            INSERT INTO reviews (product_id, reviewer_id, rating, review_text, predicted_label, trust_score)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (product_id, reviewer_id, rating, review_text, label, trust_score),
        )

    return render_template(
        "result.html",
        product_id=product_id,
        reviewer_id=reviewer_id,
        rating=rating,
        review_text=review_text,
        label=label,
        trust_score=trust_score,
    )


@app.route("/api/analyze", methods=["POST"])
def api_analyze():
    data = request.get_json(force=True)
    rating = int(data.get("rating", 3))
    review_text = str(data.get("review_text", ""))
    label, trust_score = predict_review(review_text, rating)
    return jsonify(
        {
            "label": label,
            "trust_score": trust_score,
        }
    )


if __name__ == "__main__":
    app.run(debug=True)
