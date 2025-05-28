# scripts/export_csv.py

import os
import sqlite3
import pandas as pd

DB_PATH = "data/interim/series-tiempo.sqlite"
OUT_DIR = "data/processed"

os.makedirs(OUT_DIR, exist_ok=True)

def save_table_head(table_name, limit=5):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(f"SELECT * FROM {table_name} LIMIT {limit}", conn)
    print(df)
    conn.close()


def extract_by_prefix(table, prefix):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(f"PRAGMA table_info({table})")
    columns = [col[1] for col in cursor.fetchall() if col[1].startswith(prefix)]

    if not columns:
        print(f"⚠ No columns found with prefix '{prefix}' in {table}")
        return

    query = f"SELECT serie_id, {', '.join(columns)} FROM {table}"
    df = pd.read_sql_query(query, conn)
    out_path = os.path.join(OUT_DIR, f"{prefix}.csv")
    df.to_csv(out_path, index=False)
    print(f"📄 Exported {prefix}.csv")
    conn.close()



def extract_subset(table, cols, outname):
    conn = sqlite3.connect(DB_PATH)
    query = f"SELECT {', '.join(cols)} FROM {table}"
    df = pd.read_sql_query(query, conn)
    df.to_csv(os.path.join(OUT_DIR, outname), index=False)
    print(f"📄 Exported {outname}")
    conn.close()


def extract_full_table(table_name, outname):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)
    df.to_csv(os.path.join(OUT_DIR, outname), index=False)
    print(f"📄 Exported full table: {outname}")
    conn.close()


def main():
    extract_subset("metadatos",
                   ["serie_id", "catalogo_id", "dataset_id", "distribucion_id", "indice_tiempo_frecuencia"],
                   "index.csv")

    # Prefijos útiles en tus datos reales
    for prefix in ["serie", "distribucion", "dataset", "consultas", "valores"]:
        extract_by_prefix("metadatos", prefix)

    # extract_full_table("valores", "valores.csv")

if __name__ == "__main__":
    main()
