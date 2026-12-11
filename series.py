#Series: a estrutura de UMA dimensão
#==================================
# Uma Serie é como uma lista em que cada valor tem um RÓTULO
# (O ÍNDICE). Cada coluna de um DataFrame é uma Serie.
import pandas as pd

# 1) Series a partir de uma lista: o índice é 0, 1, 2...
# notas = pd.Series([7.5, 9.0, 6.0])
# print("=== Índice automático ===")
# print(notas)
# print("Valor na posição 1:", notas[1])

# 2) Series com índice próprio (rótulos)
# notas = pd.Series([7.5, 9.0, 6.0], index=["Ana", "Bruno", "Carla"])
# print("=== Índice com nomes ===")
# print(notas)
# print("Nota do Bruno:", notas["Bruno"])

# 3) Series a partir de um dicionário: CHAVES viram índice,
#   VALORES viram os dados
estoque = pd.Series({"camisa": 40, "calça": 25, "boné": 60})
# print("=== A partir de um dicionário ===")
# print(estoque)
# print("Chaves (índice):", list(estoque.index))
# print("Valores:", list(estoque.values))

# 4) Contas e filtros funcionam na Series inteira de uma vez
# print("=== Estoque com 10% a mais ===")
# print(estoque * 1.10)
# print("=== Só itens com mais de 30 unidades ===")
# print(estoque[estoque > 30])

# 5) Toda coluna de um DataFrame é uma Series
df = pd.DataFrame({"cidade": ["Rio", "Petrópolis"], "habitantes": [6_200_000, 280_000]})
print("Tipo de df['cidade']:", type(df["cidade"]))