"""Unit 3 interface scaffold for the decision-reflection prototype."""

import streamlit as st

from modules.reflection import build_reflection_outline
from modules.safety_gate import assess_scope


st.set_page_config(page_title="Decision Reflection Prototype", page_icon="🧭")
st.title("Decision Reflection Prototype")
st.caption("Supports reflection; it does not choose for you.")

st.info(
    "Do not enter personal or confidential information. This prototype excludes "
    "medical, therapeutic, crisis, legal, and professional financial guidance."
)

consent = st.checkbox(
    "I understand the scope and will use a non-sensitive education, career, or workplace scenario."
)
scenario = st.text_area("Describe the decision you want to examine", max_chars=2000)

if st.button("Structure my reflection", disabled=not consent):
    assessment = assess_scope(scenario)
    if not assessment.allowed:
        st.error(assessment.message)
    elif not scenario.strip():
        st.warning("Enter a scenario before continuing.")
    else:
        st.subheader("Reflection outline")
        st.json(build_reflection_outline(scenario))
        st.warning(
            "Unit 3 scaffold only: language-model generation and output validation are implemented in later units."
        )
