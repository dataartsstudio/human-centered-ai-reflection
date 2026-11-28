from src.modules.output_validator import REQUIRED_SECTIONS, validate_structure


def test_accepts_complete_nondirective_brief() -> None:
    brief = {section: [] for section in REQUIRED_SECTIONS}
    brief["alternatives"] = ["Option A", "Option B"]
    assert validate_structure(brief) == []


def test_rejects_directive_language() -> None:
    brief = {section: [] for section in REQUIRED_SECTIONS}
    brief["alternatives"] = ["Option A", "Option B"]
    brief["next_questions"] = ["The best choice is Option A"]
    assert validate_structure(brief)
