from abc import ABC, abstractmethod
from typing import Any, Dict


class BaseSignal(ABC):
    """
    Base class for all monitoring signals.
    Signals produce evidence; agents decide what it means.
    """

    name: str
    description: str

    @abstractmethod
    def compute(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Compute raw signal evidence from context.
        Must be deterministic.
        """
        raise NotImplementedError

    @abstractmethod
    def severity(self, evidence: Dict[str, Any]) -> float:
        """
        Convert evidence into a normalized severity score [0, 1].
        """
        raise NotImplementedError
