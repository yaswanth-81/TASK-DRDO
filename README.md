# TASK-DRDO

Collection of two small Python utilities used for demonstrations and automation.

## Project Overview

This repository contains two independent tasks created for automation and desktop integration experiments:

- Task 1 — Comparison of Two Excel Sheets: `compare_students.py` compares student records across two Excel files and reports differences.
- Task 2 — Invoking the Windows application: `invoke.py` demonstrates launching and interacting with a Windows application from Python.

## Files

- TASK 1(Comparison of Two Excel Sheets)/compare_students.py — Compare rows between two Excel workbooks and produce a summary report.
- TASK 2(Invoking the Windows application)/invoke.py — Example script to launch/automate a Windows application.

## Prerequisites

- Python 3.8 or newer
- pip

Optional (used by `compare_students.py`):

- `pandas` and `openpyxl` for reading and comparing Excel files

Install dependencies with:

```bash
pip install pandas openpyxl
```

## Usage

Task 1 — Compare Excel sheets

1. Place two Excel files in the same folder or provide absolute paths.
2. Run the script:

```bash
python "TASK 1(Comparison of Two Excel Sheets)/compare_students.py" path/to/file1.xlsx path/to/file2.xlsx
```

The script will print a summary of differences and may write an output report depending on implementation.

Task 2 — Invoke Windows application

Run the launcher script (may require adjustments for the target application path):

```bash
python "TASK 2(Invoking the Windows application)/invoke.py"
```

This script demonstrates starting an application and can be extended to automate GUI actions.

## Notes

- The two tasks are independent; no shared modules are required.
- Review and update script paths and application names before running on your machine.

## Contributing

Small fixes, README improvements, and usage clarifications are welcome. Open an issue or submit a PR.

## License

This repository does not include a license file. If you intend public distribution, consider adding a license (for example, MIT).

## Author

Created by Yaswanth — repository owner: https://github.com/yaswanth-81/TASK-DRDO

