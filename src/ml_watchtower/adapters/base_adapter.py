from abc import ABC, abstractmethod
from typing import Dict, Any


class BaseAdapter(ABC):
    """
    Adapters normalize system-specific outputs
    into a common monitoring context.
    """

    @abstractmethod
    def build_context(self, raw_inputs: Dict[str, Any]) -> Dict[str, Any]:
        """
        Convert raw model/system outputs into
        a standardized monitoring context.
        """
        raise NotImplementedError
