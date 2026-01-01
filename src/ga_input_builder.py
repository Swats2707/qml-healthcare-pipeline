def build_ga_input(df):
    return df[
        [
            "screen_exposure",
            "sleep_recovery",
            "psychological_distress",
            "behavioral_dysregulation",
            "resilience_buffer",
            "lifestyle_balance",
            "age_context",
        ]
    ]
