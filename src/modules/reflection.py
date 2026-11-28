"""Structured reflection outline and prompt-contract scaffold."""


def build_reflection_outline(scenario: str) -> dict[str, object]:
    """Create the fields that the user and model workflow must examine."""
    return {
        "scenario": scenario.strip(),
        "facts": [],
        "assumptions": [],
        "uncertainties": [],
        "priorities": [],
        "constraints": [],
        "missing_information": [],
        "alternatives": [],
        "trade_offs": [],
        "next_questions": [],
        "user_decision": None,
    }
