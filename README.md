# Data Cleaning Toolkit

Simple Python toolkit to clean and standardize Excel and CSV files.

## Features

* Load multiple CSV files
* Load multiple Excel files
* Merge files automatically
* Remove duplicate records
* Trim leading and trailing spaces
* Convert text to uppercase
* Standardize NULL values
* Remove empty rows
* Generate cleaning report
* Export cleaned data to Excel

## Project Structure

```text
Data-Cleaning-Toolkit/
│
├── data_raw/
│   ├── sales_1.xlsx
│   ├── sales_2.csv
│
├── output/
│   ├── final_cleaning.xlsx
│   ├── report_cleaning.txt
│
├── main.py
├── requirements.txt
└── README.md
```

## Installation

Clone repository:

```bash
git clone https://github.com/muhfizh/Data-Cleaning-Toolkit.git
cd Data-Cleaning-Toolkit
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Requirements

```text
pandas
openpyxl
```

## Usage

Place your Excel or CSV files inside:

```text
data_raw/
```

Run:

```bash
python main.py
```

## Output

Cleaned data:

```text
output/final_cleaning.xlsx
```

Cleaning report:

```text
output/report_cleaning.txt
```

## Cleaning Rules

### Text Standardization

Before:

| Customer |
| -------- |
| jakarta  |
| Jakarta  |
| JAKARTA  |

After:

| Customer |
| -------- |
| JAKARTA  |
| JAKARTA  |
| JAKARTA  |

### Remove Duplicate

Before:

| Customer |
| -------- |
| BUDI     |
| BUDI     |

After:

| Customer |
| -------- |
| BUDI     |

### NULL Standardization

The following values are treated as NULL:

```text
NULL
N/A
-
(empty string)
```

### Empty Row Removal

Rows containing only NULL values will be removed automatically.

## Example Report

```text
===== CLEANING REPORT =====
Rows Before         : 1000
Duplicate Removed   : 150
Empty Rows Removed  : 25
Rows After Cleaning : 825
==========================
```

## Future Improvements

* CSV export option
* Config file support
* Database loader
* AI-assisted data cleaning
* Data validation rules

## License

MIT License
