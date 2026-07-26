from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")


def search(query, all_chunks, top_k=4):

    # create query embedding
    query_embedding = model.encode(query)

    results = []

    # brute force search
    for chunk in all_chunks:

        similarity = cosine_similarity(
            [query_embedding],
            [chunk["embedding"]]
        )[0][0]

        results.append({
            "content": chunk["content"],
            "filename": chunk["filename"],
            "chunk_id": chunk["chunk_id"],
            "similarity_score": float(similarity)
        })

    # sort highest score first
    results.sort(
        key=lambda x: x["similarity_score"],
        reverse=True
    )

    return results[:top_k]