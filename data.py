import pandas as pd

df = pd.read_csv("ventas.csv")

# Crear nueva columna (ventas totales)
df["total"] = df["precio"] * df["cantidad"]

print("Datos con total:")
print(df)

# Ventas totales
print("\nTotal de ventas:")
print(df["total"].sum())

# Promedio de precios
print("\nPrecio promedio:")
print(df["precio"].mean())
# Ventas por ciudad
ventas_ciudad = df.groupby("ciudad")["total"].sum()

print("\nVentas por ciudad:")
print(ventas_ciudad)

import matplotlib.pyplot as plt

ventas_ciudad.plot(kind="bar", title="Ventas por ciudad")

plt.savefig("ventas_por_ciudad.png")
