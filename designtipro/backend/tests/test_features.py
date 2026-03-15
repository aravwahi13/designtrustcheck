from model.features import clean_text, extra_features


def test_clean_text_basic():
    text = "Great product!!! Visit https://example.com"
    cleaned = clean_text(text)
    assert "http" not in cleaned
    assert "great" in cleaned


def test_extra_features_shape():
    texts = ["Nice", "Too good to be true!!!"]
    ratings = [4, 5]
    feats = extra_features(texts, ratings)
    assert feats.shape == (2, 5)
