import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

plt.style.use('seaborn-v0_8-white')
plt.rcParams['figure.figsize'] = (18, 14)

def alternative_cost_dashboard(file_path):

    df = pd.read_csv(file_path)
    df.columns = ['Index', 'Country', 'Cost_of_Living', 'Global_Rank', 'Available_Data', 'Continent']

    # Ordenamientos
    top_10_high = df.sort_values('Cost_of_Living', ascending=False).head(10)
    top_10_low = df.sort_values('Cost_of_Living').head(10)
    america = df[df['Continent'] == 'America']

    # Crear figura
    fig, axs = plt.subplots(2, 2)
    plt.subplots_adjust(hspace=0.35, wspace=0.3)

    # 🔹 1️⃣ Top 10 más caros (Barras verticales con etiquetas)
    bars = axs[0, 0].bar(top_10_high['Country'], top_10_high['Cost_of_Living'])
    axs[0, 0].set_title("Top 10 Países Más Caros")
    axs[0, 0].tick_params(axis='x', rotation=45)

    for bar in bars:
        height = bar.get_height()
        axs[0, 0].text(bar.get_x() + bar.get_width()/2,
                       height,
                       f'{height:.1f}',
                       ha='center',
                       va='bottom',
                       fontsize=9)

    # 🔹 2️⃣ Top 10 más baratos (Stem Plot)
    axs[0, 1].stem(top_10_low['Country'], top_10_low['Cost_of_Living'], basefmt=" ")
    axs[0, 1].set_title("Top 10 Países Más Baratos")
    axs[0, 1].tick_params(axis='x', rotation=45)

    # 🔹 3️⃣ América (Swarm Plot)
    sns.swarmplot(data=america,
                  x='Continent',
                  y='Cost_of_Living',
                  ax=axs[1, 0])
    axs[1, 0].set_title("Distribución del Costo de Vida en América")

    # 🔹 4️⃣ Comparación América vs Mundo (Boxplot)
    sns.boxplot(data=df,
                x='Continent',
                y='Cost_of_Living',
                ax=axs[1, 1])
    axs[1, 1].set_title("Comparación de Costo de Vida por Continente")
    axs[1, 1].tick_params(axis='x', rotation=45)

    plt.suptitle("DASHBOARD ALTERNATIVO – ANÁLISIS GLOBAL DE COSTO DE VIDA 2017",
                 fontsize=22,
                 fontweight='bold')

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.savefig("alternative_cost_dashboard.png", dpi=300)
    plt.show()

if __name__ == "__main__":
    alternative_cost_dashboard('living (6).csv')
