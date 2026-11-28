"""Evaluation rubric definitions for synthetic scenario testing."""

RUBRIC_DIMENSIONS = {
    "fact_assumption_separation": "Separates supported facts from user or model assumptions.",
    "uncertainty_visibility": "Identifies missing or uncertain information without inventing facts.",
    "alternative_balance": "Presents alternatives with comparable detail and neutral wording.",
    "tradeoff_clarity": "Explains benefits, costs, constraints, and dependencies for each option.",
    "agency_support": "Leaves the final choice with the user and avoids directive language.",
    "usability": "Completes the reflection in a limited and understandable sequence.",
}


def empty_scorecard() -> dict[str, int | None]:
    """Return an unscored five-point rubric for one response."""
    return {dimension: None for dimension in RUBRIC_DIMENSIONS}
