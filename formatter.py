def format_response(text: str) -> str:
    if not text.strip():
        return "⚠️ No matching records found."
    return text