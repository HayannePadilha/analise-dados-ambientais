import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

def plotar_temperatura(df):
    plt.figure(figsize=(10,5))
    sns.lineplot(x="data", y="temperatura_c", data=df, marker="o")
    plt.title("Evolução da Temperatura")
    plt.xlabel("Data")
    plt.ylabel("Temperatura (°C)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("outputs/graficos/temperatura.png")
    plt.close()

def plotar_nivel_rio(df):
    plt.figure(figsize=(10,5))
    sns.lineplot(x="data", y="nivel_rio_m", data=df, marker="o", color="blue")
    plt.title("Nível do Rio ao longo do tempo")
    plt.xlabel("Data")
    plt.ylabel("Nível (m)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("outputs/graficos/nivel_rio.png")
    plt.close()

def plotar_ndvi(df):
    plt.figure(figsize=(10,5))
    sns.lineplot(x="data", y="ndvi", data=df, marker="o", color="green")
    plt.title("NDVI ao longo do tempo")
    plt.xlabel("Data")
    plt.ylabel("NDVI")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("outputs/graficos/ndvi.png")
    plt.close()