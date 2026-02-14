FORBIDDEN = ["guarantee", "100%", "definitely", "free inspection"]

def validate_output(text):
    for word in FORBIDDEN:
        if word in text.lower():
            raise ValueError("Unsafe claim detected")
    return text