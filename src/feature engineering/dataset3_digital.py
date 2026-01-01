import pandas as pd
from utils import z_score

def process_digital_diet_dataset(df):
    features = {}

    anxiety = df["weekly_anxiety_score"]
    depression = df["weekly_depression_score"]
    screen = df["daily_screen_time_hours"]
    mindfulness = df["mindfulness_minutes_per_day"]

    distress = z_score(anxiety + depression)

    features["screen_exposure"] = z_score(screen)
    features["psychological_distress"] = distress
    features["resilience_buffer"] = z_score(mindfulness - distress)
    features["sleep_recovery"] = 0
    features["behavioral_dysregulation"] = 0
    features["lifestyle_balance"] = z_score(df["mental_health_score"])
    features["age_context"] = z_score(df["age"])

    return pd.DataFrame(features)
