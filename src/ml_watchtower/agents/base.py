from abc import ABC, abstractmethod
from ml_watchtower.core.state import WatchtowerState


class BaseAgent(ABC):
    """
    Base class for all reasoning agents.
    Agents interpret signals and update state.
    """

    name: str

    @abstractmethod
    def run(self, state: WatchtowerState) -> WatchtowerState:
        raise NotImplementedError
