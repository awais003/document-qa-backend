

from typing import List
from typing import Dict
class ChunkingService:

    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 40):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def split_text(self, text: str, metadata: Dict) -> List[Dict]:
        """
        Split the given text into chunks of size `chunk_size` with `chunk_overlap` overlap.
        and assign metadata to each chunk
        Returns a list of chunks
        """
        if self.chunk_size <= self.chunk_overlap:
            raise ValueError("chunk_overlap must be strictly less than chunk_size")

        if not text:
            return []

        chunks = []
        step = self.chunk_size - self.chunk_overlap
        
        for i in range(0, len(text), step):
            chunk_text = text[i:i + self.chunk_size]
            metadata['text'] = chunk_text  
                
            chunks.append({
                "text": chunk_text,
                "metadata": metadata.copy()
            })
            if i + self.chunk_size >= len(text):
                break
                
        return chunks