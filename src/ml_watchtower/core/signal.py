from abc import ABC, abstractmethod
from typing import Any, Dict


class Signal(ABC):
    """
    Base abstraction for all monitoring signals.
    """

    name: str

    @abstractmethod
    def compute(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Compute the signal from a given execution context.
        """
        raise NotImplementedError

    @abstractmethod
    def severity(self, signal_output: Dict[str, Any]) -> float:
        """
        Return a normalized severity score [0, 1].
        """
        raise NotImplementedError
