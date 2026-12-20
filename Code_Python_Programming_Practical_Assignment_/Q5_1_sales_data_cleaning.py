# Name: Nitish Kumar
# Roll Number: 10912
# Unit: 5
# Question Number: 5.1

import os
import random
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_FILE = os.path.join(BASE_DIR, "sales_raw.csv")
CLEAN_FILE = os.path.join(BASE_DIR, "sales_cleaned.csv")


def create_sample_data():
    random.seed(10912)

    products = {
        "Laptop": 55000,
        "Mobile": 18000,
        "Tablet": 25000,
        "Headphones": 2500,
        "Smartwatch": 8000,
        "Keyboard": 1200
    }

    regions = ["North", "South", "East", "West"]
    salespeople = ["Aarav", "Diya", "Rohan", "Sneha", "Kabir"]

    rows = []

    for order_id in range(1001, 1121):
        product = random.choice(list(products))
        month = random.randint(1, 12)
        day = random.randint(1, 28)

        rows.append({
            "OrderID": order_id,
            "Date": f"2026-{month:02d}-{day:02d}",
            "Region": random.choice(regions),
            "Salesperson": random.choice(salespeople),
            "Product": product,
            "Quantity": random.randint(1, 10),
            "UnitPrice": products[product]
        })

    # Inject data problems
    rows[3]["Region"] = " north "
    rows[7]["Region"] = "SOUTH"
    rows[12]["Product"] = "mobile"
    rows[15]["Quantity"] = None
    rows[22]["UnitPrice"] = None
    rows[30]["Salesperson"] = None
    rows[41]["Date"] = "not available"
    rows[55]["Quantity"] = -4
    rows[63]["Region"] = None
    rows[77]["UnitPrice"] = 0
    rows[90]["Quantity"] = 5000

    rows.append(dict(rows[10]))
    rows.append(dict(rows[25]))

    pd.DataFrame(rows).to_csv(RAW_FILE, index=False)
    print("Sample file created:", os.path.basename(RAW_FILE))


def inspect(df, title):
    print(f"\n===== {title} =====")
    print("Shape:", df.shape)

    print("\nMissing values per column:")
    print(df.isnull().sum().to_string())

    print("\nDuplicate rows:", df.duplicated().sum())


def clean_data(df):
    log = []
    df = df.copy()

    start_rows = len(df)

    # 1. Remove duplicates
    duplicates = df.duplicated().sum()
    df = df.drop_duplicates()
    log.append(f"Removed {duplicates} duplicate rows")

    # 2. Clean text columns
    for column in ["Region", "Salesperson", "Product"]:
        df[column] = (
            df[column].astype("string").str.strip().str.title()
        )

    log.append("Stripped spaces and fixed capitalisation in text columns")

    # 3. Convert dates
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    bad_dates = df["Date"].isnull().sum()
    df = df.dropna(subset=["Date"])

    log.append(f"Dropped {bad_dates} rows with invalid dates")

    # 4. Convert numeric columns
    df["Quantity"] = pd.to_numeric(
        df["Quantity"], errors="coerce"
    )
    df["UnitPrice"] = pd.to_numeric(
        df["UnitPrice"], errors="coerce"
    )

    # 5. Fill missing text values
    df["Region"] = df["Region"].fillna("Unknown")
    df["Salesperson"] = df["Salesperson"].fillna("Unassigned")

    # 6. Fix invalid numbers
    df.loc[df["Quantity"] <= 0, "Quantity"] = pd.NA
    df.loc[df["UnitPrice"] <= 0, "UnitPrice"] = pd.NA

    # 7. Handle outliers
    outliers = (df["Quantity"] > 100).sum()
    df.loc[df["Quantity"] > 100, "Quantity"] = pd.NA

    log.append(
        f"Marked {outliers} outlier quantities (>100) as missing"
    )

    # 8. Fill missing numeric values
    missing_qty = df["Quantity"].isnull().sum()
    df["Quantity"] = df["Quantity"].fillna(
        df["Quantity"].median()
    )

    missing_price = df["UnitPrice"].isnull().sum()
    df["UnitPrice"] = df["UnitPrice"].fillna(
        df.groupby("Product")["UnitPrice"].transform("median")
    )

    log.append(
        f"Filled {missing_qty} missing quantities with the median"
    )
    log.append(
        f"Filled {missing_price} missing prices with the product median"
    )

    df["Quantity"] = df["Quantity"].astype(int)
    df["UnitPrice"] = df["UnitPrice"].astype(float)

    # 9. Add new columns
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]
    df["Month"] = df["Date"].dt.month_name()
    df["MonthNumber"] = df["Date"].dt.month
    df["Quarter"] = "Q" + df["Date"].dt.quarter.astype(str)

    df = df.sort_values("Date").reset_index(drop=True)

    log.append(f"Rows: {start_rows} -> {len(df)} after cleaning")

    return df, log


def aggregate(df):
    # Region-wise summary
    by_region = (
        df.groupby("Region")
        .agg(
            Orders=("OrderID", "count"),
            UnitsSold=("Quantity", "sum"),
            Revenue=("Revenue", "sum"),
            AvgOrderValue=("Revenue", "mean")
        )
        .round(2)
        .sort_values("Revenue", ascending=False)
    )

    # Product-wise summary
    by_product = (
        df.groupby("Product")
        .agg(
            UnitsSold=("Quantity", "sum"),
            Revenue=("Revenue", "sum")
        )
        .round(2)
        .sort_values("Revenue", ascending=False)
    )

    # Monthly summary
    by_month = (
        df.groupby(["MonthNumber", "Month"])["Revenue"]
        .sum()
        .reset_index()
        .sort_values("MonthNumber")
        .round(2)
    )

    # Salesperson summary
    by_salesperson = (
        df.groupby("Salesperson")["Revenue"]
        .sum()
        .round(2)
        .sort_values(ascending=False)
        .reset_index()
    )

    # Pivot table
    pivot = pd.pivot_table(
        df,
        values="Revenue",
        index="Region",
        columns="Quarter",
        aggfunc="sum",
        fill_value=0,
        margins=True,
        margins_name="Total"
    ).round(2)

    by_region.to_csv(
        os.path.join(BASE_DIR, "summary_by_region.csv")
    )

    by_product.to_csv(
        os.path.join(BASE_DIR, "summary_by_product.csv")
    )

    by_month.to_csv(
        os.path.join(BASE_DIR, "summary_by_month.csv"),
        index=False
    )

    by_salesperson.to_csv(
        os.path.join(BASE_DIR, "summary_by_salesperson.csv"),
        index=False
    )

    pivot.to_csv(
        os.path.join(BASE_DIR, "pivot_region_quarter.csv")
    )

    return by_region, by_product, by_month, by_salesperson, pivot


def main():
    pd.set_option("display.width", 120)
    pd.set_option("display.max_columns", 20)

    print("=" * 50)
    print(" SALES DATA CLEANING & AGGREGATION")
    print(" Nitish Kumar | Roll No. 10912")
    print("=" * 50)

    if not os.path.exists(RAW_FILE):
        create_sample_data()

    try:
        raw = pd.read_csv(RAW_FILE)

    except (
        FileNotFoundError,
        pd.errors.ParserError,
        pd.errors.EmptyDataError
    ) as error:
        print("Could not load data:", error)
        return

    inspect(raw, "RAW DATA")

    print("\nFirst 5 rows:")
    print(raw.head().to_string())

    cleaned, log = clean_data(raw)

    print("\n===== CLEANING LOG =====")

    for item in log:
        print(" -", item)

    inspect(cleaned, "CLEANED DATA")

    cleaned.to_csv(CLEAN_FILE, index=False)

    print(
        "\nCleaned file saved:",
        os.path.basename(CLEAN_FILE)
    )

    by_region, by_product, by_month, by_person, pivot = aggregate(
        cleaned
    )

    print("\n===== REVENUE BY REGION =====")
    print(by_region.to_string())

    print("\n===== REVENUE BY PRODUCT =====")
    print(by_product.to_string())

    print("\n===== MONTHLY REVENUE =====")
    print(by_month.to_string(index=False))

    print("\n===== REVENUE BY SALESPERSON =====")
    print(by_person.to_string(index=False))

    print("\n===== PIVOT: REGION x QUARTER =====")
    print(pivot.to_string())

    best = by_product.index[0]

    print(
        f"\nTotal revenue : Rs.{cleaned['Revenue'].sum():,.2f}"
    )
    print(f"Best product : {best}")
    print(f"Best region   : {by_region.index[0]}")

    print("\nAll summary CSV files saved in the Unit_5 folder.")


if __name__ == "__main__":
    main()