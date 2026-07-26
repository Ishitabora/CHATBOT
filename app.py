import streamlit as st

from src.chunker import create_chunks
from src.embedder import create_embeddings
from src.brute_search import search
from src.answerer import generate_answer

# -------------------- Page Config --------------------
st.set_page_config(
    page_title="NLP RAG Chatbot",
    page_icon="🤖",
    layout="wide"
)

# -------------------- Load Backend --------------------
@st.cache_resource
def initialize():

    chunks = create_chunks()

    chunks = create_embeddings(chunks)

    return chunks

all_chunks = initialize()

# -------------------- Sidebar --------------------
with st.sidebar:
    st.title("📚 NLP RAG Project")

    st.success(f"Knowledge Base Ready")

    st.write(f"Total Chunks : **{len(all_chunks)}**")

    st.markdown("---")

    st.write("### How it works")

    st.write("""
1. Enter a question.
2. Relevant chunks are retrieved.
3. Gemini generates the answer.
""")

# -------------------- Main --------------------
st.title("🤖 Document Question Answering System")

st.write("Ask any question from the loaded documents.")

# -------------------- Chat History --------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -------------------- Input --------------------
query = st.chat_input("Type your question...")

if query:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": query
        }
    )

    with st.chat_message("user"):
        st.markdown(query)

    with st.spinner("Searching documents..."):

        retrieved_chunks = search(
            query=query,
            all_chunks=all_chunks,
            top_k=4
        )

        answer = generate_answer(
            query,
            retrieved_chunks
        )

    with st.chat_message("assistant"):
        st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    # Show retrieved chunks
    with st.expander("📄 Retrieved Chunks"):

        for i, chunk in enumerate(retrieved_chunks, start=1):

            st.markdown(f"### Chunk {i}")

            st.write(f"**Document:** {chunk['filename']}")

            st.write(
                f"**Similarity:** {chunk['similarity_score']:.4f}"
            )

            st.write(chunk["content"])

            st.divider()