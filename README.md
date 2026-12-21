# Rule-Based Order Validator

A Python command-line tool that validates daily order records for Nile Gadgets, rejects malformed entries with clear reasons, and prints a summary report.

## How to Run

```bash
python main.py
```

## Expected Output

```text
--- Nile Gadgets Order Report ---
Orders checked: 10
Valid count: 5
Rejected count: 5
Paid revenue: 399.5
Valid orders per status: paid 2 / shipped 1 / pending 1 / cancelled 1
Valid orders per size: large 1 / medium 1 / small 3

Rejected orders:
- B003: Invalid quantity: 0 (must be greater than 0)
- B004: invalid literal for int() with base 10: 'three'
- B006: missing field 'price'
- B007: Invalid price: -10.0 (must be greater than 0)
- B008: Invalid status: 'refunded'
```

## Project Files

* `validator.py`: Contains `validate_order()`, `classify_order()`, and `summarize()` for data normalization, rule enforcement, and aggregation.
* `main.py`: Runs the validation loop over the 10 sample orders, catches `ValueError` and `KeyError` exceptions, and prints the summary report.
* `checks.py`: Runs five hand-calculated test cases to verify the validation, classification, and summary functions.
* `README.md`: Documents the project purpose, usage instructions, expected output, and debugging notes.
* `.gitignore`: Excludes `__pycache__/`, `.venv/`, and `.env` from Git version control.

## Debugging Note

While testing `main.py`, I encountered an `AttributeError: module 'validator' has no attribute 'summarize'`. By reading the traceback from the bottom up to check the exact line number, I realized `validator.py` had unsaved changes after adding the `summarize` function. Saving `validator.py` and re-running `main.py` resolved the issue and produced the full report.

## AI Assistance Disclosure

An AI assistant was used to clarify assignment requirements, troubleshoot environment setup, and review code structure.
