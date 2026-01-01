import pandas as pd
from utils import normalize_01, safe_divide

RECOMMENDED_SLEEP = 8.0

def process_sleep_dataset(df):
    features = {}

    screen = df["screentime"]
    sleep = df["sleep_duration"]
    quality = df["sleep_rating"]

    sleep_debt = RECOMMENDED_SLEEP - sleep
    sleep_debt[sleep_debt < 0] = 0

    features["screen_exposure"] = normalize_01(screen)
    features["sleep_recovery"] = normalize_01(
        sleep * quality - sleep_debt
    )

    features["psychological_distress"] = 0
    features["behavioral_dysregulation"] = 0
    features["resilience_buffer"] = normalize_01(quality)
    features["lifestyle_balance"] = normalize_01(
        safe_divide(screen, sleep)
    )
    features["age_context"] = 0

    return pd.DataFrame(features)
