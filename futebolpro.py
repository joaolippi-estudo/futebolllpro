"""
Consulta dados do Campeonato Brasileiro Série A usando a biblioteca basedosdados.
Requisitos:
- Python 3.7+
- Biblioteca basedosdados instalada
- Projeto no Google Cloud com billing ativo
"""

import basedosdados as bd
import pandas as pd

# Substitua pelo seu billing_id do Google Cloud
billing_id = "seu_billing_id_aqui"

# Consulta SQL para extrair dados detalhados das partidas
query = """
  SELECT
    dados.ano_campeonato,
    dados.data,
    dados.rodada,
    dados.estadio,
    dados.arbitro,
    dados.publico,
    dados.publico_max,
    dados.time_mandante,
    dados.time_visitante,
    dados.tecnico_mandante,
    dados.tecnico_visitante,
    dados.colocacao_mandante,
    dados.colocacao_visitante,
    dados.valor_equipe_titular_mandante,
    dados.valor_equipe_titular_visitante,
    dados.idade_media_titular_mandante,
    dados.idade_media_titular_visitante,
    dados.gols_mandante,
    dados.gols_visitante,
    dados.gols_1_tempo_mandante,
    dados.gols_1_tempo_visitante,
    dados.escanteios_mandante,
    dados.escanteios_visitante,
    dados.faltas_mandante,
    dados.faltas_visitante,
    dados.chutes_bola_parada_mandante,
    dados.chutes_bola_parada_visitante,
    dados.defesas_mandante,
    dados.defesas_visitante,
    dados.impedimentos_mandante,
    dados.impedimentos_visitante,
    dados.chutes_mandante,
    dados.chutes_visitante,
    dados.chutes_fora_mandante,
    dados.chutes_fora_visitante
  FROM `basedosdados.mundo_transfermarkt_competicoes.brasileirao_serie_a` AS dados
"""

# Executa a consulta e retorna um DataFrame
df = bd.read_sql(query=query, billing_project_id=billing_id)

# Exibe as primeiras linhas
print(df.head())

# Salva os dados em CSV para análise posterior
df.to_csv("dados_brasileirao.csv", index=False)
print("Dados salvos em 'dados_brasileirao.csv'")
