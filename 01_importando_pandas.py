# ============================================================
# Aula 10 – Biblioteca Pandas I
# 01 – Instalando e importando o Pandas
# ============================================================
# Pandas é uma biblioteca para trabalhar com TABELAS de dados
# (como uma planilha do Excel, só que dentro do Python).
# Site oficial: https://pandas.pydata.org
#
# ANTES DE RODAR, instale no terminal do VS Code (uma vez só):
#     pip install pandas openpyxl
# (openpyxl é o que permite ao Pandas ler arquivos do Excel)
# ------------------------------------------------------------

# "import pandas as pd" = importar a biblioteca com um APELIDO (alias).
# Em vez de escrever "pandas." toda hora, escrevemos só "pd.".
# O apelido pd é uma convenção: todo mundo usa assim.
import pandas as pd

# Qual versão está instalada?
print("Versão do Pandas:", pd.__version__)

# Um primeiro gostinho: uma tabela pequena
tabela = pd.DataFrame({
    "produto": ["Café", "Pão", "Leite"],
    "preco": [12.50, 8.00, 5.90],
})
print()
print(tabela)
