from transformers import pipeline

# Load zero-shot classification model
classifier = pipeline("zero-shot-classification")

# Labels we care about
labels = ["explosion", "fire", "gunshot", "safe"]

def classify_text(text):
    result = classifier(text, labels)

    top_label = result["labels"][0]
    score = result["scores"][0]

    # Optional: confidence filter
    if score < 0.5:
        return "safe"

    return top_label