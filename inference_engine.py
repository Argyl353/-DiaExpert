
# ==========================================
# DIAEXPERT - INFERENCE ENGINE
# Group E
# ==========================================

from knowledge_base import DIAGNOSTIC_KNOWLEDGE


def assess_patient(
    fasting_glucose=None,
    hba1c=None,
    random_glucose=None,
    ogtt=None,
    symptoms=None
):
    if symptoms is None:
        symptoms = []

    findings = []
    diabetes_range_tests = []
    prediabetes_tests = []

    # RULE 1: Fasting glucose

    if fasting_glucose is not None:
        if fasting_glucose >= 126:
            diabetes_range_tests.append("Fasting glucose")
            findings.append(
                "Fasting glucose is in the diabetes range."
            )
        elif fasting_glucose >= 100:
            prediabetes_tests.append("Fasting glucose")
            findings.append(
                "Fasting glucose is in the prediabetes range."
            )
        else:
            findings.append(
                "Fasting glucose is below the prediabetes threshold."
            )

    # RULE 2: HbA1c

    if hba1c is not None:
        if hba1c >= 6.5:
            diabetes_range_tests.append("HbA1c")
            findings.append(
                "HbA1c is in the diabetes range."
            )
        elif hba1c >= 5.7:
            prediabetes_tests.append("HbA1c")
            findings.append(
                "HbA1c is in the prediabetes range."
            )
        else:
            findings.append(
                "HbA1c is below the prediabetes threshold."
            )

    # RULE 3: Oral glucose tolerance test

    if ogtt is not None:
        if ogtt >= 200:
            diabetes_range_tests.append("2-hour OGTT")
            findings.append(
                "2-hour OGTT is in the diabetes range."
            )
        elif ogtt >= 140:
            prediabetes_tests.append("2-hour OGTT")
            findings.append(
                "2-hour OGTT is in the prediabetes range."
            )
        else:
            findings.append(
                "2-hour OGTT is below the prediabetes threshold."
            )

    # RULE 4: Random glucose with classic symptoms

    classic_symptoms = {
        "Excessive thirst",
        "Frequent urination",
        "Unexplained weight loss"
    }

    has_classic_symptoms = bool(
        classic_symptoms.intersection(symptoms)
    )

    if random_glucose is not None:
        if random_glucose >= 200 and has_classic_symptoms:
            diabetes_range_tests.append(
                "Random glucose with classic symptoms"
            )
            findings.append(
                "Random glucose meets the diabetes criterion "
                "with classic symptoms."
            )
        else:
            findings.append(
                "Random glucose alone does not establish "
                "the diagnostic criterion."
            )

    # RULE 5: Interpret laboratory findings

    if len(diabetes_range_tests) >= 2:
        assessment = "Multiple diabetes-range results detected."
        recommendation = (
            "Arrange prompt clinical evaluation. "
            "Two abnormal diagnostic results support "
            "diabetes diagnosis, subject to clinical review."
        )

    elif len(diabetes_range_tests) == 1:
        assessment = "One diabetes-range result detected."
        recommendation = (
            "Confirmatory testing and professional "
            "medical evaluation are required."
        )

    elif prediabetes_tests:
        assessment = "Prediabetes-range results detected."
        recommendation = (
            "Discuss the results with a healthcare professional "
            "and consider appropriate follow-up testing."
        )

    else:
        assessment = "No diabetes-range result identified."
        recommendation = (
            "This does not rule out diabetes. Seek medical "
            "evaluation if symptoms or concerns persist."
        )

    return {
        "assessment": assessment,
        "recommendation": recommendation,
        "findings": findings,
        "diabetes_range_tests": diabetes_range_tests,
        "prediabetes_tests": prediabetes_tests,
        "symptom_count": len(symptoms)
    }
