from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
import os
from app.models.homework import DocumentGenerationRequest
from app.services import OCRService, DocumentService

router = APIRouter()

# Directory for temporary files
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.get("/ping")
async def ping():
    return {"message": "pong"}


@router.post("/homework/process")
async def process_homework(
    files: list[UploadFile] = File(..., description="Homework screenshot images"),
    title: str = Form(..., description="Homework title"),
    subject: str = Form(None, description="Subject area"),
    include_page_breaks: bool = Form(True)
):
    """
    Upload homework screenshots and generate a Word document.

    Process OCR on images and create an editable Word document.
    """
    if not files:
        raise HTTPException(status_code=400, detail="No files provided")

    # Validate file types
    allowed_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp'}
    image_files = []

    for file in files:
        ext = os.path.splitext(file.filename)[1].lower()
        if ext not in allowed_extensions:
            raise HTTPException(
                status_code=400,
                detail=f"File {file.filename} is not a supported image type"
            )
        image_files.append({
            'filename': file.filename,
            'content': file.file.read()
        })

    # Process OCR
    try:
        homework_content = OCRService.process_homework_pages(image_files)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"OCR processing failed: {str(e)}")

    # Generate Word document
    try:
        doc_bytes = DocumentService.create_word_document(
            content=homework_content,
            title=title,
            subject=subject,
            include_page_breaks=include_page_breaks
        )

        filename = DocumentService.generate_filename(title)
        filepath = os.path.join(UPLOAD_DIR, filename)
        with open(filepath, 'wb') as f:
            f.write(doc_bytes)

        return {
            "message": "Homework document created successfully",
            "pages_processed": len(homework_content.pages),
            "filename": filename,
            "download_url": f"/api/v1/homework/download/{filename}"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Document generation failed: {str(e)}")


@router.get("/homework/download/{filename}")
async def download_homework(filename: str):
    """Download the generated homework document."""
    filepath = os.path.join(UPLOAD_DIR, filename)

    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="Document not found")

    return FileResponse(
        filepath,
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        filename=filename
    )
