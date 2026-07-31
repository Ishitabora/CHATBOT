from pathlib import Path
from pypdf import PdfReader


def load_documents():
    """
    Loads all PDF files from the documents folder.

    Returns:
        all_documents (list): List of dictionaries, where each dictionary
        represents one PDF document.
    """

    current_dir = Path(__file__).parent
    documents_path = current_dir.parent / "data"

    all_documents = []

    for file_path in documents_path.glob("*.pdf"):

        reader = PdfReader(file_path)

        full_text = ""
        pages = []

        for page_number, page in enumerate(reader.pages, start=1):

            page_text = page.extract_text()

            if page_text:
                page_text = page_text.strip()
            else:
                page_text = ""

            full_text += page_text + "\n\n"

            pages.append({
                "page_number": page_number,
                "text": page_text
            })

        all_documents.append({
            "filename": file_path.name,
            "content": full_text.strip(),      # Complete PDF text
            "num_pages": len(reader.pages),    # Total pages
            "pages": pages                     # List of page dictionaries
        })

    print(f"Loaded {len(all_documents)} PDF documents")

    return all_documents


if __name__ == "__main__":

    documents = load_documents()

    for doc in documents:

        print("=" * 60)
        print(f"Filename   : {doc['filename']}")
        print(f"Pages      : {doc['num_pages']}")
        print(f"Characters : {len(doc['content'])}")
        print(f"Words      : {len(doc['content'].split())}")

        print("\nFirst Page Preview:\n")
        print(doc["pages"][0]["text"][:400])

        print("\nPage Information:")

        for page in doc["pages"][:5]:  # Show first 5 pages only
            print(
                f"Page {page['page_number']} -> "
                f"{len(page['text'].split())} words"
            )

        print()