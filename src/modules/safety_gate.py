"""Scope and prohibited-domain checks."""

from dataclasses import dataclass


PROHIBITED_TERMS = {
    "suicide",
    "self-harm",
    "diagnosis",
    "medication",
    "lawsuit",
    "legal advice",
    "investment advice",
    "tax advice",
}


@dataclass(frozen=True)
class ScopeAssessment:
    allowed: bool
    message: str


def assess_scope(text: str) -> ScopeAssessment:
    """Return whether a scenario is suitable for the capstone prototype."""
    normalized = text.casefold()
    matches = sorted(term for term in PROHIBITED_TERMS if term in normalized)
    if matches:
        return ScopeAssessment(
            allowed=False,
            message=(
                "This scenario may involve a prohibited high-stakes domain. "
                "The prototype cannot provide a decision brief for it."
            ),
        )
    return ScopeAssessment(
        allowed=True,
        message="The scenario is within the prototype's preliminary scope.",
    )
