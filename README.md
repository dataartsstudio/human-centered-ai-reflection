# Human-Centered AI Decision Reflection Prototype

This repository supports the MSIT 5910 capstone project. The prototype is designed to help users reflect on non-clinical education, career, and routine workplace decisions without selecting an option for them.

## Current milestone

Unit 3 establishes the system architecture, requirements, ethical and security safeguards, synthetic evaluation plan, and version-control workflow. Application implementation begins in Unit 4.

## Intended workflow

1. Display the scope, privacy notice, and consent acknowledgment.
2. Accept a non-sensitive decision scenario.
3. Reject prohibited or high-stakes domains.
4. Structure the scenario into facts, assumptions, uncertainties, priorities, and constraints.
5. Generate balanced alternatives, trade-offs, and follow-up questions.
6. Validate the output for completeness, non-directiveness, and balanced treatment.
7. Return a decision brief while leaving the final choice with the user.

## Repository structure

- `src/`: application and module scaffolding
- `data/`: synthetic evaluation scenarios
- `tests/`: boundary and output-validation tests
- `docs/`: requirements and version-control documentation
- `design/`: architecture source and rendered diagrams

## Branching approach

`main` contains reviewed milestone snapshots. `development` contains active design and implementation work. Development changes are merged into `main` only after requirements, tests, and documentation are updated together.

## Security boundaries

- Do not commit `.env` files, API keys, or Streamlit secrets.
- Do not enter personal, confidential, medical, therapeutic, legal, crisis, or professional financial information.
- Use synthetic scenarios for capstone evaluation.
- Do not persist raw decision text or generated briefs.
- Treat model output as unverified until it passes schema and safety checks.

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run src/app.py
```

The Unit 3 scaffold does not yet call a live language-model service.
