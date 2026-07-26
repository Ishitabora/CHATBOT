from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


def create_embeddings(all_chunks):

    for chunk in all_chunks:

        text = chunk["content"]

        embedding = model.encode(text)

        chunk["embedding"] = embedding.tolist()

    return all_chunks