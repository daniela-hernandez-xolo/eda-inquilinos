"""Resumen reproducible del EDA de inquilinos (Práctica 2)."""
import pandas as pd

df = pd.read_csv("ds_inquilinos_v3.csv")
print("Filas y columnas:", df.shape)
print("Edad promedio:", round(pd.to_numeric(df["edad"], errors="coerce").mean(), 1))
renta = pd.to_numeric(df["presupuesto_renta"], errors="coerce")
print("Renta mediana por horario:")
print(renta.groupby(df["horario"]).median())
