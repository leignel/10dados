#Criando um DataFrame: cargos e salários
#======================================
#DataFrame = tabela com LINHAS e COLUNAS.
#Um jeito fácil de criar: um dicionário que cada chave é
#o nome da coluna e cada valor é uma lista com os dados.
import pandas as pd

dados = {
    "nome": ["Ana", "Bruno", "Carla", "Diego", "Elisa", "Fábio"],
    "cargo": ["Analista de Dados", "Desenvolvedor", "Analista de Dados",
                "Gerente", "Estagiário", "Desenvolvedor"],
    "salario": [5800, 6500, 6200, 12000, 1800, 7200],
}
df = pd.DataFrame(dados)

# print(df)

# print("As 3 primeiras linhas => head(3)")
# print(df.head(3))

# print("Tamanho: shape (linhas, colunas)")
# print(df.shape)

# print("Nome das colunas")
# print(list(df.columns))

# print("Uma coluna só: df['salario]")
# print(df["salario"])

# print("===Contas com uma coluna===")
# print("Maior salários:", df["salario"].max())
# print("Menor salários:", df["salario"].min())
# print(f"Média salarial: {df["salario"].mean():.2f}")

# print("Resumo Estatístico: describe()")
# print(df.describe())

print("Quantas pessoas em cada cargo: value_counts()")
print(df["cargo"].value_counts())