import pandas as pd
from feature_engineering.dataset1_school import process_school_dataset
from feature_engineering.dataset2_sleep import process_sleep_dataset
from feature_engineering.dataset3_digital_diet import process_digital_diet_dataset
from ga_input_builder import build_ga_input

df1 = process_school_dataset(
    pd.read_csv("data/school_children_screentime.csv")
)
df2 = process_sleep_dataset(
    pd.read_csv("data/GroupHealth_SleepScreen.csv")
)
df3 = process_digital_diet_dataset(
    pd.read_csv("data/digital_diet_mental_health.csv")
)

ga_df = pd.concat([df1, df2, df3], axis=0).reset_index(drop=True)

ga_df.to_csv("outputs/ga_inputs/ga_feature_matrix.csv", index=False)
