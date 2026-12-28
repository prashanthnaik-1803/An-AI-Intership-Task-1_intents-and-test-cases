## Validation and Testing

A Python validation script (`validation/validate_input.py`) was created to check CSV input files for basic data quality issues.

The script checks whether the input file exists, is empty, contains the required columns, has data rows, and includes a non-empty question field.

Three test cases were executed to verify the validator.

### T01 – Normal Input

- **Input:** `original_inputs/practice-data.csv`
- **Expected result:** Valid input is accepted and the records are read successfully.
- **Observed result:** `PASS: Input is valid. 24 records found.`
- **Test status:** PASS

### T02 – Empty Input

- **Input:** `validation/T02_empty_input.csv`
- **Expected result:** The validator detects an empty input file and rejects it.
- **Observed result:** `FAIL: Input file is empty.`
- **Test status:** PASS

### T03 – Missing Required Question

- **Input:** `validation/T03_invalid_input.csv`
- **Expected result:** The validator detects a missing question field and rejects the record.
- **Observed result:** `FAIL: Question is empty at row 2.`
- **Test status:** PASS

In T02 and T03, the validator's `FAIL` output is the expected behavior because the input files are invalid. The test cases passed because the validator correctly detected and rejected those inputs.

The tests were executed manually using the Python validation script in the VS Code terminal. The observed terminal outputs were recorded for verification.

Evidence screenshots for T01, T02, and T03 are stored in the `validation/` folder.
