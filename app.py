import streamlit as st
from assistant import Index, read_document, answer_local, chunk_pages

st.set_page_config(page_title="Document Intelligence", page_icon="📚", layout="wide")
st.title("Document Intelligence")
st.caption("Local-first document search and optional retrieval-augmented generation")
with st.sidebar:
    st.header("Knowledge base")
    files = st.file_uploader("PDF or UTF-8 text", type=["pdf","txt"], accept_multiple_files=True)
    demo = st.checkbox("Include fictional demo handbook", value=True)
    generate = st.checkbox("Generate answer with local Ollama", value=False)
    model = st.text_input("Installed Ollama model", "llama3.2", disabled=not generate)
    st.caption("No external API keys. Local Ollama is optional and must be running on the same host.")
passages = []
if demo:
    passages += chunk_pages(["Fictional employee handbook. Employees receive 25 annual leave days. Requests should be submitted to the team manager two weeks in advance. IT incidents should be reported to the support desk. The office is open Monday to Friday from 08:00 to 17:00."], "Demo handbook")
for file in files:
    try:
        if file.size > 10 * 1024 * 1024:
            raise ValueError("Limit: 10 MB per document.")
        passages.extend(read_document(file))
    except Exception as exc:
        st.warning(f"Could not read {file.name}: {exc}")
st.metric("Searchable passages", len(passages))
question = st.text_input("Ask about the documents", "How many annual leave days do employees receive?")
if st.button("Find evidence", type="primary"):
    try:
        hits = Index(passages).search(question)
    except ValueError as exc:
        hits = []
        st.warning(str(exc))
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
        for i,(passage, score) in enumerate(hits,1):
            with st.expander(f"[{i}] {passage.source} • page {passage.page} • similarity {score:.2f}", expanded=i==1):
                st.text(passage.text)
        st.caption("Similarity is not answer confidence. Verify generated answers against the cited passages.")
