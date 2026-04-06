class PersonalityModel:
    def __init__(self):
        pass

    def predict_traits(self, text):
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

        if "why" in text or "how" in text:
            traits.append("Curious")

        if len(traits) == 0:
            traits.append("Neutral")

        return traits

    def predict_tone(self, text):
        text = text.lower()

        if "!" in text or "hate" in text:
            return "Aggressive"

        elif "please" in text or "thank you" in text:
            return "Polite"

        elif "lol" in text or "haha" in text:
            return "Casual"

        return "Neutral"

    def predict_profession(self, text):
        text = text.lower()

        if "code" in text or "python" in text:
            return "Software Developer 👨‍💻"

        if "market" in text or "sales" in text:
            return "Marketing / Business 📊"

        if "design" in text or "ui" in text:
            return "Designer 🎨"

        if "study" in text or "exam" in text:
            return "Student 📚"

        return "Generalist 🤔"