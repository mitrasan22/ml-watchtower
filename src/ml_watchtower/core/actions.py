from abc import ABC, abstractmethod
from typing import Dict, Any


class ActionExecutor(ABC):
    """
    Executes actions decided by the agent graph.
    """

    @abstractmethod
    def execute(self, action: str, context: Dict[str, Any]) -> Dict[str, Any]:
        raise NotImplementedError
