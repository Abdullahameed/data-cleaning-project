# Movie Dataset Cleaning & Preparation Pipeline

A professional data engineering pipeline built to ingest, clean, and standardize a messy raw movie dataset containing encoding artifacts, duplicate columns, duplicate rows, incorrect numeric formatting, and missing value entries.

## Project Structure

```text
data-cleaning-project/
├── data/
│   ├── raw/           ← Original messy dataset (unclean_data.csv)
│   └── cleaned/       ← Standardized output (cleaned_data.csv)
├── clean_data.py      ← Fully automated Python cleaning script
├── requirements.txt   ← Project dependencies
└── README.md          ← Project overview and before vs after metrics
```

## Data Quality Issues Addressed

The raw dataset (`data/raw/unclean_data.csv`) contained the following issues:
1. **Encoding Errors**: Trailing character artifacts at the end of text strings (e.g. `Avatar?` decoded into encoding artifacts).
2. **Duplicate Columns**: Two columns labeled `title_year` representing identical or redundant information.
3. **Duplicate Rows**: Duplicated observations (e.g. identical rows for `Avengers: Age of Ultron`).
4. **Formatting Inconsistencies**: Mixed casings (`DIRECTOR_facebook_likes`, `duration`, `Cast_Total_facebook_likes`) and string quotes wrapped around numeric values (e.g. `"""475"""` for John Carter's director likes).
5. **Missing Values**: Empty records across multiple critical fields (e.g. missing `director_facebook_likes`, `duration`, and `facenumber_in_poster`).

## Cleaning Methodology

The automated pipeline in `clean_data.py` performs the following operations:
1. **Robust Ingestion**: Opens the raw file using UTF-8 with an `ignore` handler to bypass and remove encoding artifacts from movie titles.
2. **Schema Standardization**: Strips and converts all headers to lowercase, and drops duplicate columns (removing pandas-suffixed columns like `title_year.1`).
3. **Text Scrubbing**: Cleans the `movie_title` column by stripping any trailing question marks or whitespace.
4. **Numeric Cleaning**: Dynamically parses object/string columns containing numeric values (stripping double quotes, dollar signs, and commas) and converts them to floats/ints.
5. **Deduplication**: Removes duplicate rows, keeping only unique records.
6. **Smart Imputation**: Imputes missing values by applying the median value for numeric fields and `'unknown'` for categorical columns.

## Before vs After Metrics

| Metric | Before | After |
| :--- | :--- | :--- |
| **Rows (Observations)** | 14 | 13 |
| **Columns (Features)** | 16 | 15 |
| **Missing Values (Nulls)** | 21 | 0 |
| **Duplicate Rows** | 1 (Avengers duplicate) | 0 |
| **Formatting Errors** | Multiple (e.g., `"""475"""`) | 0 (fully parsed numeric value: `475.0`) |

### Sample Data Comparison (Raw vs Cleaned)

#### Raw Messy Data Sample (Selected Columns)
| movie_title | duration | DIRECTOR_facebook_likes | facenumber_in_poster | budget | title_year |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Avatar? | 178 | 10 | *[null]* | 237000000 | 2009 |
| Pirates of the Caribbean: At World's End? | *[null]* | 563 | *[null]* | 300000000 | 2007 |
| John Carter? | 132 | `"""475"""` | 1 | 263700000 | 2012 |
| Batman v Superman: Dawn of Justice? | 183 | *[null]* | *[null]* | 250000000 | 2016 |

#### Cleaned Data Sample (Selected Columns)
| movie_title | duration | director_facebook_likes | facenumber_in_poster | budget | title_year |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Avatar | 178 | 10 | 1.5 | 237000000 | 2009 |
| Pirates of the Caribbean: At World's End | 152 | 563 | 1.5 | 300000000 | 2007 |
| John Carter | 132 | 475 | 1.0 | 263700000 | 2012 |
| Batman v Superman: Dawn of Justice | 183 | 282 | 1.5 | 250000000 | 2016 |


## How to Run

1. **Set up a Virtual Environment**:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate   # On Windows
   # source .venv/bin/activate  # On macOS/Linux
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Cleaning Pipeline**:
   ```bash
   python clean_data.py
   ```
