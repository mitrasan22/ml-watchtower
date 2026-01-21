from langgraph.graph import StateGraph, END

from ml_watchtower.core.state import WatchtowerState
from ml_watchtower.agents.drift_agent import DriftAgent
from ml_watchtower.agents.quality_agent import QualityAgent
from ml_watchtower.agents.safety_agent import SafetyAgent
from ml_watchtower.agents.cost_agent import CostAgent
from ml_watchtower.agents.governance_agent import GovernanceAgent


def build_watchtower_graph():
    """
    Builds the LangGraph reasoning graph for ml-watchtower.

    IMPORTANT:
    - This graph MUST terminate.
    - Rechecks happen via new runs, not loops.
    """

    graph = StateGraph(WatchtowerState)

    # Instantiate agents
    drift_agent = DriftAgent()
    quality_agent = QualityAgent()
    safety_agent = SafetyAgent()
    cost_agent = CostAgent()
    governance_agent = GovernanceAgent()

    # --- Nodes ---
    graph.add_node("drift", drift_agent.run)
    graph.add_node("quality", quality_agent.run)
    graph.add_node("safety", safety_agent.run)
    graph.add_node("cost", cost_agent.run)
    graph.add_node("governance", governance_agent.run)

    # --- Sequential reasoning ---
    graph.set_entry_point("drift")
    graph.add_edge("drift", "quality")
    graph.add_edge("quality", "safety")
    graph.add_edge("safety", "cost")
    graph.add_edge("cost", "governance")

    # --- TERMINATION ---
    # Governance is the final decision point.
    graph.add_edge("governance", END)

    return graph.compile()
