# ==============================================
# PROYECTO FINAL - ANÁLISIS COSTO DE VIDA 2017
# Autor: [Tu Nombre]
# ==============================================

import pandas as pd

DATASET_PATH = "living (6).csv"


def introduccion_proyecto():
    print("=" * 70)
    print("        DASHBOARD ANALÍTICO - COSTO DE VIDA GLOBAL 2017")
    print("=" * 70)
    print("\nObjetivos del análisis:")
    print("1. Identificar los 10 países con mayor costo de vida.")
    print("2. Identificar los 10 países con menor costo de vida.")
    print("3. Analizar América como bloque regional.")
    print("\nCargando dataset...\n")


def cargar_dataset(ruta):
    try:
        df = pd.read_csv(ruta)
        print("Dataset cargado correctamente.")
        print(f"Total de países analizados: {len(df)}")
        return df
    except FileNotFoundError:
        print("Error: No se encontró el archivo CSV.")
        return None


def resumen_estadistico(df):
    print("\nResumen General:")
    print("-" * 40)
    print(f"Costo promedio mundial: {df.iloc[:,2].mean():.2f}")
    print(f"Costo máximo registrado: {df.iloc[:,2].max():.2f}")
    print(f"Costo mínimo registrado: {df.iloc[:,2].min():.2f}")
    print("-" * 40)


def main():
    introduccion_proyecto()

    df = cargar_dataset(DATASET_PATH)

    if df is not None:
        resumen_estadistico(df)
        print("\nEl dashboard gráfico se ejecuta desde el archivo correspondiente.")
        print("Proceso finalizado correctamente.")


if __name__ == "__main__":
    main()