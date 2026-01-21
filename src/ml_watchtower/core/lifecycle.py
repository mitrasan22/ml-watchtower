from typing import Callable
from ml_watchtower.core.state import WatchtowerState


class WatchtowerLifecycle:
    """
    Entry point that binds signals, agents, and execution.
    """

    def __init__(self, graph_runner: Callable[[WatchtowerState], WatchtowerState]):
        self.graph_runner = graph_runner

    def run(self, state: WatchtowerState) -> WatchtowerState:
        """
        Execute a full watchtower lifecycle.
        """
        final_state = self.graph_runner(state)
        return final_state
