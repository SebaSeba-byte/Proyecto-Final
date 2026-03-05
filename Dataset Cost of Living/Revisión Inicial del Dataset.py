import pandas as pd

# Cargar dataset
file_path = "living (6).csv"
df = pd.read_csv(file_path)

# Renombrar columnas para facilidad
df.columns = ['Index', 'Country', 'Cost_of_Living_2017', 'Global_Rank', 'Available_Data', 'Continent']

# -------------------------------
# MÉTRICAS SOLICITADAS
# -------------------------------

num_rows = df.shape[0]
num_columns = df.shape[1]
avg_cost = df['Cost_of_Living_2017'].mean()

highest_country = df.loc[df['Cost_of_Living_2017'].idxmax(), 'Country']
lowest_country = df.loc[df['Cost_of_Living_2017'].idxmin(), 'Country']

peru_data = df[df['Country'] == 'Peru']
peru_cost = peru_data['Cost_of_Living_2017'].values[0]
peru_rank = peru_data['Global_Rank'].values[0]

# -------------------------------
# IMPRESIÓN ELEGANTE
# -------------------------------

print("="*70)
print("REVISIÓN INICIAL DEL DATASET - COST OF LIVING 2017")
print("="*70)

print(f"Nro. de Filas: {num_rows}")
print(f"Nro. de Columnas: {num_columns}")
print(f"Costo de vida promedio mundial: {avg_cost:.2f}")

print("\nPaís con costo de vida más alto:", highest_country)
print("País con costo de vida más bajo:", lowest_country)

print("\nCosto de Vida en Perú:", peru_cost)
print("Ranking Global de Perú:", peru_rank)

print("="*70)