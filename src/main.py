from processamento import carregar_dados, tratar_dados, calcular_estatisticas
from visualizacao import plotar_temperatura, plotar_nivel_rio, plotar_ndvi

def main():
    caminho = "data/dados_pantanal.csv"

    df = carregar_dados(caminho)
    df = tratar_dados(df)

    stats = calcular_estatisticas(df)

    print("\n📊 Estatísticas:")
    for chave, valor in stats.items():
        print(f"{chave}: {valor:.2f}")

    plotar_temperatura(df)
    plotar_nivel_rio(df)
    plotar_ndvi(df)

    print("\n✅ Gráficos salvos em outputs/graficos/")

if __name__ == "__main__":
    main()