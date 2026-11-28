"""Provider-neutral boundary for a future language-model integration."""


class LLMAdapter:
    """Keeps provider credentials and request logic outside the interface layer."""

    def generate_decision_brief(self, reflection_state: dict[str, object]) -> dict[str, object]:
        raise NotImplementedError("Language-model integration begins after the Unit 3 design milestone.")
