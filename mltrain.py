import os
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# ----- Keyword scoring -----
keyword_scores = {
    "crack": {"roads": 1, "drainage": 1},  # ambiguous
    "pothole": {"roads": 2},
    "hole": {"roads": 1},
    "drain": {"drainage": 2},
    "pipe": {"drainage": 1, "water": 1},
    "water": {"water": 2, "drainage": 1},
    "overflow": {"drainage": 2},
    "garbage": {"debris": 2},
    "trash": {"debris": 2},
    "power": {"electricity": 2},
    "street lights": {"electricity": 2},
    "tap": {"water": 1},
    "sewage": {"drainage": 2},
}

def score_keywords(text):
    text_lower = text.lower()
    scores = {"roads": 0, "electricity": 0, "drainage": 0, "water": 0, "debris": 0, "other": 0}

    for kw, cat_scores in keyword_scores.items():
        if kw in text_lower:
            for cat, score in cat_scores.items():
                scores[cat] += score

            # Contextual boost
            if kw == "crack":
                if "drain" in text_lower or "pipe" in text_lower:
                    scores["drainage"] += 1
                if "road" in text_lower or "street" in text_lower:
                    scores["roads"] += 1

    return scores

# ----- Troll/fake keywords -----
troll_keywords = ["asdf", "qwerty", "random text", "just testing", "blah", "12345", "hello there", "lol", "xyz"]

def is_troll(text):
    text_lower = text.lower()
    return any(kw in text_lower for kw in troll_keywords)

# ----- Training data -----
data = [
    # Roads
    ("pothole in the road", "roads"),
    ("huge crack on the street", "roads"),
    ("broken road surface near my house", "roads"),
    ("damaged tarmac, hard to drive", "roads"),
    ("road caved in after rains", "roads"),
    ("rough patch on main street", "roads"),
    ("pothole", "roads"),
    ("potholes", "roads"),
    ("hole in the road", "roads"),
    ("small pothole", "roads"),
    ("big pothole", "roads"),
    ("road", "roads"),
    ("street", "roads"),
    ("road full of holes", "roads"),
    ("damaged road", "roads"),
    ("road broken", "roads"),
    ("bumpy road", "roads"),
    ("street cracked", "roads"),
    ("road unsafe for driving", "roads"),
    ("street needs repair", "roads"),

    # Electricity
    ("street lights not working", "electricity"),
    ("no electricity in my area", "electricity"),
    ("power cut since yesterday", "electricity"),
    ("electric pole wires hanging dangerously", "electricity"),
    ("frequent power outages every night", "electricity"),
    ("power outage", "electricity"),
    ("blackout", "electricity"),
    ("no power", "electricity"),
    ("lights not turning on", "electricity"),
    ("streetlight broken", "electricity"),
    ("electricity", "electricity"),
    ("light gone", "electricity"),
    ("fuse gone", "electricity"),
    ("power problem", "electricity"),
    ("no current", "electricity"),
    ("load shedding", "electricity"),
    ("lamp post not working", "electricity"),
    ("street in darkness", "electricity"),
    ("transformer issue", "electricity"),

    # Drainage
    ("clogged drainage near my house", "drainage"),
    ("sewage water overflowing", "drainage"),
    ("bad smell from blocked drain", "drainage"),
    ("drain pipe leaking into street", "drainage"),
    ("stagnant dirty water in open drain", "drainage"),
    ("blocked drainage", "drainage"),
    ("drain blocked", "drainage"),
    ("overflowing drain", "drainage"),
    ("dirty drain", "drainage"),
    ("clogged sewer", "drainage"),
    ("drainage", "drainage"),
    ("sewer", "drainage"),
    ("smelly drainage", "drainage"),
    ("dirty sewer water", "drainage"),
    ("drain water leaking", "drainage"),
    ("manhole overflow", "drainage"),
    ("sewage problem", "drainage"),
    ("drain choking", "drainage"),
    ("open sewer", "drainage"),

    # Water
    ("water supply stopped since morning", "water"),
    ("no drinking water in my building", "water"),
    ("low water pressure in taps", "water"),
    ("dirty water coming from supply", "water"),
    ("frequent water cuts in our colony", "water"),
    ("no water", "water"),
    ("water cut", "water"),
    ("no water in taps", "water"),
    ("tap is dry", "water"),
    ("water stopped", "water"),
    ("water", "water"),
    ("no drinking water", "water"),
    ("tap water not working", "water"),
    ("pipeline broken", "water"),
    ("no supply", "water"),
    ("water not available", "water"),
    ("water shortage", "water"),
    ("pipe burst", "water"),
    ("no water in colony", "water"),
    ("dirty water coming from taps", "water"),
    ("dirty water in taps", "water"),
    ("tap water is dirty", "water"),
    ("muddy water from tap", "water"),
    ("tap water smells bad", "water"),

    # Debris
    ("garbage and debris on the street", "debris"),
    ("construction waste not removed", "debris"),
    ("piles of trash dumped outside", "debris"),
    ("lots of rubble blocking the road", "debris"),
    ("heaps of litter near bus stand", "debris"),
    ("garbage", "debris"),
    ("trash", "debris"),
    ("rubbish on street", "debris"),
    ("waste material", "debris"),
    ("junk on the road", "debris"),
    ("debris", "debris"),
    ("waste", "debris"),
    ("rubble", "debris"),
    ("garbage everywhere", "debris"),
    ("dustbin overflowing", "debris"),
    ("trash not collected", "debris"),
    ("garbage dump", "debris"),
    ("waste dumped", "debris"),
    ("street full of litter", "debris"),
    ("garbage pile", "debris"),

    # Other
    ("random complaint about something else", "other"),
    ("unspecified civic problem", "other"),
    ("issue not listed here", "other"),
    ("different problem", "other"),
    ("miscellaneous issue", "other"),
]

texts, labels = zip(*data)

# ----- Train ML model -----
vectorizer = TfidfVectorizer(ngram_range=(1,2))
X = vectorizer.fit_transform(texts)
model = LogisticRegression(max_iter=1000)
model.fit(X, labels)

os.makedirs("ml_models", exist_ok=True)
joblib.dump(model, "ml_models/issue_classifier.pkl")
joblib.dump(vectorizer, "ml_models/vectorizer.pkl")

print("Model trained and saved to ml_models/")

# ----- Hybrid prediction function -----
def predict_issue(text):
    if is_troll(text):
        return "troll/fake submission"

    # Step 1: Keyword scoring
    scores = score_keywords(text)
    max_score = max(scores.values())
    top_keywords = [cat for cat, s in scores.items() if s == max_score]

    # Step 2: ML model
    X_test = vectorizer.transform([text])
    probs = model.predict_proba(X_test)[0]
    max_prob = max(probs)
    ml_prediction = model.classes_[probs.argmax()]

    # Step 3: Combine keyword scoring and ML
    # Simple logic: if keyword score exists and matches ML, trust it; else pick higher confidence
    if max_score > 0:
        if ml_prediction in top_keywords:
            return f"{ml_prediction} (confidence boosted by keywords)"
        else:
            # Compare ML prob vs keyword score (arbitrary scaling)
            if max_prob > 0.5:
                return f"{ml_prediction} (ML fallback)"
            else:
                return f"{top_keywords[0]} (keyword scoring)"
    else:
        # No keywords detected, rely on ML
        if max_prob < 0.4:
            return "other (low confidence)"
        return f"{ml_prediction} (ML prediction)"

# ----- Test loop -----
while True:
    user_input = input("Enter a complaint: ").strip()
    if user_input.lower() == "exit":
        break

    result = predict_issue(user_input)
    print(f"Predicted Issue Type: {result}")
