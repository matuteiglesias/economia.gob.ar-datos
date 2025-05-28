# # scripts/06_parse_flat_csv.py

# import os
# import pandas as pd

# RAW_DIR = "data/interim"
# OUT_DIR = "data/processed"
# os.makedirs(OUT_DIR, exist_ok=True)

# def load_and_save(filename, outname=None, encoding="latin1"):
#     df = pd.read_csv(os.path.join(RAW_DIR, filename), encoding=encoding)
#     if outname is None:
#         outname = filename
#     df.to_csv(os.path.join(OUT_DIR, outname), index=False)
#     print(f"📄 Saved flattened: {outname} ({len(df)} rows)")

# def main():
#     # load_and_save("series-tiempo.csv")
#     load_and_save("series-tiempo-valores.csv")

#     # Split into mini views if desired:
#     df = pd.read_csv(os.path.join(RAW_DIR, "series-tiempo-valores.csv"), encoding="latin1")

#     # df_metadatos = df[[
#     #     "serie_id", "catalogo_id", "dataset_id", "distribucion_id", "indice_tiempo_frecuencia",
#     #     "serie_titulo", "serie_unidades", "serie_descripcion"
#     # ]].drop_duplicates()
#     # df_metadatos.to_csv(os.path.join(OUT_DIR, "flat_metadatos.csv"), index=False)

#     df_datasets = df[["dataset_id", "dataset_titulo", "dataset_fuente", "dataset_responsable", "dataset_tema"]].drop_duplicates()
#     df_datasets.to_csv(os.path.join(OUT_DIR, "flat_datasets.csv"), index=False)

# if __name__ == "__main__":
#     main()

