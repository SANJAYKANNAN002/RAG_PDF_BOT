from embeddings import model

def retrieve(query, index, chunks, top_k=3):
    q_vec = model.encode([query], convert_to_numpy=True)

    distances, indices = index.search(q_vec, top_k)

    results = []
    for rank, idx in enumerate(indices[0]):
        results.append({
            "rank": rank + 1,
            "chunk": chunks[idx],
            "distance": float(distances[0][rank])
        })

    return results
