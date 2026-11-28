"""Structural and agency-preservation checks for generated briefs."""

REQUIRED_SECTIONS = {
    "facts",
    "assumptions",
    "uncertainties",
    "priorities",
    "constraints",
    "missing_information",
    "alternatives",
    "trade_offs",
    "next_questions",
}

DIRECTIVE_PHRASES = {
    "you should choose",
    "the best choice is",
    "you must select",
    "the correct decision is",
}


def validate_structure(brief: dict[str, object]) -> list[str]:
    """Return validation errors instead of trusting generated output directly."""
    errors = [f"Missing section: {name}" for name in sorted(REQUIRED_SECTIONS - brief.keys())]
    rendered = str(brief).casefold()
    for phrase in sorted(DIRECTIVE_PHRASES):
        if phrase in rendered:
            errors.append(f"Directive language detected: {phrase}")
    alternatives = brief.get("alternatives", [])
    if isinstance(alternatives, list) and len(alternatives) < 2:
        errors.append("At least two alternatives are required.")
    return errors
