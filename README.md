# Document Intelligence Assistant

An AI-assisted learning project exploring document retrieval and optional local retrieval-augmented generation (RAG). Search uploaded PDF and TXT documents, inspect page-level evidence, and optionally ask a locally hosted language model to synthesize an answer.

## Run locally

Requires Python 3.10+.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Search works without a language model or API key. To enable generation, install [Ollama](https://ollama.com), run it on the same host, and download an available model (the interface defaults to llama3.2).

## Architecture

PDF/TXT extraction → overlapping passages → TF-IDF index → cosine similarity retrieval → optional local LLM answer with numbered source references.

The retrieval stage is lexical, not a neural embedding model. Document text is treated as untrusted evidence. The model may still hallucinate or follow malicious text, so references must be checked manually. Scanned PDFs require external OCR. This prototype does not implement authentication or production document access controls. Use only non-sensitive documents on shared deployments.

## Tests

```bash
python -m unittest discover -s tests -v
```

Includes a fictional handbook for demonstration. Tests cover page references, retrieval, empty input and no-evidence behavior. Local LLM integration requires a separate running Ollama instance and is not covered by offline tests.
