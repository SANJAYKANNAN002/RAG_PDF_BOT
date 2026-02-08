def paragraph_chunking(text: str):
    paras = text.split("\n\n")
    return [p.strip() for p in paras if len(p.strip()) > 50]


def fixed_chunking(text: str, chunk_size=350, overlap=80):
    words = text.split()
    chunks = []

    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start = end - overlap

    return chunks


def hybrid_chunking(text: str):
    paras = paragraph_chunking(text)

    final_chunks = []
    for p in paras:
        if len(p.split()) > 500:
            final_chunks.extend(fixed_chunking(p))
        else:
            final_chunks.append(p)

    return final_chunks
