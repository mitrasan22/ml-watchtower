from typing import Dict, Any

from ml_watchtower.monitoring.base import BaseMonitor
from ml_watchtower.signals.embedding_signal import EmbeddingDriftSignal
from ml_watchtower.signals.text_embedding_signal import TextEmbeddingStabilitySignal
from ml_watchtower.signals.latency_signal import LatencySignal


class RAGMonitor(BaseMonitor):
    """
    Monitoring for Retrieval-Augmented Generation systems.
    """

    def __init__(self):
        self.embedding_signal = EmbeddingDriftSignal()
        self.answer_signal = TextEmbeddingStabilitySignal()
        self.latency_signal = LatencySignal()

    def run(self, context: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
        results = {}

        # Retrieval embedding drift
        emb_evidence = self.embedding_signal.compute(context)
        results[self.embedding_signal.name] = {
            "evidence": emb_evidence,
            "severity": self.embedding_signal.severity(emb_evidence),
        }

        # Generated answer embedding stability
        ans_evidence = self.answer_signal.compute(context)
        results[self.answer_signal.name] = {
            "evidence": ans_evidence,
            "severity": self.answer_signal.severity(ans_evidence),
        }

        # End-to-end latency
        lat_evidence = self.latency_signal.compute(context)
        results[self.latency_signal.name] = {
            "evidence": lat_evidence,
            "severity": self.latency_signal.severity(lat_evidence),
        }

        return results
