# Databricks notebook source
# MAGIC %sql
# MAGIC SELECT nome_completo, departamento, salario
# MAGIC FROM workspace.default.funcionarios
# MAGIC WHERE data_desligamento IS NULL
# MAGIC LIMIT 10;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     departamento,
# MAGIC     COUNT(*) AS qtd_funcionarios,
# MAGIC     ROUND(SUM(salario), 2) AS folha_mensal,
# MAGIC     ROUND(AVG(salario), 2) AS salario_medio
# MAGIC FROM workspace.default.funcionarios
# MAGIC WHERE data_desligamento IS NULL
# MAGIC GROUP BY departamento
# MAGIC ORDER BY folha_mensal DESC;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     f.departamento,
# MAGIC     ROUND(SUM(f.salario) * 12, 2) AS gasto_anual_salarios,
# MAGIC     d.orcamento_anual,
# MAGIC     ROUND(SUM(f.salario) * 12 / d.orcamento_anual * 100, 2) AS pct_orcamento_usado
# MAGIC FROM workspace.default.funcionarios f
# MAGIC INNER JOIN workspace.default.departamentos d
# MAGIC     ON f.departamento = d.departamento
# MAGIC WHERE f.data_desligamento IS NULL
# MAGIC GROUP BY f.departamento, d.orcamento_anual
# MAGIC ORDER BY pct_orcamento_usado DESC;