# EDA de inquilinos

Análisis exploratorio de los futuros compañeros de departamento (Práctica 2, Introducción a la Ciencia de Datos, Unidad 2), puesto bajo control de versiones en la Unidad 3.

## Archivos

- `PRACTICA_2_HERNANDEZ_XOLO.ipynb`: cuaderno ejecutado con la limpieza y las 20 preguntas del EDA.
- `eda_inquilinos.py`: script de resumen reproducible.
- `ds_inquilinos_v3.csv`: datos originales (12,170 filas y 21 columnas), sin modificar.
- `figuras/`: gráficas generadas por el script.

## Cómo reproducirlo

```bash
python eda_inquilinos.py
```

## Hallazgos principales

- Tras la limpieza quedan 12,000 registros sin valores faltantes.
- El 47.8 % fuma y el 53.6 % tiene mascotas.
- Los nocturnos fuman más que los madrugadores (66.4 % vs 31.0 %) y duermen menos (6.60 vs 7.19 horas).
- El tipo de música más frecuente es el reggaeton (30.0 %).

Autora: Daniela Berenice Hernández Xolo.

## Pregunta 21

¿La renta que pueden pagar cambia según el nivel educativo? Sí, de forma
gradual: la renta mediana sube de unos $7,700-$8,000 MXN en primaria a $9,000-$9,200
en secundaria, $9,500 en maestría y $10,000 en universitaria. La gráfica está en
`figuras/p21.png` y el cálculo al final de `eda_inquilinos.py`.
