# analisis_dataset.py
import pandas as pd
import numpy as np
# opcional para gráficos / guardar en word
import matplotlib.pyplot as plt
from docx import Document   # opcional

# ------------- CONFIGURACIÓN: pon aquí la ruta a tu CSV -------------
ruta_csv = "C:/Users/silva/Desktop/datasets/game_details.csv"  

# ------------- 1) Cargar el dataset -------------
df = pd.read_csv(ruta_csv, encoding='utf-8', low_memory=False)
print("Carga completada. Filas:", df.shape[0], " Columnas:", df.shape[1])

# ------------- 2) Resumen estadístico con describe() -------------
desc_num = df.describe()
desc_all = df.describe(include='all')
print("\n--- describe() numérico ---")
print(desc_num)
print("\n--- describe() todo (incluye categorías) ---")
print(desc_all)

# Guardar resumen
desc_all.to_csv("resumen_describe_all.csv", index=True)

# ------------- 3) Tipos de datos -------------
print("\n--- dtypes ---")
print(df.dtypes)

# ------------- 4) Primeros y últimos registros -------------
print("\n--- primeros 5 registros (head) ---")
print(df.head(5))
print("\n--- últimos 5 registros (tail) ---")
print(df.tail(5))

# ------------- 5) Ordenar resultados por precio -------------
col_orden = 'highest_price'  
top_mayor = df.sort_values(by=col_orden, ascending=False).head(10)
top_menor = df.sort_values(by=col_orden, ascending=True).head(10)

print(f"\n--- Top 10 juegos más caros ---")
print(top_mayor[['game_name', col_orden]])
print(f"\n--- Top 10 juegos más baratos ---")
print(top_menor[['game_name', col_orden]])

# ------------- 6) Medidas estadísticas de una columna numérica -------------
col_medir = 'metacritic_score'   # puedes cambiar a otra numérica si prefieres
serie = pd.to_numeric(df[col_medir], errors='coerce')
media = serie.mean(skipna=True)
mediana = serie.median(skipna=True)
desviacion = serie.std(skipna=True)
conteo = serie.count()

print(f"\nMedidas para '{col_medir}':\n  conteo = {conteo}\n  media = {media:.2f}\n  mediana = {mediana:.2f}\n  desviación estándar = {desviacion:.2f}")

# ------------- Ejemplos extra útiles -------------
# Conteo de categorías para género
col_cat = 'genre'  
print(f"\n--- value_counts() de '{col_cat}' ---")
print(df[col_cat].value_counts(dropna=False).head(20))

# Agrupar por categoría y calcular media de metacritic_score
group_mean = df.groupby(col_cat)['metacritic_score'].mean().sort_values(ascending=False)
print(f"\n--- Media de {col_medir} por {col_cat} ---")
print(group_mean.head(10))

# ------------- Guardado de resultados / informe simple -------------
with open("informe_analisis.txt", "w", encoding="utf-8") as f:
    f.write("Informe de análisis - Dataset: " + ruta_csv + "\n\n")
    f.write("Resumen (describe):\n")
    f.write(desc_all.to_string())
    f.write("\n\nDtypes:\n")
    f.write(df.dtypes.to_string())
    f.write("\n\nPrimeros 5 registros:\n")
    f.write(df.head(5).to_string())
    f.write("\n\nTop 10 juegos más caros:\n")
    f.write(top_mayor[['game_name', col_orden]].to_string())
    f.write("\n\nTop 10 juegos más baratos:\n")
    f.write(top_menor[['game_name', col_orden]].to_string())

print("\nSe ha generado: resumen_describe_all.csv y informe_analisis.txt")

# ------------- (Opcional) Guardar un informe en Word -------------
doc = Document()
doc.add_heading('Informe de análisis de dataset', level=1)
doc.add_paragraph(f'Dataset: {ruta_csv}')
doc.add_paragraph('Resumen estadístico (ver archivo CSV generado).')
doc.add_paragraph(f"Medidas para {col_medir}: conteo={conteo}, media={media:.2f}, mediana={mediana:.2f}, std={desviacion:.2f}")
doc.save("informe_analisis.docx")
print("informe_analisis.docx creado.")