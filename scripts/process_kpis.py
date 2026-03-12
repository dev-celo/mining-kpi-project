import pandas as pd

df = pd.read_excel("data/operacao_mina.xlsx")

# KPI 1 - Eficiência de Produção
df["eficiencia_producao"] = df["Toneladas Extraídas"] / df["Horas Operação"]

# KPI 2 - Produtividade por Equipamento
df["produtividade_equip"] = df["Toneladas Extraídas"] / df["Equipamentos Ativos"]

# KPI 3 - Taxa de Paradas
df["taxa_paradas"] = df["Paradas"] / 1

# KPI 4 - Taxa de Incidentes
df["taxa_incidentes"] = df["Incidentes"] / 1

# KPI 5 - MTBF (tempo médio entre falhas)
df["mtbf"] = df["Horas Operação"] / (df["Paradas"] + 1)

df.to_csv("output/kpis_processados.csv", index=False)

print("KPIs processados com sucesso.")
