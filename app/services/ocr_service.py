import os
import io
from pathlib import Path
import pytesseract
from PIL import Image, ImageEnhance, ImageFilter
from app.models.homework import HomeworkPage, HomeworkContent


class OCRService:
    """Extract text from homework screenshots using Tesseract OCR."""

    @staticmethod
    def preprocess_image(image: Image.Image) -> Image.Image:
        """
        Preprocess image for better OCR accuracy.
        Handles handwriting, noise, and various lighting conditions.
        """
        # Convert to grayscale
        image = image.convert('L')

        # Increase contrast to help with faint handwriting
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(2.0)

        # Increase brightness slightly
        enhancer = ImageEnhance.Brightness(image)
        image = enhancer.enhance(1.1)

        # Sharpen the image to make text clearer
        image = image.filter(ImageFilter.SHARPEN)
        image = image.filter(ImageFilter.SHARPEN)

        # Resize for better OCR (upscale if needed)
        width, height = image.size
        if width < 1000:
            scale_factor = 1500 / width
            new_width = int(width * scale_factor)
            new_height = int(height * scale_factor)
            image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)

        return image

    @staticmethod
    def extract_text_from_image(image_bytes: bytes) -> str:
        """Extract text from a single image using Tesseract."""
        try:
            image = Image.open(io.BytesIO(image_bytes))

            # Preprocess the image
            image = OCRService.preprocess_image(image)

            # Use Tesseract with PSM for better handwriting recognition
            # PSM 3 = Fully automatic page segmentation, but no OSD (Orientation and Script Detection)
            # PSM 6 = Assume a single uniform block of text
            text = pytesseract.image_to_string(
                image,
                config='--psm 6 --oem 3'
            )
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
