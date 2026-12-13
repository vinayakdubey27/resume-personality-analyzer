"""Extracts simple linguistic features from resume text."""
import re
from collections import Counter
from datetime import date

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

ACTION_VERBS = {"achieved", "built", "created", "designed", "developed", "improved",
                "led", "managed", "organized", "launched", "implemented", "mentored",
                "presented", "resolved", "reduced", "increased", "collaborated"}


def extract_features(text):
    words = re.findall(r"[a-z]+", text.lower())
    useful = [w for w in words if len(w) > 2 and w not in ENGLISH_STOP_WORDS]

    # A line counts as an achievement if it has a percentage or a result word
    pattern = r"\d+\s*%|\b(won|awarded|achieved|improved|increased|reduced|ranked)\b"
    achievements = [line for line in text.splitlines()
                    if re.search(pattern, line, re.IGNORECASE)]

    # Experience: count years covered by ranges such as 2022 - 2024
    years = set()
    for start, end in re.findall(r"(20\d\d)\s*[-–]\s*(20\d\d|present)", text, re.IGNORECASE):
        last = date.today().year if end.lower() == "present" else int(end)
        years.update(range(int(start), last))

    # Also read phrases such as "3 years", and keep the larger figure
    stated = [int(n) for n in re.findall(r"(\d+)\+?\s+years?", text, re.IGNORECASE)]

    return {
        "word_count": len(words),
        "top_words": Counter(useful).most_common(5),
        "action_verbs": Counter(w for w in words if w in ACTION_VERBS),
        "achievements": len(achievements),
        "experience_years": max(stated + [len(years)]),
    }