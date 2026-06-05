import pandas as pd
import glob
import os

RAW_FOLDER = "data_raw"
OUTPUT_FILE = "output/laporan_penjualan.xlsx"
Text_output = "output/report_cleaning.txt"

# =========================
# LOAD FILES
# =========================
def load_files():
    files = glob.glob(os.path.join(RAW_FOLDER, "*.csv")) + \
            glob.glob(os.path.join(RAW_FOLDER, "*.xlsx"))

    if not files:
        raise Exception("❌ Folder data_raw kosong")

    dfs = []
    for f in files:
        try:
            if f.endswith(".csv"):
                df = pd.read_csv(f)
            else:
                df = pd.read_excel(f)
            dfs.append(df)
        except Exception as e:
            print(f"⚠ Gagal baca file {f}: {e}")

    if not dfs:
        raise Exception("❌ Tidak ada file yang berhasil dibaca")

    return pd.concat(dfs, ignore_index=True)

# =========================
# Cleaning Data
# =========================
def transform_data(df):
    # Length Before
    before = len(df)

    # Upper Case all string
    for col in df.select_dtypes(include='object'):
        df[col] = df[col].str.strip().str.upper()

    # Drop Duplicates
    df = df.drop_duplicates()

    duplicate_removed = before - len(df)
    
    # Remove Null
    before_null = len(df)

    df = df.replace(
            ["NULL", "N/A", "-", ""],
            pd.NA
        )

    df = df.dropna(how='all')

    NA_remove = before_null - len(df)

    # Write To Text
    with open(Text_output, "w", encoding="utf-8") as f:
        f.write("\n===== CLEANING REPORT ===== \n")
        f.write(f"Rows Before         : {before} \n")
        f.write(f"Duplicate Removed   : {duplicate_removed} \n")
        f.write(f"Empty Rows Removed  : {NA_remove} \n")
        f.write(f"Rows After Cleaning : {len(df)} \n")
        f.write("========================== \n")

    # Output Console
    print("\n===== CLEANING REPORT =====")
    print(f"Rows Before         : {before}")
    print(f"Duplicate Removed   : {duplicate_removed}")
    print(f"Empty Rows Removed  : {NA_remove}")
    print(f"Rows After Cleaning : {len(df)}")
    print("==========================")

    return df

# =========================
# SAVE OUTPUT
# =========================
def save_output(df):
    df.to_excel(OUTPUT_FILE, index=False)

# =========================
# MAIN
# =========================
def main():
    os.makedirs("output", exist_ok=True)
    print("▶ ETL Laporan Penjualan dimulai")

    raw = load_files()
    print(f"✔ Data awal: {len(raw)} baris")

    clean = transform_data(raw)
    print(f"✔ Data bersih: {len(clean)} baris")

    save_output(clean)
    print(f"✔ Output siap: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()