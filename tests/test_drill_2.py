import pandas as pd
import numpy as np
from drill_functions import clean_column, compute_revenue

def test_clean_column():
    s = pd.Series([1, 2, None, 4])
    result = clean_column(s)

    # تأكد ما في NaN
    assert not result.isna().any()

    # تأكد القيمة الصح (median = 2)
    assert result.iloc[2] == 2

def test_compute_revenue():
    quantity = pd.Series([1, 2, 3])
    price = pd.Series([10, 20, 30])

    result = compute_revenue(quantity, price)

    expected = pd.Series([10, 40, 90])

    assert result.equals(expected)
