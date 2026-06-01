import pandas as pd

df = pd.read_csv("ventas.csv")

# Limpiar datos
df["precio"].fillna(df["precio"].mean(), inplace=True)
df["cantidad"].fillna(1, inplace=True)
df["ciudad"].fillna("Desconocido", inplace=True)

df = df.drop_duplicates()

# Nueva columna total
df["total"] = df["precio"] * df["cantidad"]

print("Datos listos:")
print(df)
ventas_producto = df.groupby("producto")["cantidad"].sum()

print("\nCantidad vendida por producto:")
print(ventas_producto)

print("\nProducto más vendido:")
print(ventas_producto.idxmax())
ingresos_producto = df.groupby("producto")["total"].sum()

print("\nIngresos por producto:")
print(ingresos_producto)

print("\nProducto más rentable:")
print(ingresos_producto.idxmax())
ventas_ciudad = df.groupby("ciudad")["total"].sum()

print("\nVentas por ciudad:")
print(ventas_ciudad)

print("\nCiudad con más ventas:")
print(ventas_ciudad.idxmax())

tabla = df.pivot_table(values="total", index="ciudad", columns="producto", aggfunc="sum")

print("\nVentas por ciudad y producto:")
print(tabla)

print("\nProductos con bajas ventas:")
print(ventas_producto[ventas_producto < 10])

import matplotlib.pyplot as plt

# --------- GRÁFICA PRODUCTOS ---------
plt.figure()

ax = ventas_producto.sort_values().plot(
    kind="barh",
    title="Ventas por producto",
    color="skyblue"
)

# Agregar etiquetas al final de cada barra
for i, v in enumerate(ventas_producto.sort_values()):
    ax.text(v, i, f"${int(v):,}", va="center")

plt.savefig("ventas_por_producto.png")
plt.close()

# --------- GRÁFICA CIUDADES ---------
plt.figure()

ax = ventas_ciudad.sort_values().plot(
    kind="barh",
    title="Ventas por ciudad",
    color="lightgreen"
)

# Etiquetas
for i, v in enumerate(ventas_ciudad.sort_values()):
    ax.text(v, i, f"${int(v):,}", va="center")

plt.savefig("ventas_por_ciudad.png")
plt.close()