# Lendo um arquivo CSV com o Pandas
#=================================
# CSV = texto com valores separados por vírgula. É um jeito
# simples de guardar muitos dados.
# Arquivo usao: dados/musicas_disco.csv (60 músicas FICTÍCIAS)
from pathlib import Path
import pandas as pd

# Path(__file__).parent = a pasta onde ESTE arquivo .py está.
# Assim o programa acha a pasta "dados" de qualquer lugar.
PASTA = Path(__file__).parent / "dados"

df = pd.read_csv(PASTA / "musicas_disco.csv")
# 1) Olhando os dados:
# print("==== head(): as 5 primeiras linhas ====")
# print(df.head())
# print("==== tail(3): as 3 últimas ====")
# print(df.tail(3))
# print("==== info(): colunas, tipos e valores vazios ")
# df.info()

# ---------- 2. to_string() e max_rows ----------
# print(df) com muitas linhas mostra só o começo e o fim (...).
# to_string() mostra TUDO:
#     print(df.to_string())
# Ou mude o limite de linhas exibidas:
pd.options.display.max_rows = 10
# print("\n=== print(df) com max_rows = 10 ===")
# print(df)
# pd.options.display.max_rows = 60   # volta ao padrão

# 3) Lendo uma coluna (ou algumas)
print("=== Uma coluna ===")
print(df["titulo"].head())
print("=== Algumas colunas: lista dentro dos colchetes ===")
print(df[["titulo", "artista","ano"]].head())