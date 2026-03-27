import pandas as pd

def clean_column(series):
    median = series.median()
    cleaned = series.fillna(median)
    return cleaned

def compute_revenue(quantity, price):
    revenue = quantity * price
    return revenue