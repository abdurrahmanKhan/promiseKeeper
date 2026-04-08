from app.services.extraction import simple_extract_commitments

class CommitmentExtractionAgent:
    def run(self, note_text: str):
        return simple_extract_commitments(note_text)