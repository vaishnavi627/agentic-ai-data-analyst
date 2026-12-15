from tools.dataset_tools import make_dataset_tools
from tools.pandas_tools import make_pandas_tools
from tools.statistics_tools import make_statistics_tools

def build_tools(df):
    """Return only approved tools bound to this uploaded DataFrame."""
    return (
        make_dataset_tools(df)
        + make_pandas_tools(df)
        + make_statistics_tools(df)
    )
