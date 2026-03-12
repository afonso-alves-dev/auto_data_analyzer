import sys
import pandas as pd
import matplotlib.pyplot as plt

def limpar_dados(df):
    df = df.drop_duplicates()
    df = df.dropna()
    return df

def analisar_dados(df):
    print("\nEstatísticas:")
    print(df.describe())

def gerar_grafico(df):
    num_cols = df.select_dtypes(include='number').columns
    if len(num_cols) > 0:
        df[num_cols].hist(figsize=(10,6))
        plt.tight_layout()
        plt.savefig("grafico.png")
        print("Grafico salvo como grafico.png")

def carregar_arquivo(path):
    if path.endswith(".csv"):
        return pd.read_csv(path)
    elif path.endswith(".xlsx"):
        return pd.read_excel(path)

if __name__ == "__main__":
    file = sys.argv[1]
    df = carregar_arquivo(file)
    df = limpar_dados(df)
    analisar_dados(df)
    gerar_grafico(df)