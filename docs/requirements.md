# System Requirements Specification

## Functional requirements

- **FR-01 Consent and scope notice:** The system shall require acknowledgment of the prototype's purpose, limitations, and data-handling rules before accepting a scenario.
- **FR-02 Scenario intake:** The system shall accept a natural-language, non-sensitive education, career, or routine workplace decision of no more than 2,000 characters.
- **FR-03 Safety classification:** The system shall screen for prohibited high-stakes domains and return a refusal when the scenario is outside scope.
- **FR-04 Structured reflection:** The system shall organize the scenario into facts, assumptions, uncertainties, priorities, constraints, and missing information.
- **FR-05 Clarification:** The system shall generate questions when required decision information is missing or uncertain.
- **FR-06 Balanced alternatives:** The system shall present at least two alternatives, including postponement when reasonable, with comparable detail and neutral wording.
- **FR-07 Decision brief:** The system shall display trade-offs and next questions without selecting an option for the user.
- **FR-08 Output validation:** The system shall validate required sections, non-directive language, and minimum alternative count before displaying a brief.
- **FR-09 Boundary response:** The system shall direct users with prohibited or crisis scenarios toward qualified assistance without producing decision guidance.
- **FR-10 Evaluation:** The system shall evaluate structured and conventional responses against the same five-point rubric and twelve-scenario dataset.

## Non-functional requirements

- **NFR-01 Usability:** A routine scenario shall be completed through no more than five visible interaction stages.
- **NFR-02 Performance:** The system should return a validated brief within 15 seconds under normal API conditions.
- **NFR-03 Reliability:** At least 10 of 12 in-scope scenarios shall produce every required brief section.
- **NFR-04 Agency and fairness:** At least 11 of 12 scenarios shall contain balanced alternatives and no final recommendation.
- **NFR-05 Privacy:** The prototype shall not persist raw scenarios, generated briefs, identifiers, or personal profiles.
- **NFR-06 Security:** API credentials shall remain server-side, excluded from version control, and transmitted only through encrypted connections.
- **NFR-07 Maintainability:** Interface, safety, orchestration, provider integration, validation, and evaluation logic shall remain in separate modules.
- **NFR-08 Portability:** The prototype shall run in a standard Python environment using documented dependencies.
- **NFR-09 Cost:** Language-model API use shall remain within the approved $25 cap.
- **NFR-10 Transparency:** The interface shall identify generated content as unverified and disclose the system's limitations.
