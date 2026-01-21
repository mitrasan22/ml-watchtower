from abc import ABC, abstractmethod
from typing import Dict, Any


class BaseMonitor(ABC):
    """
    Base class for all monitoring components.
    Monitors compute signals, never decisions.
    """

    @abstractmethod
    def run(self, context: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
        """
        Returns:
        {
            signal_name: {
                "evidence": {...},
                "severity": float
            }
        }
        """
        raise NotImplementedError
