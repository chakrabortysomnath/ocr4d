from pydantic import BaseModel, Field
from typing import Optional


class HomeworkPage(BaseModel):
    page_number: int = Field(..., ge=1)
    content: str = Field(..., description="Extracted text content from the page")
    title: Optional[str] = Field(None, description="Detected title/heading")


class HomeworkContent(BaseModel):
    pages: list[HomeworkPage]
    title: Optional[str] = Field(None, description="Overall homework title")
    subject: Optional[str] = Field(None, description="Subject (Math, English, etc.)")


class DocumentGenerationRequest(BaseModel):
    title: str = Field(..., description="Word document title")
    pages: list[HomeworkPage]
    subject: Optional[str] = Field(None, description="Subject area")
    include_page_breaks: bool = Field(True, description="Add page breaks between sections")


class UploadResponse(BaseModel):
    message: str
    pages_processed: int
    document_url: Optional[str] = None
