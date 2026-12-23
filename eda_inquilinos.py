"""Resumen reproducible del EDA de inquilinos (Práctica 2)."""
import pandas as pd

df = pd.read_csv("ds_inquilinos_v3.csv")
print("Filas y columnas:", df.shape)
print("Edad promedio:", round(pd.to_numeric(df["edad"], errors="coerce").mean(), 1))
renta = pd.to_numeric(df["presupuesto_renta"], errors="coerce")
print("Renta mediana por horario:")
print(renta.groupby(df["horario"]).median())

# Pregunta 21: ¿la renta que pueden pagar cambia según el nivel educativo?
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

mediana_nivel = renta.groupby(df["nivel_educativo"]).median().sort_values()
print("Renta mediana por nivel educativo:")
print(mediana_nivel)
mediana_nivel.plot(kind="bar", color="#7b5ea7")
plt.ylabel("Renta mediana (MXN)")
plt.xlabel("Nivel educativo")
plt.title("Pregunta 21: renta mediana por nivel educativo")
plt.tight_layout()
plt.savefig("figuras/p21.png", dpi=150)
