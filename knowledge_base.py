
# ==========================================
# DIAEXPERT - KNOWLEDGE BASE
# Group E
# Diabetes Diagnosis Expert System
# ==========================================

SYSTEM_NAME = "GROUP E CIVIL PROJECT"

PROJECT_TITLE = (
    "Development of an Expert System "
    "for Diabetes Diagnosis"
)

# Diagnostic thresholds for non-pregnant adults.
# Glucose values are measured in mg/dL.

DIAGNOSTIC_KNOWLEDGE = {
    "fasting_glucose": {
        "normal": (0, 99),
        "prediabetes": (100, 125),
        "diabetes": 126
    },

    "hba1c": {
        "normal": 5.7,
        "prediabetes": (5.7, 6.4),
        "diabetes": 6.5
    },

    "ogtt": {
        "normal": 140,
        "prediabetes": (140, 199),
        "diabetes": 200
    },

    "random_glucose": {
        "diabetes": 200
    }
}

# Common symptoms of diabetes.

DIABETES_SYMPTOMS = [
    "Excessive thirst",
    "Frequent urination",
    "Unexplained weight loss",
    "Unusual fatigue",
    "Blurred vision"
]

# Risk factors associated with type 2 diabetes.

RISK_FACTORS = [
    "Family history of diabetes",
    "Physical inactivity",
    "Overweight or obesity",
    "History of high blood pressure",
    "History of gestational diabetes"
]

# Project participants.

PARTICIPANTS = [
    ("OBI-OKPOR PROMISE", "ENG2413033"),
    ("OBIKA CHIBUZOR DESTINY", "ENG2413031"),
    ("OBINODU VICTOR AKACHUKWU", "ENG2413032"),
    ("ODUAH DAVID CHUKWUKA", "ENG2413040"),
    ("ODUAH VICTOR", "ENG2415563"),
    ("OGUNGBE OREVAOGHENHE", "ENG2308125"),
    ("OHWOJEROH OGHENEKARO PRINCE", "ENG2413054"),
    ("OHWONIGHO IGBUNU ERHUVWUOGHENE", "ENG2413055"),
    ("OJEBO VICTOR OGECHUKWU", "ENG2413056"),
    ("OJITE FAVOUR OGHENERUKEVWE", "ENG2413058")
]
