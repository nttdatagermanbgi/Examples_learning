import pandas as pd
import os

# Lista de archivos
archivos = [
    "RESULTADOS_EFA_4112_OC_SU.csv",
    "RESULTADOS_EFA_4670_OC_EC.csv",
    "RESULTADOS_EFA_4845_OC_EC.csv",
    "RESULTADOS_EFA_5626_OC_SU.csv"
]

dfs = []

for f in archivos:
    df_temp = pd.read_csv(
        f,
        sep=None,
        engine='python',
        encoding='utf-8-sig',   # ✅ elimina el BOM automáticamente
        on_bad_lines='skip'
    )
    
    nombre = os.path.basename(f)
    identificador = nombre.replace("RESULTADOS_EFA_", "").replace(".csv", "")
    
    df_temp["source_id"] = identificador
    
    dfs.append(df_temp)

# ✅ concatenar TODOS los dataframes
df = pd.concat(dfs, ignore_index=True)

# ✅ ver columnas reales
print(df.columns.tolist())

# Valores que quieres filtrar
valores = [6,7]

# ✅ filtrar sobre el dataframe combinado
df_filtrado = df[df['test_id'].isin(valores)]

# seleccionar solo las columnas que quieres
df_filtrado = df_filtrado[['test_id', 'answer_luca', 'reasoning', 'source_id']]

print(df_filtrado)
