from pandera.typing import DataFrame

from .schema import CaseSchema as CS
from .schema import ProcessedCaseSchema as PCS
from .schema import QcOutputSchema

def has_positive_duration_column(df: DataFrame[PCS]) -> DataFrame[QcOutputSchema]:
    df[QcOutputSchema.DurationPositive] = df[PCS.Duration] > 0
    return df