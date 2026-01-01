import pandas as pd
from utils import z_score

def process_school_dataset(df):
    features = {}

    # Direct
    features["age"] = df["Ageinyears"]
    features["bmi"] = df["BMI"]

    psc_internal = df["PSC_Internalizing"]
    psc_external = df["PSC_Externalizing"]
    psc_total = df["PSC_Total"]
    scas_total = df["SCAS_Total"]

    # Engineered
    features["behavioral_dysregulation"] = z_score(psc_external - psc_internal)
    features["psychological_distress"] = z_score(0.7 * scas_total + 0.3 * psc_internal)

    features["screen_exposure"] = z_score(psc_total)
    features["age_context"] = z_score(df["Ageinyears"])

    # Not present here
    features["sleep_recovery"] = 0
    features["resilience_buffer"] = 0
    features["lifestyle_balance"] = z_score(df["BMI"])

    return pd.DataFrame(features)
