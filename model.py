"""Trains one small regression model per trait and scores a resume."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import Ridge

from data import TRAINING_DATA


def train_models():
    models = {}
    for trait, (high, low) in TRAINING_DATA.items():
        vectorizer = TfidfVectorizer(stop_words="english")
        x = vectorizer.fit_transform(high + low)
        y = [1] * len(high) + [0] * len(low)
        models[trait] = (vectorizer, Ridge(alpha=0.5).fit(x, y))
    return models


def predict_traits(text, models):
    """Returns {trait: score 0-100}, or None where there is no evidence."""
    lines = [line for line in text.splitlines() if line.strip()]
    scores = {}
    for trait, (vectorizer, model) in models.items():
        x = vectorizer.transform(lines)
        # Use only the lines that share at least one word with the training data
        matched = [i for i in range(len(lines)) if x[i].nnz > 0]
        if not matched:
            scores[trait] = None
            continue
        average = model.predict(x[matched]).mean()
        scores[trait] = round(float(min(max(average, 0), 1)) * 100)
    return scores