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

PDF/TXT extraction → overlapping passages → word and character TF-IDF indexes → weighted cosine similarity retrieval → optional local LLM answer with numbered source references.

Retrieval is lexical rather than neural. Similarity scores are not calibrated confidence estimates. The local model may hallucinate or follow malicious text, so verify references against the original sources. Scanned PDFs require OCR first.

## Retrieval evaluation

The public search combines word-level TF-IDF (70%, with English stop words removed) and character n-grams (30%) to help with spelling variation. A heuristic minimum evidence filter may reject some queries; it does not prove that a question is answerable. Users can select the maximum number of passages.

A transparent, small fictional regression suite compares the original word-only baseline with the combined method across 16 answerable and three unsupported queries. It reports hit@1, hit@3, MRR@3 and unsupported-query rejection. The questions were authored alongside the method and are not an independent benchmark.

```bash
python retrieval_benchmark.py
```

## Tests

```bash
python -m unittest discover -s tests -v
```

Unit tests cover page references, retrieval, empty input and no-evidence behavior. A Streamlit smoke test exercises the fictional handbook and evidence retrieval. Local LLM integration requires a separate Ollama instance and is not covered by offline tests.
