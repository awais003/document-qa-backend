

from app.domain.ports.document_parser_port import DocumentParserPort
from app.core.exceptions import AppError
from pypdf import PdfReader
import re

class PDFParserAdapter(DocumentParserPort):
    def parse(self, file_path: str) -> str:
        try:
            reader = PdfReader(file_path)
            text = []
            for page in reader.pages:
                page_text = page.extract_text() or ""
                cleaned_text = self._clean_text(page_text)

                if cleaned_text:
                    text.append(cleaned_text)
            return "\n".join(text)
        except Exception as e:
            raise AppError(f"Error parsing PDF: {str(e)}")

    def _clean_text(self, text: str) -> str:
        # 1. Fix Spaced Characters (A w a i s -> Awais, 2 0 2 6 -> 2026)
        # This targets single letters OR numbers separated by spaces
        text = re.sub(r'(?<!\w)(\w)\s(?=\w(?!\w))', r'\1', text)

        # 2. Add spaces between Uppercase-joined words (AIarchitectures -> AI architectures)
        # This handles transitions between lowercase and uppercase
        text = re.sub(r'([a-z])([A-Z])', r'\1 \2', text)
    
        # 3. Add spaces between consecutive ALL-CAPS words (EXPERTISEEnglish -> EXPERTISE English)
        # This targets the end of an uppercase word and the start of another word
        text = re.sub(r'([A-Z]{2,})([A-Z][a-z])', r'\1 \2', text)

        # 4. Fix specific common glues (onbuilding -> on building)
        glued_patterns = ['onbuilding', 'intelligentsearch', 'searchorc hestrator', 'databaseSystems']
        for pattern in glued_patterns:
            if pattern in text:
                text = text.replace('onbuilding', 'on building')
            text = text.replace('intelligentsearch', 'intelligent search')

        # 5. Final Cleanup: Normalize all whitespace to single spaces
        text = re.sub(r'\s+', ' ', text)
    
        return text.strip()