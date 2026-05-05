import pandas as pd

def carregar_dados(caminho):
    df = pd.read_csv(caminho, parse_dates=["data"])
    return df

def tratar_dados(df):
    # Preencher valores faltantes com interpolação (melhor que média 👀)
    df["temperatura_c"] = df["temperatura_c"].interpolate()
    df["nivel_rio_m"] = df["nivel_rio_m"].interpolate()
    df["ndvi"] = df["ndvi"].interpolate()

    return df

def calcular_estatisticas(df):
    stats = {
        "media_temperatura": df["temperatura_c"].mean(),
        "media_nivel_rio": df["nivel_rio_m"].mean(),
        "media_ndvi": df["ndvi"].mean(),
        "max_temperatura": df["temperatura_c"].max(),
        "min_temperatura": df["temperatura_c"].min()
    }
    return stats