# PDF Knowledge Assistant

A beginner-friendly Retrieval-Augmented Generation (RAG) prototype. Upload PDF documents, ask questions, and receive answers grounded in the uploaded pages.

## What it does

1. Upload one or more text-based PDF files.
2. Extract text and split it into small overlapping sections.
3. Create embeddings for those sections.
4. Search for the sections most relevant to a question.
5. Ask the language model to answer using those sections.
6. Show source file names and page numbers.

## Project flow

```text
PDF upload
   |
   v
Extract text page by page
   |
   v
Split text into small sections
   |
   v
Create embeddings (vectors)
   |
   v
Find sections similar to the question
   |
   v
Generate an answer + source references
```

## 1. Requirements

- Python 3.10 or newer
- An OpenAI API key with API access and billing configured
- Internet connection

## 2. Install

Open a terminal inside this project folder:

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install packages:

```bash
pip install -r requirements.txt
```

## 3. Add your API key

Copy `.env.example` to a new file named `.env`, then replace the placeholder with your API key:

```env
OPENAI_API_KEY=your_real_key_here
OPENAI_CHAT_MODEL=gpt-4o-mini
```

Never share your API key, upload it to GitHub, or paste it into source code.

## 4. Run the app

```bash
streamlit run app.py
```

Streamlit will print a local address, usually `http://localhost:8501`. Open it in your browser.

## 5. Try the example

The repository includes `sample_company_policy.md`. To test the app, save or export that text as a PDF, upload the PDF, and ask:

- How many days does a customer have to return an unused product?
- Who inspects damaged products?
- Who must approve a refund?
- Does the policy say that opened products can be returned?

The assistant should answer from the document and identify the source page. If the answer is not in the document, it should say it could not find the information.

## Important limitations

This is a learning prototype, not a production service.

- It is a single-user app. It has no login or company separation.
- The search vectors are kept in the current Streamlit session; processing PDFs again rebuilds them.
- Scanned PDFs that contain images instead of selectable text need OCR, which is not included.
- PDF extraction quality depends on the PDF layout.
- Uploaded document text is sent to the configured AI API for embeddings and answer generation.
- Similarity search can retrieve imperfect passages. Always verify important answers against the original PDF.
- API usage may cost money.

**Do not use confidential, personal, or sensitive company documents with this prototype.** Before a real customer pilot, add authentication, authorization, tenant isolation, secure storage, deletion controls, backups, logging, rate limits, tests, and a review of applicable Algerian data-protection requirements.

## Next development steps

1. Add automated tests and better PDF extraction.
2. Add OCR for scanned PDFs.
3. Add user accounts and company-level document isolation.
4. Store document metadata and vectors persistently.
5. Deploy with HTTPS, backups, monitoring, and access controls.
