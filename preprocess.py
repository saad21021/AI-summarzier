import re

def clean_text(text: str) -> str:
    # Remove filler words
    fillers = ["um", "uh", "like", "you know"]
    for word in fillers:
        text = re.sub(rf"\b{word}\b", "", text, flags=re.IGNORECASE)
    return text


def chunk_text(text: str, chunk_size: int = 2500):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)
    return chunks
