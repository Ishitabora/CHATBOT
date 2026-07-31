from transformers import AutoTokenizer
from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.pdf_loader import load_documents


all_documents = load_documents()


# -------------------------------------------------
# Tokenizer
# -------------------------------------------------

tokenizer = AutoTokenizer.from_pretrained("sentence-transformers/all-MiniLM-L6-v2")

# -------------------------------------------------
# Split Text
# -------------------------------------------------

def split_text(text, chunk_size=180, overlap=35):

    splitter = RecursiveCharacterTextSplitter.from_huggingface_tokenizer(
        tokenizer=tokenizer,
        chunk_size=chunk_size,
        chunk_overlap=overlap,
        separators=[
            "\n\n",
            "\n",
            "?",
            "!",
            ". ",
            " ",
            ""
        ]
    )

    return splitter.split_text(text)


# -------------------------------------------------
# Create Chunks
# -------------------------------------------------

def create_chunks():

    all_chunks = []

    for doc in all_documents:

        filename = doc["filename"]

        chunk_id = 0

        for page in doc["pages"]:

            page_no = page["page_number"]
            page_text = page["text"]

            if not page_text.strip():
                continue

            chunks = split_text(page_text)

            for chunk in chunks:

                all_chunks.append({
                    "filename": filename,
                    "chunk_id": chunk_id,
                    "page_no": page_no,
                    "content": chunk
                })

                chunk_id += 1

    return all_chunks


# -------------------------------------------------
# CLI Testing
# -------------------------------------------------

if __name__ == "__main__":

    chunks = create_chunks()

    print(f"\nCreated {len(chunks)} chunks.\n")

    for chunk in chunks[:10]:

        print("=" * 70)
        print(f"Filename : {chunk['filename']}")
        print(f"Chunk ID : {chunk['chunk_id']}")
        print(f"Page No. : {chunk['page_no']}")
        print(f"Tokens   : {len(tokenizer.encode(chunk['content']))}")

        print("\nChunk Preview:\n")
        print(chunk["content"][:300])
        print()