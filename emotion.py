def detect_emotion(text):
    text = text.lower()
    if any(w in text for w in ["happy","good","yay","love"]):
        return "happy"
    if any(w in text for w in ["sad","cry","tired"]):
        return "sad"
    if any(w in text for w in ["angry","mad","hate"]):
        return "angry"
    return "neutral"
