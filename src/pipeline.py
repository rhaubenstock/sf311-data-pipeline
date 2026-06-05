from .extract import extract_cases
from .transform import add_case_duration_column
from .qc import has_positive_duration_column
from .schema import CaseSchema, ProcessedCaseSchema, QcOutputSchema
import time

def run_pipeline():
    print('starting testing pipeline')
    start_time = time.time()
    cases = extract_cases()
    transformed_cases = add_case_duration_column(cases)
    qc_results = has_positive_duration_column(transformed_cases)
    print(qc_results.head())
    end_time = time.time()
    print(f'Pipeline completed in {end_time - start_time} seconds')
    print('finished testing pipeline')

if __name__ == "__main__":
    run_pipeline()