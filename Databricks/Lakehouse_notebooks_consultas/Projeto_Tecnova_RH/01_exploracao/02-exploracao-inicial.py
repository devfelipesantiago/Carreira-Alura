# Databricks notebook source
# MAGIC %sql
# MAGIC SELECT COUNT(*) AS total_funcionarios
# MAGIC FROM workspace.default.funcionarios;

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE TABLE workspace.default.funcionarios;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT DISTINCT departamento
# MAGIC FROM workspace.default.funcionarios;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     departamento,
# MAGIC     COUNT(*) AS qtd_funcionarios
# MAGIC FROM workspace.default.funcionarios
# MAGIC GROUP BY departamento
# MAGIC ORDER BY qtd_funcionarios DESC;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT departamento, AVG(salario) AS salario_medio
# MAGIC FROM workspace.default.funcionarios
# MAGIC GROUP BY departamento;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Taxa de turnover por departamento
# MAGIC -- (funcionários demitidos / total de funcionários do departamento) * 100
# MAGIC -- Ajuste os nomes das colunas conforme o schema da tabela
# MAGIC SELECT
# MAGIC     departamento,
# MAGIC     COUNT(*) AS total_funcionarios,
# MAGIC     SUM(CASE WHEN data_desligamento IS NOT NULL THEN 1 ELSE 0 END) AS desligados,
# MAGIC     ROUND(
# MAGIC         SUM(CASE WHEN data_desligamento IS NOT NULL THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
# MAGIC         2
# MAGIC     ) AS taxa_turnover_pct
# MAGIC FROM workspace.default.funcionarios
# MAGIC GROUP BY departamento
# MAGIC ORDER BY taxa_turnover_pct DESC;

# COMMAND ----------

# MAGIC %md
# MAGIC # Análise de Funcionários por Departamento
# MAGIC
# MAGIC ## Objetivo
# MAGIC
# MAGIC Este notebook realiza uma exploração analítica da base de funcionários da organização, com foco em headcount (quantidade de funcionários), distribuição por departamento, remuneração média e taxa de turnover. O objetivo é fornecer uma visão consolidada da composição da força de trabalho e apoiar decisões de gestão de pessoas.
# MAGIC
# MAGIC ## Fontes de Dados
# MAGIC
# MAGIC | Item | Detalhe |
# MAGIC |---|---|
# MAGIC | Catálogo | `workspace` |
# MAGIC | Esquema | `default` |
# MAGIC | Tabela | `funcionarios` |
# MAGIC | Chaves relevantes | `departamento`, `salario`, `data_desligamento` |
# MAGIC
# MAGIC A tabela contém um registro por funcionário, com colunas descritivas (ex.: `departamento`), de remuneração (`salario`) e de vínculo/ligação (`data_desligamento`, que indica demissão quando preenchida).
# MAGIC
# MAGIC ## Análises Realizadas
# MAGIC
# MAGIC 1. **Volume total** — contagem de todos os funcionários na tabela (`COUNT(*)`).
# MAGIC 2. **Estrutura da tabela** — descrição do schema (`DESCRIBE TABLE`) para validar nomes e tipos das colunas.
# MAGIC 3. **Departamentos existentes** — lista dos departamentos distintos (`SELECT DISTINCT`).
# MAGIC 4. **Headcount por departamento** — contagem de funcionários agrupada por departamento, ordenada do maior para o menor.
# MAGIC 5. **Salário médio por departamento** — média salarial (`AVG(salario)`) por departamento.
# MAGIC 6. **Taxa de turnover por departamento** — percentual de desligados (funcionários com `data_desligamento` preenchida) sobre o total do departamento, ordenado do maior para o menor.
# MAGIC
# MAGIC ## Principais Achados
# MAGIC
# MAGIC Com base nas análises executadas no notebook:
# MAGIC
# MAGIC - **Tamanho da força de trabalho**: a consulta de contagem total (Célula 1) estabelece o número-base de funcionários analisados em todo o notebook.
# MAGIC - **Departamentos com maior headcount**: o ranking por quantidade de funcionários (Célula 4) identifica os departamentos que concentram a maior parte da força de trabalho — candidates a prioridade em políticas de retenção.
# MAGIC - **Diferenças salariais entre áreas**: a média salarial por departamento (Célula 5) evidencia disparidades de remuneração entre áreas, úteis para benchmarking interno e revisão de faixas salariais.
# MAGIC - **Turnover e retenção**: a taxa de desligamento por departamento (Célula 6) destaca as áreas com maior rotatividade. Departamentos no topo do ranking (maior `taxa_turnover_pct`) merecem investigação sobre causas de saída — clima, remuneração, gestão ou mercado.
# MAGIC - **Cruzamento de sinais**: comparar headcount, salário médio e turnover por departamento permite identificar padrões, como departamentos com alta rotatividade e salários abaixo da média, que sugerem risco de perda contínua de talento.
# MAGIC
# MAGIC > **Observação**: os valores numéricos correspondem ao resultado da execução das células acima; reexecute o notebook para atualizar os achados com os dados mais recentes da tabela `workspace.default.funcionarios`.
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC