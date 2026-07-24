# ==========================
# House Price Prediction
# Step 1 - Load Dataset
# ==========================

# Import pandas library
import pandas as pd

print("=" * 50)
print("HOUSE PRICE PREDICTION PROJECT")
print("=" * 50)

# Load the dataset
try:
    df = pd.read_csv("downloads/Housing.csv")

    print("\n✅ Dataset Loaded Successfully!\n")

    # Display first 5 rows
    print("First 5 Rows")
    print("-" * 50)
    print(df.head())

    # Shape of dataset
    print("\nDataset Shape")
    print("-" * 50)
    print(df.shape)

    # Column names
    print("\nColumn Names")
    print("-" * 50)
    print(df.columns)

    # Dataset information
    print("\nDataset Information")
    print("-" * 50)
    print(df.info())

    # Missing values
    print("\nMissing Values")
    print("-" * 50)
    print(df.isnull().sum())

    # Summary statistics
    print("\nSummary Statistics")
    print("-" * 50)
    print(df.describe())

except FileNotFoundError:
    print("❌ Error: Housing.csv not found!")
    print("Make sure the file is inside the dataset folder.")

except Exception as e:
    print(f"❌ Error: {e}")