# TechNova RH — SQL analítico no Databricks

> **Estado do projeto:** estudo aplicado desenvolvido no curso *Databricks: Lakehouse, notebooks e consultas com IA generativa* (Alura). A TechNova Brasil é uma empresa fictícia e os dados são dados de curso — nada aqui é resultado de uma operação real de RH.

## Objetivo

Responder, com SQL no Databricks, perguntas de People Analytics sobre a força de trabalho da TechNova: tamanho e distribuição do quadro, remuneração por departamento, rotatividade (turnover) e relação entre folha salarial e orçamento dos departamentos.

O contexto do curso é a camada **Bronze** da arquitetura medalhão: receber os dados brutos de RH (antes tratados manualmente em planilhas), explorá-los com SQL e extrair os primeiros insights. Limpeza/padronização (Silver) e consumo em BI (Gold) são escopo dos cursos seguintes da trilha.

## Fontes de dados

Os arquivos de origem estão em [`../Arquivos/`](../Arquivos/):

| Arquivo | Conteúdo | Registros |
|---|---|---:|
| `funcionarios_technova.csv` | Um registro por funcionário: `id_funcionario`, `nome_completo`, `genero`, `idade`, `departamento`, `cargo`, `salario`, `cidade`, `estado`, `data_admissao`, `data_desligamento`, `avaliacao_performance` | 500 |
| `departamentos_technova.csv` | Um registro por departamento: `departamento`, `diretor_responsavel`, `centro_custo`, `orcamento_anual`, `ano_criacao` | 8 |

No Databricks, os CSVs foram carregados como tabelas do Unity Catalog:

- `workspace.default.funcionarios`
- `workspace.default.departamentos`

Convenções usadas nas consultas:

- Funcionário **ativo** = `data_desligamento IS NULL`.
- **Turnover** de um departamento = desligados ÷ total de funcionários do departamento × 100.
- **Folha mensal** = soma de `salario` dos ativos; **gasto anual estimado** = folha mensal × 12.

## Perguntas respondidas

### Exploração inicial — [`01_exploracao/02-exploracao-inicial.py`](01_exploracao/02-exploracao-inicial.py)

Notebook em formato Databricks (células `%sql` e `%md`) com:

1. Volume total de funcionários (`COUNT(*)`);
2. Estrutura da tabela (`DESCRIBE TABLE`) para validar colunas e tipos;
3. Departamentos existentes (`SELECT DISTINCT`);
4. Headcount por departamento, ordenado do maior para o menor;
5. Salário médio por departamento (`AVG(salario)`);
6. Taxa de turnover por departamento, com `SUM(CASE WHEN ...)` e `ROUND`.

### Joins e orçamento — [`02_queries/nb_joins.py`](02_queries/nb_joins.py)

1. Amostra de funcionários ativos;
2. Por departamento: quantidade de ativos, folha mensal e salário médio;
3. `INNER JOIN` com `departamentos` para comparar o gasto anual estimado com salários ao `orcamento_anual` de cada departamento (`pct_orcamento_usado`).

### Consultas avulsas — `02_queries/*.dbquery.ipynb`

- Tempo de casa com `DATEDIFF(current_date(), data_admissao)`;
- Criação da tabela `workspace.default.resumo_departamentos` (CTAS) com ativos, folha, salário médio, orçamento e diretor responsável por departamento.

Os arquivos `.py` são notebooks exportados do Databricks (o SQL fica nas células `# MAGIC %sql`); os `.dbquery.ipynb` são consultas do SQL Editor. Não há código Python de processamento neste projeto — o foco é SQL analítico.

## Técnicas SQL aplicadas

- Agregações com `COUNT`, `SUM`, `AVG` e `ROUND`;
- `GROUP BY` + `ORDER BY` para rankings por departamento;
- `CASE WHEN` dentro de `SUM` para contagem condicional (desligados);
- Filtros de vínculo com `data_desligamento IS NULL`;
- `INNER JOIN` entre funcionários e departamentos pela chave `departamento`;
- Funções de data: `current_date()`, `current_timestamp()`, `DATEDIFF`;
- CTAS (`CREATE OR REPLACE TABLE ... AS SELECT`) para materializar um resumo;
- `DESCRIBE TABLE` e `SELECT DISTINCT` na exploração do schema.

## Achados (recalculados a partir dos CSVs do repositório)

Valores agregados conferidos diretamente nos arquivos de [`../Arquivos/`](../Arquivos/) em dezembro de 2026. São dados fictícios de curso; servem para demonstrar o método, não para concluir nada sobre uma empresa real.

- **Quadro total:** 500 funcionários, sendo 357 ativos e 143 desligados — turnover acumulado de **28,60%** na base.
- **Maior headcount:** Customer Success (76 registros; 54 ativos). **Menor:** RH (58 registros; 34 ativos).
- **Turnover por departamento:** RH lidera com **41,38%** (24 de 58), seguido de Operações (33,87%). Tecnologia tem a menor taxa: **21,31%**.
- **Salário médio (todos os registros):** Produto (R$ 10.720,76) e Tecnologia (R$ 10.556,50) no topo; Marketing na base (R$ 5.640,91).
- **Folha mensal dos ativos:** Tecnologia (R$ 492.119,18) e Produto (R$ 481.827,02) concentram os maiores valores.

| Departamento | Registros | Ativos | Turnover | Salário médio (todos) |
|---|---:|---:|---:|---:|
| Customer Success | 76 | 54 | 28,95% | R$ 8.247,80 |
| Operações | 62 | 41 | 33,87% | R$ 8.729,76 |
| Financeiro | 62 | 44 | 29,03% | R$ 8.666,38 |
| Tecnologia | 61 | 48 | 21,31% | R$ 10.556,50 |
| Comercial | 61 | 47 | 22,95% | R$ 6.924,72 |
| Produto | 60 | 45 | 25,00% | R$ 10.720,76 |
| Marketing | 60 | 44 | 26,67% | R$ 5.640,91 |
| RH | 58 | 34 | 41,38% | R$ 7.023,62 |

### Alerta de qualidade dos dados: folha × orçamento

Ao anualizar a folha dos ativos (folha mensal × 12) e comparar com o `orcamento_anual`, **todos os departamentos ultrapassam 100% do orçamento** — de 123,28% (Comercial) a 311,75% (Customer Success). Isso indica uma inconsistência da base fictícia (ou que o orçamento do departamento não é só folha salarial, ou que os salários/orçamentos foram gerados sem calibração entre si). A consulta está correta como método; a interpretação gerencial exige confirmar o que o `orcamento_anual` realmente cobre antes de qualquer conclusão.

## Como reproduzir no Databricks

1. Crie uma conta na **Databricks Free Edition** e abra o workspace.
2. Faça upload de `funcionarios_technova.csv` e `departamentos_technova.csv` (pasta [`../Arquivos/`](../Arquivos/)) e crie as tabelas `workspace.default.funcionarios` e `workspace.default.departamentos` a partir deles.
3. Importe `01_exploracao/02-exploracao-inicial.py` e `02_queries/nb_joins.py` como notebooks e execute as células na ordem, usando a conexão Serverless padrão da Free Edition.
4. Para as consultas avulsas, cole o SQL dos arquivos `.dbquery.ipynb` no SQL Editor. Atenção: a consulta de CTAS cria/substitui a tabela `resumo_departamentos` no seu workspace.

As anotações completas do curso, com o passo a passo de cada aula, estão em [`../Databricks_Lakehouse_notebooks_consultas.md`](../Databricks_Lakehouse_notebooks_consultas.md).

## Limitações

- **Dados fictícios de curso**, sem validação de qualidade prévia: é a camada Bronze, dados como chegam.
- Turnover calculado sobre o histórico completo da base, sem recorte de período — não é uma taxa mensal/anual de rotatividade.
- Salário médio mistura cargos e senioridades diferentes dentro do departamento; comparações entre áreas são apenas indicativas.
- A comparação folha × orçamento expõe a inconsistência descrita acima e não deve ser lida como estouro real de orçamento.
- Sem tratamento de nulos/duplicidades, sem testes automatizados e sem agendamento: o objetivo foi exploração e SQL analítico, não um pipeline de produção.

## Próximos passos naturais

- Camada Silver: tipagem, padronização de domínios e deduplicação com PySpark/Delta Lake;
- Turnover por período (admissões × desligamentos por mês) e por tempo de casa;
- Cruzamentos com `avaliacao_performance`, `cargo` e `genero` — sempre com metodologia e ressalvas explícitas antes de apresentar qualquer diferença entre grupos;
- Materializar a camada Gold e um dashboard de People Analytics.
