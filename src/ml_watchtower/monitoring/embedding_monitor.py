from typing import Dict, Any

from ml_watchtower.monitoring.base import BaseMonitor
from ml_watchtower.signals.embedding_signal import EmbeddingDriftSignal


class EmbeddingMonitor(BaseMonitor):
    """
    Embedding drift monitoring for CV, NLP, RAG, LLM systems.
    """

    def __init__(self):
        self.embedding_signal = EmbeddingDriftSignal()

    def run(self, context: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
        evidence = self.embedding_signal.compute(context)

        return {
            self.embedding_signal.name: {
                "evidence": evidence,
                "severity": self.embedding_signal.severity(evidence),
            }
        }
