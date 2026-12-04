# Document Intelligence Assistant

**[Live demo — document evidence retrieval](https://mohamad-document-assistant.streamlit.app/)** (free host may need to wake up).

[![Tests](https://github.com/itshamodi2005/ai-document-assistant/actions/workflows/tests.yml/badge.svg)](https://github.com/itshamodi2005/ai-document-assistant/actions/workflows/tests.yml)

AI-assisted learning project exploring document retrieval and optional retrieval-augmented generation (RAG). Search PDF and TXT documents, inspect page-level evidence, and optionally use a locally hosted language model.

## Public demo scope

Evidence retrieval works without an API key. The public deployment does not run a language model. Only use fictional or non-sensitive files: uploads are processed on the hosting server. There are limits of five files, 10 MB per file, 200 pages per PDF and 3,000 searchable passages. No authentication or production document access controls are provided.

## Run locally

Python 3.11 recommended.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

For optional local generation, install [Ollama](https://ollama.com), run it on the same host, download a supported model (default: llama3.2), and enable the local integration:

Linux/macOS:
```bash
ENABLE_LOCAL_LLM=1 python -m streamlit run app.py
```

Windows PowerShell:
```powershell
$env:ENABLE_LOCAL_LLM="1"
python -m streamlit run app.py
```

## Architecture

PDF/TXT extraction → overlapping passages → TF-IDF index → cosine similarity retrieval → optional local LLM answer with numbered source references.

Retrieval is lexical rather than neural. Similarity scores are not calibrated confidence estimates. The local model may hallucinate or follow malicious text, so verify references against the original sources. Scanned PDFs require OCR first.

## Tests

```bash
python -m unittest discover -s tests -v
```

Unit tests cover page references, retrieval, empty input and no-evidence behavior. A Streamlit smoke test exercises the fictional handbook and evidence retrieval. Local LLM integration requires a separate Ollama instance and is not covered by offline tests.
