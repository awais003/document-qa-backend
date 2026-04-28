
from pathlib import Path
from typing import List
from app.domain.ports.rerank_port import RerankPort
import os
from dotenv import load_dotenv
from flashrank import Ranker, RerankRequest

load_dotenv()

class FlashrankAdapter(RerankPort):

    def __init__(self):
        project_root = Path(__file__).parent.parent.parent
        cache_path = project_root / "opt" / "models"
        cache_path.mkdir(parents=True, exist_ok=True)

        self.model_name = os.getenv('RERANK_MODEL')
        self.ranker = Ranker(model_name=self.model_name, cache_dir=str(cache_path))

    def rerank(self, query: str, search_results: List) -> List:
        if not search_results:
            return []

        passages = [
            {
                "id": i,
                "text": res["content"],
                "metadata": res
            }
            for i, res in enumerate(search_results)
        ]

        rerank_request = RerankRequest(
            query=query,
            passages=passages
        )

        results = self.ranker.rerank(rerank_request)

        return [r["metadata"] for r in results[:40]] 
        