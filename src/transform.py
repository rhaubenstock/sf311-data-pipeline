from pandera.typing import DataFrame

from src.schema import CaseSchema as CS
from src.schema import ProcessedCaseSchema as PCS

import datetime as dt

def add_case_duration_column(df: DataFrame[CS]) -> DataFrame[PCS]:
    df[PCS.Duration] = (df[PCS.Closed] - df[PCS.Opened]).dt.total_seconds() / 3600
    return df