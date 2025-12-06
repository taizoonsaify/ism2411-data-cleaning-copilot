"""
This script cleans a messy sales dataset.
It loads the raw data, fixes simple issues, and saves a cleaned file. 
"""
import pandas as pd 

# This function loads the raw data from a CSV file into pandas DataFrame.
def load_data(file_path):
    """
    Reads the CSV file from the given file path and returns a pandas DataFrame.
    """
    try:
        df = pd.read_csv(file_path)
        print(f"Data loaded successfully from {file_path}")
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

# This function standardizes and cleans column names.
def clean_column_names(df):
    """
    Makes column names lowercase, removes spaces, and replaces spaces with underscores.
    """
    df = df.copy()
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

    # Clean product names: remove extra space and fix capitalization
    if "prodname" in df.columns:
        df["prodname"] = df["prodname"].astype(str).str.strip().str.title().str.replace(r"\s+", " ", regex=True)

    # Clean category names: remove extra space and quotes and fix capitalization
    if "category" in df.columns:
        df["category"] = df["category"].astype(str).str.strip().str.title().str.replace(r"\s+", " ", regex=True).str.replace('"', '')

    return df

# This function handles missing values for price and quantity in the DataFrame.
def handle_missing_values(df):
    """ 
    Converts price and quantity to numbers and removes rows with missing or invalid values.
    """
    df = df.copy()
    # Convert price and quantity to numeric, forcing errors to NaN
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    df['qty'] = pd.to_numeric(df['qty'], errors='coerce')

    # Drop rows with NaN in price or quantity
    df = df.dropna(subset=['price', 'qty'])

    return df

# This function removes rows with negative price or quantity.
def remove_invalid_rows(df):
    """
    Removes rows where price or quantity is negative.
    """
    df = df.copy()
    df = df[(df['price'] >= 0) & (df['qty'] >= 0)]
    return df   



if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)
    df_clean.to_csv(cleaned_path, index=False)
    print("Cleaning complete. First few rows:")
    print(df_clean.head())

