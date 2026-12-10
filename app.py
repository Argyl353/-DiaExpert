
import streamlit as st

from knowledge_base import (
    SYSTEM_NAME,
    PROJECT_TITLE,
    DIABETES_SYMPTOMS,
    RISK_FACTORS,
    PARTICIPANTS
)
from inference_engine import assess_patient


st.set_page_config(
    page_title=SYSTEM_NAME,
    page_icon="🩺",
    layout="centered"
)

st.title("🩺 DiaExpert")
st.subheader(PROJECT_TITLE)

st.info(
    "This expert system provides a preliminary assessment "
    "based on reported symptoms and laboratory results. "
    "It does not replace professional medical diagnosis."
)

st.divider()

st.header("Patient Information")

age = st.number_input(
    "Patient's age",
    min_value=18,
    max_value=120,
    value=25
)

st.header("Symptoms")

st.write("Select the symptoms experienced by the patient:")

symptoms = []

for symptom in DIABETES_SYMPTOMS:
    if st.checkbox(symptom):
        symptoms.append(symptom)

st.header("Risk Factors")

risk_factors = []

for factor in RISK_FACTORS:
    if st.checkbox(factor):
        risk_factors.append(factor)

st.header("Laboratory Test Results")

st.caption("Enter available results. Leave a field at 0 if no result is available.")

fasting = st.number_input(
    "Fasting blood glucose (mg/dL)",
    min_value=0.0,
    max_value=1000.0,
    value=0.0
)

hba1c = st.number_input(
    "HbA1c (%)",
    min_value=0.0,
    max_value=30.0,
    value=0.0
)

random = st.number_input(
    "Random blood glucose (mg/dL)",
    min_value=0.0,
    max_value=1000.0,
    value=0.0
)

ogtt = st.number_input(
    "2-hour OGTT (mg/dL)",
    min_value=0.0,
    max_value=1000.0,
    value=0.0
)

st.divider()

if st.button("Assess Patient", type="primary"):

    if fasting == 0 and hba1c == 0 and random == 0 and ogtt == 0:
        st.warning("Please enter at least one laboratory test result.")

    else:
        result = assess_patient(
            fasting_glucose=fasting if fasting > 0 else None,
            hba1c=hba1c if hba1c > 0 else None,
            random_glucose=random if random > 0 else None,
            ogtt=ogtt if ogtt > 0 else None,
            symptoms=symptoms
        )

        st.header("Assessment Results")

        st.subheader(result["assessment"])

        st.write("**Findings:**")

        if result["findings"]:
            for finding in result["findings"]:
                st.write(f"- {finding}")

        st.write("**Tests in diabetes range:**")

        if result["diabetes_range_tests"]:
            for test in result["diabetes_range_tests"]:
                st.write(f"- {test}")
        else:
            st.write("None identified.")

        st.write("**Tests in prediabetes range:**")

        if result["prediabetes_tests"]:
            for test in result["prediabetes_tests"]:
                st.write(f"- {test}")
        else:
            st.write("None identified.")

        st.info(result["recommendation"])

        st.caption(
            f"Symptoms selected: {result['symptom_count']} | "
            f"Risk factors selected: {len(risk_factors)}"
        )

st.divider()

st.header("Project Participants")
st.write("Group E")

st.table({
    "S/N": list(range(1, len(PARTICIPANTS) + 1)),
    "Name": [person[0] for person in PARTICIPANTS],
    "Registration Number": [person[1] for person in PARTICIPANTS]
})

st.caption("Development of an Expert System for Diabetes Diagnosis")
