import numpy as np

def z_score(series):
    return (series - series.mean()) / (series.std() + 1e-6)

def normalize_01(series):
    return (series - series.min()) / (series.max() - series.min() + 1e-6)

def safe_divide(a, b):
    return a / (b + 1e-6)
