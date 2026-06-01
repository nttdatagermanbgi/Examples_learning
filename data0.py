import pandas as pd

df = pd.read_csv("ventas.csv")

print("Datos originales:")
print(df)

print("\nValores vacíos:")
print(df.isnull().sum())

df_limpio = df.dropna()

print("\nDatos limpios (sin vacíos):")
print(df_limpio)


df["precio"].fillna(df["precio"].mean(), inplace=True)
df["cantidad"].fillna(1, inplace=True)
df["ciudad"].fillna("Desconocido", inplace=True)

print("\nDatos corregidos:")
print(df)

df = df.drop_duplicates()

print("\nSin duplicados:")
print(df)
df["total"] = df["precio"] * df["cantidad"]

print("\nTotal ventas:", df["total"].sum())

ventas_ciudad = df.groupby("ciudad")["total"].sum()

print("\nVentas por ciudad:")
print(ventas_ciudad)

import matplotlib.pyplot as plt

ventas_ciudad.plot(kind="bar", title="Ventas por ciudad (limpias)")
plt.savefig("ventas_limpias.png")