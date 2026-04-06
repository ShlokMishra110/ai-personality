def analyze_text(text):
    text = text.lower()

    traits = []

    if "i think" in text or "analyze" in text:
        traits.append("Analytical")

    if "feel" in text or "love" in text:
        traits.append("Emotional")

    if "team" in text or "we" in text:
        traits.append("Collaborative")

    if "create" in text or "design" in text:
        traits.append("Creative")

    if len(traits) == 0:
        traits.append("Neutral")

    return traits


def detect_tone(text):
    text = text.lower()

   