from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


BASE_DIR = Path(__file__).resolve().parent
SCREEN_DIR = BASE_DIR / "screens"
SCREEN_DIR.mkdir(parents=True, exist_ok=True)


def get_font(size):
    # Default PIL font is fine for the design mockups.
    try:
        return ImageFont.truetype("Arial.ttf", size)
    except OSError:
        return ImageFont.load_default()


def draw_header(draw, title):
    draw.rectangle([0, 0, 1400, 120], fill=(14, 118, 110))
    draw.text((40, 35), "TrustCheck", font=get_font(36), fill=(255, 255, 255))
    draw.text((300, 42), title, font=get_font(24), fill=(220, 240, 238))


def draw_footer(draw):
    draw.rectangle([0, 1000, 1400, 1080], fill=(240, 236, 230))
    draw.text((40, 1030), "CSET210 DTI • UI Design Mockup", font=get_font(16), fill=(90, 90, 90))


def draw_card(draw, xy, title, body_lines):
    draw.rounded_rectangle(xy, radius=18, fill=(255, 255, 255), outline=(220, 214, 205), width=2)
    x1, y1, x2, y2 = xy
    draw.text((x1 + 20, y1 + 18), title, font=get_font(20), fill=(20, 20, 20))
    y = y1 + 55
    for line in body_lines:
        draw.text((x1 + 20, y), line, font=get_font(16), fill=(80, 80, 80))
        y += 26


def home_page():
    img = Image.new("RGB", (1400, 1080), (244, 241, 234))
    d = ImageDraw.Draw(img)
    draw_header(d, "Home Page • Enter link/text")

    draw_card(
        d,
        (60, 170, 900, 540),
        "Analyze a Review",
        [
            "Product URL or ID",
            "Review text (paste or type)",
            "Rating (1-5)",
            "Submit for Trust Score",
        ],
    )
    draw_card(
        d,
        (950, 170, 1340, 540),
        "Quick Tips",
        [
            "Look for hype phrases",
            "Compare rating vs text",
            "Check reviewer history",
        ],
    )
    draw_card(
        d,
        (60, 590, 1340, 960),
        "Recent Reviews",
        [
            "Table preview of latest reviews",
            "Label: genuine or suspicious",
            "Trust score column",
        ],
    )
    draw_footer(d)
    return img


def result_page():
    img = Image.new("RGB", (1400, 1080), (244, 241, 234))
    d = ImageDraw.Draw(img)
    draw_header(d, "Analysis Result Page")

    draw_card(
        d,
        (60, 170, 1340, 680),
        "Prediction Summary",
        [
            "Label: Genuine",
            "Trust Score: 0.84",
            "Reasoning highlights",
            "- Review length is normal",
            "- Rating matches sentiment",
        ],
    )
    draw_card(
        d,
        (60, 720, 1340, 960),
        "Review Text",
        [
            "“Battery life is decent and the build feels solid.”",
        ],
    )
    draw_footer(d)
    return img


def dashboard_page():
    img = Image.new("RGB", (1400, 1080), (244, 241, 234))
    d = ImageDraw.Draw(img)
    draw_header(d, "Dashboard Page")

    draw_card(
        d,
        (60, 170, 440, 420),
        "Total Reviews",
        ["1,248"],
    )
    draw_card(
        d,
        (480, 170, 860, 420),
        "Suspicious %",
        ["18%"],
    )
    draw_card(
        d,
        (900, 170, 1340, 420),
        "Avg Trust Score",
        ["0.71"],
    )
    draw_card(
        d,
        (60, 470, 1340, 960),
        "Trend Chart",
        [
            "Line chart of daily trust score",
            "Top flagged products list",
        ],
    )
    draw_footer(d)
    return img


def history_page():
    img = Image.new("RGB", (1400, 1080), (244, 241, 234))
    d = ImageDraw.Draw(img)
    draw_header(d, "User History Page")

    draw_card(
        d,
        (60, 170, 1340, 960),
        "User Review History",
        [
            "List of user submissions",
            "Columns: date, product, label, trust score",
            "Filter by time range and label",
        ],
    )
    draw_footer(d)
    return img


def main():
    pages = [
        ("home_page.png", home_page()),
        ("analysis_result.png", result_page()),
        ("dashboard.png", dashboard_page()),
        ("user_history.png", history_page()),
    ]

    images = []
    for name, img in pages:
        path = SCREEN_DIR / name
        img.save(path)
        images.append(img)

    pdf_path = BASE_DIR / "TrustCheck_UI_Design.pdf"
    images[0].save(pdf_path, save_all=True, append_images=images[1:])
    print("Saved PDF:", pdf_path)


if __name__ == "__main__":
    main()
