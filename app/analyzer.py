def analyze_text(text):
    return {
        "original_text": text,
        "word_count": len(text.split()),
        "character_count": len(text)
    }
