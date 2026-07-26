from pathlib import Path
def load_documents():

    current_dir = Path(__file__).parent

    documents_path = current_dir.parent / "documents"

    all_documents = []

    for file_path in documents_path.glob("*.txt"):

        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

        all_documents.append({
            "filename": file_path.name,
            "content": text
        })

    print(f"Loaded {len(all_documents)} documents")


    return all_documents

    for doc in all_documents:
        print(doc["filename"])