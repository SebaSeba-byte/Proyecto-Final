import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd

plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['figure.figsize'] = (18, 14)

def cost_of_living_dashboard(file_path):

    df = pd.read_csv(file_path)
    df.columns = ['Index', 'Country', 'Cost_of_Living', 'Global_Rank', 'Available_Data', 'Continent']

    # -------------------------------
    # PREPARACIÓN DE DATOS
    # -------------------------------
    top_10_high = df.sort_values(by='Cost_of_Living', ascending=False).head(10)
    top_10_low = df.sort_values(by='Cost_of_Living').head(10)
    america_df = df[df['Continent'] == 'America'].sort_values(by='Cost_of_Living', ascending=False)

    # -------------------------------
    # CREAR DASHBOARD
    # -------------------------------
    fig, axs = plt.subplots(2, 2)
    plt.subplots_adjust(hspace=0.3, wspace=0.25)

    # 🔹 1. TOP 10 MÁS CAROS
    axs[0, 0].barh(top_10_high['Country'], top_10_high['Cost_of_Living'], color='darkred')
    axs[0, 0].invert_yaxis()
    axs[0, 0].set_title('Top 10 Países con Mayor Costo de Vida')

    # 🔹 2. TOP 10 MÁS BARATOS
    axs[0, 1].barh(top_10_low['Country'], top_10_low['Cost_of_Living'], color='darkgreen')
    axs[0, 1].invert_yaxis()
    axs[0, 1].set_title('Top 10 Países con Menor Costo de Vida')

    # 🔹 3. AMÉRICA
    axs[1, 0].bar(america_df['Country'], america_df['Cost_of_Living'], color='steelblue')
    axs[1, 0].tick_params(axis='x', rotation=90)
    axs[1, 0].set_title('Costo de Vida en Países de América')

    # 🔹 4. DISTRIBUCIÓN POR CONTINENTE
    continent_group = df.groupby('Continent')['Cost_of_Living'].mean()
    axs[1, 1].pie(continent_group,
                  labels=continent_group.index,
                  autopct='%1.1f%%',
                  startangle=140)
    axs[1, 1].set_title('Promedio de Costo de Vida por Continente')

    plt.suptitle("DASHBOARD GLOBAL – COSTO DE VIDA 2017",
                 fontsize=22,
                 fontweight='bold')

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.savefig("cost_of_living_dashboard.png", dpi=300)
    plt.show()

cost_of_living_dashboard(r"d:\Proyecto Final\Dataset Cost of Living\living (6).csv")