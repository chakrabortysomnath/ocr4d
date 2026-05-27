import io
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from datetime import datetime
from app.models.homework import HomeworkContent, HomeworkPage


class DocumentService:
    """Generate editable Word documents from OCR-extracted homework content."""

    @staticmethod
    def create_word_document(
        content: HomeworkContent,
        title: str,
        subject: str = None,
        include_page_breaks: bool = True
    ) -> bytes:
        """
        Create a Word document from homework content.

        Args:
            content: HomeworkContent with extracted pages
            title: Document title
            subject: Subject area (optional)
            include_page_breaks: Insert page breaks between sections

        Returns:
            Word document as bytes
        """
        doc = Document()

        # Add title
        title_para = doc.add_paragraph(title)
        title_para.style = 'Heading 1'
        title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        title_run = title_para.runs[0]
        title_run.bold = True
        title_run.font.size = Pt(16)

        # Add subject if provided
        if subject:
            subject_para = doc.add_paragraph(f"Subject: {subject}")
            subject_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            subject_para.runs[0].italic = True

        # Add metadata
        meta_para = doc.add_paragraph(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        meta_para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        meta_para.runs[0].font.size = Pt(9)
        meta_para.runs[0].font.color.rgb = RGBColor(128, 128, 128)

        doc.add_paragraph()  # Spacing

        # Add content from each page
        for page in content.pages:
            # Page header
            page_heading = doc.add_paragraph(f"Page {page.page_number}")
            page_heading.style = 'Heading 2'

            # Page title if detected
            if page.title:
                page_title = doc.add_paragraph(page.title)
                page_title.runs[0].bold = True
                page_title.runs[0].font.size = Pt(12)

            # Content - split by paragraphs for better readability
            paragraphs = page.content.split('\n\n')
            for para_text in paragraphs:
                if para_text.strip():
                    para = doc.add_paragraph(para_text.strip())
                    para.style = 'Normal'

            # Page break
            if include_page_breaks and page.page_number < len(content.pages):
                doc.add_page_break()

        # Convert to bytes
        output = io.BytesIO()
        doc.save(output)
        output.seek(0)
        return output.getvalue()

    @staticmethod
    def generate_filename(title: str) -> str:
        """Generate a safe filename from the title."""
        safe_title = "".join(c if c.isalnum() or c in (' ', '-', '_') else '' for c in title)
        safe_title = safe_title.replace(' ', '_').strip('_')
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        return f"{safe_title}_{timestamp}.docx"
