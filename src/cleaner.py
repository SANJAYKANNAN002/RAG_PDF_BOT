import re

def clean_text(text: str) -> str:
    """
    Clean extracted PDF text before chunking.
    """
    text = re.sub(r"\n{2,}", "\n", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = text.replace("-\n", "")
    return text.strip()
