import os
import io
from pathlib import Path
import pytesseract
from PIL import Image
from app.models.homework import HomeworkPage, HomeworkContent


class OCRService:
    """Extract text from homework screenshots using Tesseract OCR."""

    @staticmethod
    def extract_text_from_image(image_bytes: bytes) -> str:
        """Extract text from a single image using Tesseract."""
        try:
            image = Image.open(io.BytesIO(image_bytes))
            # Preprocess: convert to grayscale for better OCR
            image = image.convert('L')
            text = pytesseract.image_to_string(image)
            return text.strip()
        except Exception as e:
            raise ValueError(f"OCR processing failed: {str(e)}")

    @staticmethod
    def process_homework_pages(image_files: list[dict]) -> HomeworkContent:
        """
        Process multiple homework page images.

        Args:
            image_files: List of dicts with 'filename' and 'content' (bytes)

        Returns:
            HomeworkContent with extracted pages
        """
        pages = []

        for idx, file_data in enumerate(sorted(image_files, key=lambda x: x['filename']), 1):
            try:
                text = OCRService.extract_text_from_image(file_data['content'])
                # Simple heuristic: first line might be title if short
                lines = text.split('\n')
                title = lines[0] if lines and len(lines[0]) < 100 else None

                page = HomeworkPage(
                    page_number=idx,
                    content=text,
                    title=title
                )
                pages.append(page)
            except Exception as e:
                print(f"Warning: Failed to process {file_data['filename']}: {e}")
                continue

        return HomeworkContent(pages=pages)
