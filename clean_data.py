import os
import pandas as pd

def clean_numeric_column(series):
    """
    Cleans string representation of numbers (removes quotes, dollar signs, commas)
    and converts the column to numeric type.
    """
    if not pd.api.types.is_numeric_dtype(series):
        cleaned = series.astype(str)
        # Remove extra quotes, spaces, currency symbols, commas
        cleaned = cleaned.str.replace('"', '', regex=False)
        cleaned = cleaned.str.replace("'", '', regex=False)
        cleaned = cleaned.str.replace('$', '', regex=False)
        cleaned = cleaned.str.replace(',', '', regex=False)
        cleaned = cleaned.str.strip()
        # Convert to numeric (coercing errors to NaN)
        return pd.to_numeric(cleaned, errors='coerce')
    return series

def main():
    raw_path = 'data/raw/unclean_data.csv'
    cleaned_dir = 'data/cleaned'
    cleaned_path = os.path.join(cleaned_dir, 'cleaned_data.csv')
    
    print("=== Data Cleaning Pipeline ===")
    print(f"Loading raw data from: {raw_path}")
    
    # 1. Load data
    try:
        with open(raw_path, 'r', encoding='utf-8', errors='ignore') as f:
            df = pd.read_csv(f)
    except Exception as e:
        df = pd.read_csv(raw_path, encoding='latin1')

    
    # Capture initial metrics
    initial_rows = len(df)
    initial_nulls = df.isnull().sum().sum()
    initial_duplicates = df.duplicated().sum()
    
    print(f"Initial shape: {df.shape}")
    print(f"Initial missing values: {initial_nulls}")
    print(f"Initial duplicate rows: {initial_duplicates}\n")
    
    # 2. Standardize column names (lowercase & stripped)
    print("Standardizing column headers...")
    df.columns = df.columns.str.strip().str.lower()
    
    # 3. Handle duplicate columns
    # Pandas automatically renames duplicate column headers by appending .1, .2, etc.
    # Let's remove any columns with suffix .1, .2, etc. (like 'title_year.1')
    duplicate_cols = [col for col in df.columns if col.endswith('.1') or '.1' in col]
    if duplicate_cols:
        print(f"Dropping duplicate columns: {duplicate_cols}")
        df = df.drop(columns=duplicate_cols)
    
    # 4. Clean text fields (specifically 'movie_title')
    print("Cleaning movie titles (removing encoding artifacts)...")
    if 'movie_title' in df.columns:
        df['movie_title'] = df['movie_title'].astype(str)
        # Remove trailing question mark artifacts
        df['movie_title'] = df['movie_title'].str.rstrip('?')
        df['movie_title'] = df['movie_title'].str.strip()
    
    # 5. Clean numeric fields (removing quotes/formatting issues)
    print("Cleaning and formatting numeric columns...")
    for col in df.columns:
        if col != 'movie_title':
            df[col] = clean_numeric_column(df[col])
            
    # 6. Deduplicate rows
    print("Removing duplicate rows...")
    df = df.drop_duplicates()
    
    # 7. Impute missing values
    print("Handling missing values (filling numeric with median, text with 'unknown')...")
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            # If the entire column is null, fill with 0, else median
            median_val = df[col].median()
            if pd.isna(median_val):
                df[col] = df[col].fillna(0)
            else:
                df[col] = df[col].fillna(median_val)
            # Convert float to int where applicable (e.g. counts, years)
            # only if there are no decimal points in non-nulls
            try:
                if (df[col] % 1 == 0).all():
                    df[col] = df[col].astype(int)
            except Exception:
                pass
        else:
            df[col] = df[col].fillna('unknown')
            
    # Capture final metrics
    final_rows = len(df)
    final_nulls = df.isnull().sum().sum()
    final_duplicates = df.duplicated().sum()
    
    print("\n=== Cleaning Summary ===")
    print(f"Final shape: {df.shape}")
    print(f"Final missing values: {final_nulls}")
    print(f"Final duplicate rows: {final_duplicates}\n")
    
    # Ensure output directory exists
    os.makedirs(cleaned_dir, exist_ok=True)
    
    # 8. Export clean dataset
    print(f"Exporting cleaned dataset to: {cleaned_path}")
    df.to_csv(cleaned_path, index=False)
    print("Export complete!")
    
    # Print comparison table for README
    print("\nBefore vs After Metrics:")
    print(f"| Metric | Before | After |")
    print(f"|--------|--------|-------|")
    print(f"| Rows | {initial_rows} | {final_rows} |")
    print(f"| Missing values | {initial_nulls} | {final_nulls} |")
    print(f"| Duplicates | {initial_duplicates} | {final_duplicates} |")

if __name__ == '__main__':
    main()
