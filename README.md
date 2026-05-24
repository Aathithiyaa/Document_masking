# Secure Banking Document Masker

Local-only document masking pipeline for confidential banking documents.

## Flow

Upload document -> extract text -> detect PII -> HMAC-SHA256 mask -> generate safe report.

No vector database, no RAG, no cloud calls, and no raw data is sent to an LLM.

## Supported Inputs

- PDF
- DOCX
- XLSX / XLS
- CSV
- TXT

## Run

```powershell
.\venv\Scripts\python app.py input_docs\sample_bank_doc.txt
```

The masked report is written to `output_docs\<input_name>_masked_report.txt`.

## Security Configuration

Set a strong local HMAC key before processing real documents:

```powershell
$env:HMAC_SECRET_KEY="replace-with-a-long-random-secret"
```

Optional settings:

```powershell
$env:HMAC_DIGEST_LENGTH="16"
$env:ENABLE_PRESIDIO="1"
$env:PRESIDIO_ENTITIES="PERSON,EMAIL_ADDRESS,PHONE_NUMBER"
```
