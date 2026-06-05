from pandera.typing import DataFrame
import pandas as pd
import datetime

from .schema import CaseSchema
from .constants import INPUT_DATA_PATH


def extract_cases() -> DataFrame[CaseSchema]:
    cases = pd.read_csv(INPUT_DATA_PATH)
    cases[CaseSchema.Opened] = pd.to_datetime(cases[CaseSchema.Opened])
    cases[CaseSchema.Closed] = pd.to_datetime(cases[CaseSchema.Closed])
    return cases
