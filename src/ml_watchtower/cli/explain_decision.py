import argparse
from pprint import pprint

from ml_watchtower.core.state import WatchtowerState


def main():
    parser = argparse.ArgumentParser(
        description="Explain a watchtower decision"
    )

    parser.add_argument(
        "--decision",
        required=True,
        help="Decision taken (monitor / investigate / act)",
    )
    parser.add_argument(
        "--action",
        required=True,
        help="Action executed (rollback / retrain / no_op etc.)",
    )

    args = parser.parse_args()

    print("\n📌 Watchtower Decision Summary")
    print("-" * 40)

    pprint({
        "decision": args.decision,
        "action": args.action,
        "explanation": (
            "Decisions are made by the governance agent\n"
            "based on aggregated signal severities and safety rules.\n"
            "Refer to state.history for full trace."
        ),
    })


if __name__ == "__main__":
    main()
