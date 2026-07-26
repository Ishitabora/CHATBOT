from src.loader import load_documents

all_documents = load_documents()

def split_text(text, chunk_size=180, overlap=35):

    words = text.split() # later upgrade to tokenizer-based splitting, becoz model is limited by tokens, not words

    chunks = []

    step = chunk_size - overlap

    for i in range(0, len(words), step):

        chunk_words = words[i:i + chunk_size]

        if not chunk_words:
            break

        chunk_text = " ".join(chunk_words)

        chunks.append(chunk_text)

        if len(chunk_words) < chunk_size:
            break

    return chunks

def create_chunks():

    all_chunks = []

    for doc in all_documents:

        filename = doc["filename"]
        text = doc["content"]

        chunks = split_text(text)

        for chunk_id, chunk in enumerate(chunks):

            all_chunks.append({
                "filename": filename,
                "chunk_id": chunk_id,
                "content": chunk
            })

    return all_chunks