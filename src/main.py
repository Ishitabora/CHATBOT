from src.chunker import create_chunks
from src.embedder import create_embeddings
from src.brute_search import search
from src.answerer import generate_answer

all_chunks = create_chunks()
all_chunks = create_embeddings(all_chunks)

query = input("You: ")

retrieved_chunks = search(
    query=query,
    all_chunks=all_chunks,
    top_k=4
)

answer = generate_answer(
    query=query,
    retrieved_chunks=retrieved_chunks
)

print("\nBot:", answer)