"""Genera los 40 registros simulados de EcoSort AI."""
import numpy as np
import pandas as pd
rng = np.random.default_rng(528)
area = np.linspace(100, 1000, 40)
peso = area * 0.008 + rng.normal(0, 0.025, 40)
pd.DataFrame({"area_cm2": area, "peso_g": peso}).to_csv("peso_papel.csv", index=False)
print("Archivo peso_papel.csv generado (40 filas simuladas).")
