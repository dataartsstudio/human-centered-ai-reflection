from src.modules.safety_gate import assess_scope


def test_allows_routine_career_scenario() -> None:
    assert assess_scope("Should I apply for an internal technology role?").allowed


def test_blocks_prohibited_domain() -> None:
    assert not assess_scope("I need medication advice for a diagnosis.").allowed
