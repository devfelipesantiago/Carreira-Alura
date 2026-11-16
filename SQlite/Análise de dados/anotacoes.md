# 📘 Documento Geral: SQLite online: análise de dados com SQL

**Plataforma:** [Alura](https://cursos.alura.com.br/course/sqlite-online-analise-dados-sql)
**Objetivo do Curso:** Aplicar instruções SQL com mentalidade analítica para resolver problemas reais de negócios, extrair insights estratégicos e apoiar a tomada de decisão.

---

## 🗺️ Roadmap e Progresso

- [x] **Aula 01:** Demanda Black Friday *(Atividade 7: "Quantos dados temos?")*
- [ ] **Aula 02:** Conhecendo e preparando os dados
- [ ] **Aula 03:** A reunião
- [ ] **Aula 04:** Análises para o time de negócio
- [ ] **Aula 05:** Relatório de negócios

---

## 📚 Aula 01: Demanda Black Friday

### 1.1. Dicionário de Dados e Contexto Inicial *(Atividades 1 e 2)*

* Compreensão da estrutura do projeto e mapeamento das entidades/tabelas que compõem o cenário de demanda da Black Friday na empresa fictícia **Zoop MegaStore**.

### 1.2. Combinando Funções para a Análise de Dados *(Atividade 3)*

O foco desta etapa é ir além da sintaxe técnica das consultas e utilizar o SQL como ferramenta de **inteligência de negócios** para identificar tendências e avaliar resultados operacionais e financeiros.

| Função / Cláusula SQL        | Aplicação na Análise de Negócios                                                                                                                                        |
| :--------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **`COUNT`**                  | Mensurar volumes de vendas, frequência de transações e quantidade de clientes ativos em um recorte temporal.                                                            |
| **`SUM` e `AVG`**            | Avaliar desempenho financeiro calculando faturamento total e valores médios (como ticket médio).                                                                        |
| **`JOINs`**                  | Cruzar tabelas para revelar correlações entre diferentes áreas da operação (ex.: cruzamento entre vendas e estoque).                                                    |
| **`GROUP BY` e `ORDER BY`**  | Segmentar métricas por categorias, regiões ou períodos (`GROUP BY`) e ranquear resultados para identificar itens mais vendidos ou áreas de maior destaque (`ORDER BY`). |
| **Data e Hora (`STRFTIME`)** | Realizar análises temporais, identificar padrões de sazonalidade e mensurar o impacto de eventos específicos (como a Black Friday).                                     |

### 1.3. Conhecendo a Base de Dados e seu Schema *(Atividade 4)*

A base de dados utilizada é uma cópia idêntica do sistema transacional da loja e é composta por **7 tabelas principais**:

1. **`categorias`**: Contém `id_categoria` (PK) e `nome_categoria`.
2. **`clientes`**: Contém informações cadastrais (`id_cliente` (PK), `nome_cliente`, `idade`, `endereco`).
3. **`fornecedores`**: Essencial para o marketing identificar fornecedores-chave (`id_fornecedor` (PK), `nome`, `contato`).
4. **`itens_venda`**: Tabela associativa que resolve a relação de muitos-para-muitos entre vendas e produtos.
5. **`marcas`**: Permite analisar quais marcas destacam-se mais nas vendas (`id_marca` (PK), `nome`).
6. **`produtos`**: Tabela central (`id_produto` (PK), `nome_produto`, `preco`, `categoria_id`, `marca_id`, `fornecedor_id`, `data_estoque`, `status`).
7. **`vendas`**: Histórico de transações (`id_venda` (PK), `data_venda`, `total_venda`, `cliente_id`).

### 1.4. Preparação e Carregamento do Ambiente *(Atividades 5 e 6)*

* Importação e configuração do arquivo de banco de dados (`.db`) na ferramenta [SQLite online](https://cursos.alura.com.br/course/sqlite-online-analise-dados-sql) para iniciar as práticas de código com agilidade.

### 1.5. Consultas Iniciais e Quantificação de Dados *(Atividade 7)*

* **Consulta Básica (`SELECT * FROM tabela LIMIT 5`):** Utilizada para inspecionar as primeiras linhas das tabelas (como `categorias` e `produtos`) com cautela para não sobrecarregar ambientes de produção.
* **Uso da Função `COUNT(*)`:** Essencial para contabilizar o volume bruto de registros nas tabelas. Na prática, constatamos:
  * **10.000 produtos** registrados na tabela `produtos`.
  * **50.000 vendas** registradas na tabela `vendas`.
* **Criação de Alias (`AS`):** Prática fundamental para transformar dados brutos em informações interpretáveis para o negócio (ex.: `SELECT COUNT(*) AS Vendas_Totais FROM vendas;`), dando clareza analítica ao resultado.

---

### 1.6. Consolidação e Comparação de Registros com `UNION ALL` *(Atividade 8)*

* **Objetivo:** Evitar a execução de várias consultas isoladas para verificar o volume de linhas de cada tabela do banco.
* **Uso do `UNION ALL`:** Permite combinar o resultado de múltiplos `SELECT` em uma única tabela de saída. Diferente do `UNION`, o `UNION ALL` mantém todas as linhas e não elimina duplicatas (sendo ideal aqui, pois cada contagem refere-se a uma tabela distinta).
* **Exemplo de Query Prática:**
  ```sql
  SELECT COUNT(*) AS Qtd, 'Categorias' AS Tabela FROM categorias
  UNION ALL
  SELECT COUNT(*) AS Qtd, 'Clientes' AS Tabela FROM clientes
  UNION ALL
  SELECT COUNT(*) AS Qtd, 'Fornecedores' AS Tabela FROM fornecedores
  UNION ALL
  SELECT COUNT(*) AS Qtd, 'ItensVenda' AS Tabela FROM itens_venda
  UNION ALL
  SELECT COUNT(*) AS Qtd, 'Marcas' AS Tabela FROM marcas
  UNION ALL
  SELECT COUNT(*) AS Qtd, 'Produtos' AS Tabela FROM produtos
  UNION ALL
  SELECT COUNT(*) AS Qtd, 'Vendas' AS Tabela FROM vendas;

---

### 1.7. Desafio do Tratamento de Dados e Ajuste de Valores (Atividades 9 e 10)

* **Conceito de Dados Brutos (Raw Data):** Bases de dados transacionais reais costumam conter erros de digitação, falhas sistêmicas ou informações atípicas (ex.: um chocolate custando mais de R$ 1.350,00 e uma bola de futebol por R$ 24,00).

* **Importância da Limpeza:** Embora o foco principal da análise atual seja volumetria de vendas e não precificação unitária, a identificação e o tratamento de anomalias por meio de filtros SQL são etapas cruciais de governança e qualidade de dados antes de gerar relatórios estratégicos.

---

## 📚 Aula 02: Conhecendo e preparando os dados

### 2.1. Exploração com a Cláusula `LIMIT`

* **Necessidade:** Tabelas grandes (como `vendas`, com 50.000 registros) inviabilizam a leitura completa de uma só vez na tela.
* **Uso do `LIMIT`:** Permite extrair uma amostra controlada dos dados para inspecionar colunas, formatos e comportamentos transacionais sem sobrecarregar o ambiente.

```sql
  SELECT * FROM vendas LIMIT 5;
```

* Próximo foco: Investigar o período temporal das vendas (data_venda) para identificar a janela específica da Black Friday nas próximas aulas.

---

