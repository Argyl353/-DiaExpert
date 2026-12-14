
import streamlit as st
import pandas as pd

from knowledge_base import (
    SYSTEM_NAME,
    PROJECT_TITLE,
    DIABETES_SYMPTOMS,
    RISK_FACTORS,
    PARTICIPANTS
)

from inference_engine import assess_patient

from database import (
    initialize_database,
    save_assessment,
    get_assessments
)

st.set_page_config(
    page_title="GROUP E CIVIL PROJECT",
    page_icon="🩺",
    layout="wide"
)

initialize_database()

st.title("🩺 GROUP E CIVIL PROJECT")
st.subheader(PROJECT_TITLE)
st.write("Developed by Group E - University of Delta, Agbor")

st.warning(
    "Educational expert system only. "
    "Not a substitute for professional medical diagnosis."
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Patient Assessment",
        "Assessment History",
        "About GROUP E CIVIL PROJECT",
        "Participants"
    ]
)

if page == "Patient Assessment":

    st.header("Patient Assessment")

    demo = st.checkbox(
        "I am using fictional demonstration data"
    )

    age = st.number_input(
        "Patient Age",
        min_value=18,
        max_value=120,
        value=25
    )

    st.subheader("Symptoms")

    symptoms = [
        symptom for symptom in DIABETES_SYMPTOMS
        if st.checkbox(symptom)
    ]

    st.subheader("Risk Factors")

    risk_factors = [
        risk for risk in RISK_FACTORS
        if st.checkbox(risk)
    ]

    st.caption(
        "Risk factors are collected for reference "
        "and do not determine the classification."
    )

    st.subheader("Laboratory Results")

    st.caption("Enter 0 if a test was not performed.")

    col1, col2 = st.columns(2)

    with col1:
        fasting = st.number_input(
            "Fasting Glucose (mg/dL)",
            min_value=0.0,
            value=0.0
        )

        hba1c = st.number_input(
            "HbA1c (%)",
            min_value=0.0,
            value=0.0
        )

    with col2:
        random = st.number_input(
            "Random Glucose (mg/dL)",
            min_value=0.0,
            value=0.0
        )

        ogtt = st.number_input(
            "2-Hour OGTT (mg/dL)",
            min_value=0.0,
            value=0.0
        )

    if st.button("Assess Patient"):

        if not any([fasting, hba1c, random, ogtt]):
            st.warning("Please enter at least one test result.")

        else:
            result = assess_patient(
                fasting_glucose=fasting or None,
                hba1c=hba1c or None,
                random_glucose=random or None,
                ogtt=ogtt or None,
                symptoms=symptoms
            )

            st.subheader("Assessment Result")

            st.info(result["assessment"])

            st.subheader("Clinical Findings")

            for finding in result["findings"]:
                st.write("- " + str(finding))

            st.write("Symptoms reported:", len(symptoms))

            st.subheader("Recommendation")
            st.write(result["recommendation"])

            if demo and st.secrets.get("enable_demo_storage", False):
                save_assessment(
                    age,
                    fasting or None,
                    hba1c or None,
                    random or None,
                    ogtt or None,
                    symptoms,
                    result["assessment"]
                )

                st.success(
                    "Demonstration record saved to database."
                )

            else:
                st.caption(
                    "Assessment was not saved for privacy."
                )

elif page == "Assessment History":

    st.header("Assessment History")

    st.info("This database is for fictional demonstration records only.")

    records = get_assessments()

    if records:

        df = pd.DataFrame(
            records,
            columns=[
                "ID",
                "Age",
                "Fasting Glucose",
                "HbA1c",
                "Random Glucose",
                "OGTT",
                "Symptoms",
                "Assessment",
                "Date"
            ]
        )

        st.dataframe(df, use_container_width=True)

        st.metric("Total Assessments", len(records))

    else:
        st.info("No assessment records available.")

elif page == "About GROUP E CIVIL PROJECT":

    st.header("About GROUP E CIVIL PROJECT")

    st.write("""
    GROUP E CIVIL PROJECT is a rule-based expert system developed
    to assess diabetes-related laboratory results
    and symptoms.
    """)

    st.subheader("System Components")

    st.markdown("""
    - Knowledge Base
    - Inference Engine
    - User Interface
    - SQLite Database
    """)

    st.subheader("Technologies Used")

    st.markdown("""
    - Python
    - Streamlit
    - Pandas
    - SQLite
    """)

    st.subheader("Limitations")

    st.write("""
    GROUP E CIVIL PROJECT is an educational prototype.
    Its results require professional medical
    interpretation. Cloud database records may
    be lost when the application restarts.
    """)

elif page == "Participants":

    st.header("Group E Participants")

    st.table(pd.DataFrame(PARTICIPANTS))

st.divider()

st.caption(
    "GROUP E CIVIL PROJECT | Group E | University of Delta, Agbor"
)
