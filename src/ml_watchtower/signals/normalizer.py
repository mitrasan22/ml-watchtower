from typing import Dict, Any, List
import yaml
from pathlib import Path


class SignalNormalizer:
    """
    Normalizes raw monitor signals into governance risk categories
    using a YAML registry.
    """

    def __init__(self, registry_path: str | None = None):
        if registry_path is None:
            registry_path = (
                Path(__file__).parent.parent
                / "config"
                / "signal_registry.yaml"
            )

        with open(registry_path, "r") as f:
            self.registry = yaml.safe_load(f)["signals"]

    def normalize(
        self,
        raw_signals: Dict[str, Dict[str, Any]],
    ) -> List[Dict[str, Any]]:
        """
        Convert raw signals → normalized risk signals.
        """

        normalized = []

        for signal_name, payload in raw_signals.items():
            if signal_name not in self.registry:
                continue  # unknown signals ignored safely

            normalized.append({
                "signal": signal_name,
                "category": self.registry[signal_name]["category"],
                "severity": payload.get("severity", 0.0),
                "evidence": payload.get("evidence", {}),
            })

        return normalized
