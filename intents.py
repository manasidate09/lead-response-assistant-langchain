def detect_intent(text):
    text = text.lower()

    if "damp" in text or "moisture" in text:
        return "DAMP_ISSUE"
    if "crack" in text:
        return "CRACK_ISSUE"
    if "leak" in text or "water" in text:
        return "LEAKAGE"
    return "GENERAL"