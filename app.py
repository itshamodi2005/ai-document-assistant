import os
import streamlit as st
from assistant import Index, read_document, answer_local, chunk_pages

st.set_page_config(page_title="Document Intelligence", page_icon="📚", layout="wide")
st.title("Document Intelligence")
st.caption("Evidence-based document search • optional local RAG")
local_mode = os.getenv("ENABLE_LOCAL_LLM", "0") == "1"
with st.sidebar:
    st.header("Knowledge base")
    st.info("Use fictional or non-sensitive documents only. Uploaded text is processed on the server hosting this app.")
    files = st.file_uploader("PDF or UTF-8 text", type=["pdf","txt"], accept_multiple_files=True)
    demo = st.checkbox("Include fictional demo handbook", value=True)
    if local_mode:
        generate = st.checkbox("Generate answer with local Ollama", value=False)
        model = st.text_input("Installed Ollama model", "llama3.2", disabled=not generate)
    else:
        generate = False
        model = "llama3.2"
        st.caption("Public demo: evidence retrieval only. Local LLM generation can be enabled when running on your own computer.")
passages = []
if demo:
    passages += chunk_pages([
        "Fictional employee handbook — Annual leave. Employees receive 25 annual leave days. Requests should be submitted to the team manager two weeks in advance.",
        "IT support. IT incidents should be reported to the support desk. Password resets require identity verification.",
        "Office hours. The office is open Monday to Friday from 08:00 to 17:00."
    ], "Demo handbook (fictional)")
if len(files) > 5:
    st.warning("Only the first five documents will be processed.")
for file in files[:5]:
    try:
        if file.size > 10 * 1024 * 1024:
            raise ValueError("Limit: 10 MB per document.")
        passages.extend(read_document(file))
    except Exception:
        st.warning(f"Could not read {file.name}. Use a readable PDF or UTF-8 text file within the size limits.")
if len(passages) > 3000:
    st.warning("Document collection exceeds the demo passage limit. Only the first 3,000 passages are searchable.")
    passages = passages[:3000]
st.metric("Searchable passages", len(passages))
st.caption("Try asking about annual leave, IT incidents, or office hours.")
top_k = st.slider("Maximum evidence passages", 1, 5, 3)
question = st.text_input("Ask about the documents", "How many annual leave days do employees receive?", max_chars=500)
if st.button("Find evidence", type="primary"):
    try:
        hits = Index(passages).search(question, k=top_k)
    except ValueError:
        hits = []
    if not hits:
        st.info("No relevant searchable passages found. Scanned PDFs require OCR before upload.")
    else:
        if generate:
            try:
                with st.spinner("Generating from retrieved evidence..."):
                    st.subheader("Generated answer")
                    st.write(answer_local(question, hits, model))
            except Exception:
                st.warning("Local generation unavailable. Check that Ollama is running and the model is installed.")
        st.subheader("Retrieved evidence")
        st.caption("Ranked by combined word and character similarity; results can include irrelevant passages.")
        for i,(passage, score) in enumerate(hits,1):
            with st.expander(f"[{i}] {passage.source} • page {passage.page} • retrieval score {score:.2f}", expanded=i==1):
                st.text(passage.text)
        st.caption("Similarity is not answer confidence. Verify evidence and any generated answers against the original documents.")
