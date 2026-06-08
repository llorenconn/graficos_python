import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =========================
# CRIAÇÃO DO DATAFRAME
# =========================

data = {
    'Nome': ['Alice', 'Joao', 'Charlie', 'David', 'Eva', 'Diego', 'Denize', 'Claudio'],
    'Idade': [25, 30, 35, 40, 45, 60, 22, 24],
    'Profissão': ['Engenheiro', 'Médico', 'Professor', 'Advogado', 'Médico', 'Engenheiro', 'Estudante', 'Estudante'],
    'Salário': ['4500', '8000', '5000', '10000', '12000', '15000', '1200', '1500'],
    'Limite_Credito': ['2500', '4000', '4000', '1000', '10000', '2000', '500', '250'],
    'Historico_Inadimplencia': ['0', '0', '0', '1', '0', '1', '0', '1'],
    'Estado_Civil': ['Casamento', 'Casamento', 'Solteiro', 'Solteiro', 'Casamento', 'Solteiro', 'Solteiro', 'Solteiro'],
    'Imovel_Proprio': ['0', '0', '0', '1', '1', '1', '0', '0']
}

df = pd.DataFrame(data)

# =========================
# CONVERSÃO DOS TIPOS
# =========================

df['Salário'] = df['Salário'].astype(int)
df['Limite_Credito'] = df['Limite_Credito'].astype(int)
df['Historico_Inadimplencia'] = df['Historico_Inadimplencia'].astype(int)
df['Imovel_Proprio'] = df['Imovel_Proprio'].astype(int)

# Estilo dos gráficos
sns.set_style("whitegrid")

# =========================
# GRÁFICO 1
# SALÁRIO X LIMITE DE CRÉDITO
# =========================

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x='Salário',
    y='Limite_Credito',
    s=120
)

plt.title('Relação entre Salário e Limite de Crédito')
plt.xlabel('Salário (€)')
plt.ylabel('Limite de Crédito (€)')
plt.show()

# =========================
# GRÁFICO 2
# INADIMPLÊNCIA X LIMITE
# =========================

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x='Historico_Inadimplencia',
    y='Limite_Credito'
)

plt.title('Histórico de Inadimplência x Limite de Crédito')
plt.xlabel('Histórico de Inadimplência (0 = Não, 1 = Sim)')
plt.ylabel('Limite de Crédito (€)')
plt.show()

# =========================
# GRÁFICO 3
# IMÓVEL PRÓPRIO X LIMITE
# =========================

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x='Imovel_Proprio',
    y='Limite_Credito'
)

plt.title('Imóvel Próprio x Limite de Crédito')
plt.xlabel('Imóvel Próprio (0 = Não, 1 = Sim)')
plt.ylabel('Limite de Crédito (€)')
plt.show()