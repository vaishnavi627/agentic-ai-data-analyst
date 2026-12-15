import pandas as pd
from services.dataset_service import profile_dataset

def test_profile_dataset():
    df = pd.DataFrame({"team": ["A", "B"], "score": [10, None]})
    profile = profile_dataset(df)
    assert profile["row_count"] == 2
    assert profile["column_count"] == 2
    assert profile["missing_values"]["score"] == 1
