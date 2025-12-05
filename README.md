# ism2411-data-cleaning-copilot
This project cleans a messy sales data file using Python and pandas. 
The script loads the original CSV file, fixes common issues in the data, and saves a new clean version.

The cleaning includes: 
- Fixing messy column names
- Removing extra spaces from product and category names 
- Removing rows with missing price or quantity
- Removing rows with negative price or quantity

## Project Files
- `data/raw/sales_data_raw.csv` - original messy data file  
- `data/processed/sales_data_clean.csv` – cleaned data created by the script
- `src/data_cleaning.py` – Python script that does all the cleaning  
- `reflection.md` – explains how I used Copilot, what I edited, and what I learned

## How to Run the Project

Make sure Python and pandas are installed on your system.  
From the main project folder, run:

```bash
python3 src/data_cleaning.py
```
The cleaned file will be saved to data/processed/sales_data_clean.csv




