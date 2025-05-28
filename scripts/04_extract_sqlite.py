# scripts/extract_sqlite.py

import os
import sqlite3
import pandas as pd

SQLITE_PATH = "data/interim/series-tiempo.sqlite"
OUTPUT_DIR = "data/processed"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def extract_table_to_csv(conn, table_name):
    df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)
    out_path = os.path.join(OUTPUT_DIR, f"{table_name}.csv")
    df.to_csv(out_path, index=False)
    print(f"📝 Saved {table_name} to {out_path}")

def main():
    conn = sqlite3.connect(SQLITE_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [row[0] for row in cursor.fetchall()]
    for table in tables:
        extract_table_to_csv(conn, table)
    conn.close()

if __name__ == "__main__":
    main()
