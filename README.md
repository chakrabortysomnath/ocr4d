# ocr4d

OCR-based homework digitizer. Upload screenshots of primary school homework, and get back an editable Word document.

## Features

- **Screenshot Upload**: Accept multiple homework images (JPEG, PNG, GIF, BMP)
- **OCR Processing**: Extract text from images using Tesseract
- **Document Generation**: Create structured, editable Word documents
- **Download**: Get a formatted DOCX file ready for editing and printing

## Local development

### Setup

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
cp .env.example .env
python main.py
```

### Install Tesseract (required for OCR)

**Windows**: Download from [GitHub](https://github.com/UB-Mannheim/tesseract/wiki) and install to default location.

**Mac**: `brew install tesseract`

**Linux**: `sudo apt-get install tesseract-ocr`

API docs available at `http://localhost:8000/docs`

## API Endpoints

### POST `/api/v1/homework/process`
Upload homework screenshots and generate a Word document.

**Request** (multipart/form-data):
- `files`: List of image files (required)
- `title`: Homework title (required)
- `subject`: Subject area, e.g. "Math" (optional)
- `include_page_breaks`: Add breaks between pages (default: true)

**Response**:
```json
{
  "message": "Homework document created successfully",
  "pages_processed": 2,
  "filename": "Homework_Title_20250527_120000.docx",
  "download_url": "/api/v1/homework/download/Homework_Title_20250527_120000.docx"
}
```

### GET `/api/v1/homework/download/{filename}`
Download the generated Word document.

## Deploy to Render

1. Push this repo to GitHub.
2. In the Render dashboard → **New Web Service** → connect the repo.
3. Render auto-detects `render.yaml` and configures the service.
4. Set any secret env vars in the Render dashboard (they override `render.yaml`).

**Note**: Render needs Tesseract installed. Update `render.yaml` build command if needed.

## Project structure

```
ocr4d/
├── app/
│   ├── models/         # Pydantic request/response schemas
│   ├── routes/         # FastAPI routers
│   └── services/       # OCR & document generation logic
├── main.py             # App entry point
├── render.yaml         # Render deployment config
├── requirements.txt    # Python dependencies
└── uploads/            # Generated documents (temp storage)
```
