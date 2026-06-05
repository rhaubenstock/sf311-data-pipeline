# schema.py

import pandera.pandas as pa

class CaseSchema(pa.DataFrameModel):
    """Input dataset schema for 311 SF Cases.
    """

    class Config:
        strict = False # False for testing, can set to True for production to enforce strict schema validation
    
    CaseID: pa.typing.Series[str] = pa.Field(
        nullable=False,
        coerce=True,
        unique=True,
        description="Unique 311 case/request identifier.",
    )
    Opened: pa.typing.Series[pa.Timestamp] = pa.Field(
        nullable=False,
        coerce=True,
        description="Timestamp when the 311 case was opened.",
    )
    Closed: pa.typing.Series[pa.Timestamp] = pa.Field(
        nullable=True,
        coerce=True,
        description="Timestamp when the 311 case was closed. Nullable for open cases.",
    )
    Updated: pa.typing.Series[pa.Timestamp] = pa.Field(
        nullable=True,
        coerce=True,
        description="Timestamp when the 311 case was last updated.",
    )
    Status: pa.typing.Series[str] = pa.Field(
        nullable=False,
        coerce=True,
        description="Current case status, such as Open or Closed.",
    )


class ProcessedCaseSchema(CaseSchema):
    Duration: pa.typing.Series[float] = pa.Field(
        nullable=True,
        coerce=True,
        description="Duration of the case in hours, calculated from Opened and Closed timestamps.",
    )

class QcOutputSchema(CaseSchema):
    """Schema for QC output results.
    """
    CaseID: pa.typing.Series[str] = pa.Field(
        nullable=False,
        coerce=True,
        description="Unique 311 case/request identifier.",
    )
    DurationPositive: pa.typing.Series[bool] = pa.Field(
        nullable=False,
        coerce=True,
        description="Boolean indicating whether the case duration is positive.",
    )