# SQLite online: análise de dados com SQL (Alura)

> **Objetivo destas anotações:** ser um guia prático de consulta. Quem ler deve conseguir entender os conceitos e executar as consultas mesmo sem ter assistido às aulas.

**Plataforma:** [Alura](https://cursos.alura.com.br/course/sqlite-online-analise-dados-sql)
**Objetivo do curso:** aplicar instruções SQL com mentalidade analítica para resolver problemas reais de negócios, extrair insights estratégicos e apoiar a tomada de decisão.
**Instrutor:** Igor do Nascimento.

## Como usar este documento

Para cada aula, siga sempre esta ordem:

1. **Objetivo** — o que você vai conseguir fazer ao final.
2. **Antes de começar** — o que precisa estar pronto.
3. **Passo a passo** — ações na ordem em que devem ser executadas.
4. **Código** — consultas prontas para copiar e adaptar.
5. **Resultado esperado** — como confirmar que deu certo.
6. **Erros comuns** — o que verificar quando algo não funcionar.
7. **Checklist** — marque somente depois de executar, não apenas de assistir.

> **Regra de ouro:** conceito sem prática vira só leitura. Ao terminar cada aula, execute pelo menos uma consulta com suas próprias mãos e anote o resultado.

> **Sobre os exercícios:** as soluções em "Solução comentada" são soluções próprias, escritas a partir do enunciado resumido — não são o gabarito oficial da Alura. Tente resolver antes de abrir.

> **Correções de schema conferidas no banco local** (`BD/banco_de_dados_vendas.db`): a coluna de categorias é `categorias.nome_categoria`, mas a de marcas é **`marcas.nome`** (não existe `nome_marca`). O fornecedor citado como "HorizonTraders" em rascunhos é, no banco, **`HorizonDistributors`**. As consultas deste documento já usam os nomes reais.

## Progresso do curso

| Aula | Tema | Status |
|---|---|---|
| 01 | Demanda Black Friday | Anotada |
| 02 | Conhecendo e preparando os dados | Anotada |
| 03 | A reunião | Anotada |
| 04 | Análises para o time de negócio | Anotada |
| 05 | Relatório de negócios | Anotada |

## O projeto do curso

- **Empresa fictícia:** Zoop MegaStore.
- **Problema:** a Black Friday se aproxima e o time de negócio precisa entender o comportamento de vendas para se preparar — quais meses vendem mais, quais fornecedores e categorias lideram em novembro, quem está em queda.
- **Fonte dos dados:** uma cópia do sistema transacional da loja, em um banco SQLite com **7 tabelas** e vendas de **2020 até outubro/2023**. Como a base termina antes de novembro/2023, a análise da Black Friday usa os novembros anteriores (2020, 2021 e 2022).
- **Ferramenta:** SQLite online, carregando o arquivo `.db` do curso. As mesmas consultas rodam em qualquer cliente SQLite (DB Browser, linha de comando, Python) apontando para o mesmo arquivo.

### O schema, em uma tabela

| Tabela | Colunas | Registros | Papel na análise |
|---|---|---:|---|
| `categorias` | `id_categoria` (PK), `nome_categoria` | 5 | Segmentar vendas por categoria |
| `clientes` | `id_cliente` (PK), `nome_cliente`, `idade`, `endereco` | 10.000 | Base cadastral de clientes |
| `fornecedores` | `id_fornecedor` (PK), `nome`, `contato` | 10 | Identificar fornecedores-chave para o marketing |
| `itens_venda` | `venda_id`, `produto_id` (PK composta) | 150.034 | Associativa muitos-para-muitos entre vendas e produtos |
| `marcas` | `id_marca` (PK), `nome` | 10 | Quais marcas se destacam nas vendas |
| `produtos` | `id_produto` (PK), `nome_produto`, `preco`, `categoria_id`, `marca_id`, `fornecedor_id`, `data_estoque`, `status` | 10.000 | Tabela central: liga categoria, marca e fornecedor |
| `vendas` | `id_venda` (PK), `data_venda`, `total_venda`, `cliente_id` | 50.000 | Histórico de transações |

### Como as tabelas se conectam

Quase toda análise do curso segue o mesmo caminho de `JOIN`s:

```sql
FROM vendas v
JOIN itens_venda iv ON iv.venda_id = v.id_venda
JOIN produtos p     ON p.id_produto = iv.produto_id
-- a partir de produtos, conforme a pergunta:
JOIN fornecedores f ON f.id_fornecedor = p.fornecedor_id
JOIN marcas m       ON m.id_marca = p.marca_id
JOIN categorias c   ON c.id_categoria = p.categoria_id
```

Guarde a distinção que aparece o curso inteiro: **contar vendas** é contar linhas de `vendas` (50.000); **contar itens vendidos** é contar linhas de `itens_venda` (150.034, cerca de 3 itens por venda). Misturar os dois muda todos os números do relatório.

---

## Aula 01 · Demanda Black Friday

### Objetivo

Entender o cenário da Zoop MegaStore, conhecer as 7 tabelas, carregar o banco no SQLite online e fazer as primeiras consultas de volumetria com `COUNT(*)`, aliases e `UNION ALL`.

### Antes de começar

- Arquivo do banco de dados (`.db`) do curso em mãos.
- Acesso à ferramenta SQLite online (ou outro cliente SQLite).

### Conceito central: SQL como ferramenta de negócio

O foco não é a sintaxe pela sintaxe: cada função responde a uma pergunta de negócio.

| Função / cláusula | Pergunta de negócio que ela responde |
|---|---|
| `COUNT` | Quantas vendas, transações ou clientes ativos em um período? |
| `SUM` e `AVG` | Qual o faturamento total? Qual o ticket médio? |
| `JOIN`s | Como áreas diferentes se relacionam (ex.: vendas × estoque, vendas × fornecedor)? |
| `GROUP BY` e `ORDER BY` | Como a métrica se segmenta por categoria/região/período, e quem lidera o ranking? |
| `strftime` (data e hora) | Há sazonalidade? Qual o impacto de um evento como a Black Friday? |

### Passo 1 — Mapear o dicionário de dados

Antes de consultar, compreenda as entidades do cenário: o que cada tabela representa e como elas se ligam (veja "O schema, em uma tabela" no início deste documento). Análise sem dicionário de dados vira chute: você não sabe se está contando vendas ou itens, nem qual coluna guarda o nome da categoria.

### Passo 2 — Carregar o banco no SQLite online

1. Abra a ferramenta SQLite online do curso.
2. Importe o arquivo `.db` fornecido.
3. Confirme que as 7 tabelas aparecem: `categorias`, `clientes`, `fornecedores`, `itens_venda`, `marcas`, `produtos`, `vendas`.

**Resultado esperado:** as 7 tabelas visíveis e consultáveis.

### Passo 3 — Inspecionar amostras com `LIMIT`

```sql
SELECT * FROM categorias LIMIT 5;
SELECT * FROM produtos LIMIT 5;
```

O `LIMIT` mostra as primeiras linhas sem despejar a tabela inteira na tela — cautela básica em qualquer ambiente, principalmente produção.

### Passo 4 — Quantificar com `COUNT(*)` e alias

```sql
SELECT COUNT(*) AS Vendas_Totais FROM vendas;
SELECT COUNT(*) AS Produtos_Totais FROM produtos;
```

**Resultado esperado:** **50.000 vendas** e **10.000 produtos**. O alias (`AS`) transforma o número bruto em informação legível para o negócio: `Vendas_Totais` comunica, `COUNT(*)` não.

### Passo 5 — Contar todas as tabelas de uma vez com `UNION ALL`

Em vez de sete consultas isoladas, combine os resultados em uma única saída:

```sql
SELECT COUNT(*) AS Qtd, 'Categorias'   AS Tabela FROM categorias
UNION ALL
SELECT COUNT(*) AS Qtd, 'Clientes'     AS Tabela FROM clientes
UNION ALL
SELECT COUNT(*) AS Qtd, 'Fornecedores' AS Tabela FROM fornecedores
UNION ALL
SELECT COUNT(*) AS Qtd, 'ItensVenda'   AS Tabela FROM itens_venda
UNION ALL
SELECT COUNT(*) AS Qtd, 'Marcas'       AS Tabela FROM marcas
UNION ALL
SELECT COUNT(*) AS Qtd, 'Produtos'     AS Tabela FROM produtos
UNION ALL
SELECT COUNT(*) AS Qtd, 'Vendas'       AS Tabela FROM vendas;
```

`UNION ALL` mantém todas as linhas, sem eliminar duplicatas — ideal aqui, porque cada contagem se refere a uma tabela distinta. (O `UNION` sem `ALL` gastaria tempo deduplicando e poderia esconder contagens iguais de tabelas diferentes.)

**Resultado esperado:** 7 linhas com as volumetrias da tabela de schema no início deste documento.

### Passo 6 — Reconhecer o problema dos dados brutos

Bases transacionais reais contêm erros de digitação, falhas sistêmicas e valores atípicos — no curso, exemplos como um chocolate custando mais de R$ 1.350,00 e uma bola de futebol por R$ 24,00. Mesmo que o foco atual seja volumetria (não precificação), identificar e tratar anomalias com filtros SQL é governança e qualidade de dados: relatório estratégico sobre dado sujo é decisão errada com gráfico bonito.

### Erros comuns

- **Contar a tabela errada:** `COUNT(*)` em `itens_venda` (150.034) não é "quantidade de vendas" (50.000).
- **Sem alias:** o resultado sai com o nome da expressão e ninguém do negócio entende a coluna.
- **`SELECT *` sem `LIMIT`** em tabela grande: trava a tela e, em produção, pode pesar no banco.

### Checklist

- [ ] Banco carregado e 7 tabelas visíveis
- [ ] Amostras inspecionadas com `LIMIT`
- [ ] Contagens conferidas: 50.000 vendas, 10.000 produtos
- [ ] Consulta `UNION ALL` executada com as 7 volumetrias

---

## Aula 02 · Conhecendo e preparando os dados

### Objetivo

Explorar as tabelas de apoio, confirmar as volumetrias e usar `strftime` para enxergar o comportamento temporal das vendas — e isolar os meses de Black Friday.

### Antes de começar

- Banco carregado (Aula 01) e contagens conferidas.

### Passo 1 — Explorar as tabelas pequenas por inteiro

Categorias, fornecedores e marcas têm 5–10 linhas: dá para olhar tudo.

```sql
SELECT * FROM categorias;    -- 5 categorias: Eletrônicos, Vestuário, Alimentos, Livros, Esportes
SELECT * FROM fornecedores;  -- 10 fornecedores
SELECT * FROM marcas;        -- 10 marcas
```

### Passo 2 — Amostrar a tabela grande com `LIMIT`

`vendas` tem 50.000 registros: leitura completa na tela é inviável.

```sql
SELECT * FROM vendas LIMIT 5;
```

Confira o formato de `data_venda` — é ele que permite a análise temporal dos próximos passos.

### Passo 3 — Vendas por ano com `strftime`

`strftime(formato, data)` extrai pedaços de uma data como texto. Formatos mais usados:

| Formato | Significado | Exemplo |
|---|---|---|
| `%Y` | Ano com 4 dígitos | `2022` |
| `%m` | Mês (01–12) | `11` |
| `%d` | Dia do mês | `25` |
| `%H` / `%M` / `%S` | Hora / minuto / segundo | `14` / `30` / `05` |
| `%j` | Dia do ano (001–366) | `329` |
| `%W` | Semana do ano | `47` |
| `%w` | Dia da semana (0 = domingo) | `5` |

```sql
SELECT strftime('%Y', data_venda) AS Ano,
       COUNT(*) AS Total_Vendas
FROM vendas
GROUP BY Ano
ORDER BY Ano;
```

**Resultado esperado:**

| Ano | Vendas |
|---|---:|
| 2020 | 9.132 |
| 2021 | 13.623 |
| 2022 | 18.071 |
| 2023 | 9.174 |

2023 tem menos vendas porque a base vai só até outubro — não é queda de desempenho, é ano incompleto. Ler o resultado sem esse contexto gera conclusão errada.

### Passo 4 — Descer para ano + mês

```sql
SELECT strftime('%Y', data_venda) AS Ano,
       strftime('%m', data_venda) AS Mes,
       COUNT(*) AS Total_Vendas
FROM vendas
GROUP BY Ano, Mes
ORDER BY Ano, Mes;
```

**Resultado esperado:** a série mensal mostra novembro como pico recorrente — é o ciclo da Black Friday aparecendo nos dados.

### Passo 5 — Isolar os meses de interesse (jan, nov, dez)

Para comparar o mês da Black Friday com os vizinhos de fim/início de ano:

```sql
SELECT strftime('%Y', data_venda) AS Ano,
       strftime('%m', data_venda) AS Mes,
       COUNT(*) AS Total_Vendas
FROM vendas
WHERE Mes = '01' OR Mes = '11' OR Mes = '12'
GROUP BY Ano, Mes
ORDER BY Ano, Mes;
```

**Resultado esperado (exemplos):** 2020-01 = 1.070, 2020-11 = 1.628, 2020-12 = 1.151, 2023-01 = 1.598. Novembro vende bem acima dos meses ao redor — a demanda da Black Friday é real e mensurável.

> No SQLite, o `WHERE` aceita referenciar o alias (`Mes`) — é uma extensão que outros bancos não permitem. Em SQL portável, repita a expressão: `WHERE strftime('%m', data_venda) IN ('01', '11', '12')`.

### Exercício — Avaliações escolares

Em um banco escolar com a tabela `avaliacoes` (coluna `data_avaliacao`), conte as avaliações por ano e, depois, por ano e mês.

<details>
<summary>Solução comentada (solução própria, não é o gabarito oficial)</summary>

É a mesma técnica dos Passos 3 e 4, trocando a tabela e a coluna de data:

```sql
-- Por ano
SELECT strftime('%Y', data_avaliacao) AS Ano,
       COUNT(*) AS Total_Avaliacoes
FROM avaliacoes
GROUP BY Ano
ORDER BY Ano;

-- Por ano e mês
SELECT strftime('%Y', data_avaliacao) AS Ano,
       strftime('%m', data_avaliacao) AS Mes,
       COUNT(*) AS Total_Avaliacoes
FROM avaliacoes
GROUP BY Ano, Mes
ORDER BY Ano, Mes;
```

O padrão é reutilizável: `strftime` extrai o recorte temporal, `GROUP BY` agrupa, `COUNT(*)` mede o volume.

</details>

### Erros comuns

- **Comparar ano incompleto com ano cheio** (2023 até outubro) e concluir "queda".
- **Esquecer as aspas no mês:** `strftime` devolve texto; compare com `'11'`, não com `11` — e com zero à esquerda (`'01'`, não `'1'`).
- **Confundir `%M` (minuto) com `%m` (mês).**

### Checklist

- [ ] Tabelas de apoio exploradas (5 categorias, 10 fornecedores, 10 marcas)
- [ ] Vendas por ano conferidas (9.132 / 13.623 / 18.071 / 9.174)
- [ ] Série ano+mês executada e pico de novembro identificado
- [ ] Filtro jan/nov/dez executado

---

## Aula 03 · A reunião

### Objetivo

Preparar consultas para uma reunião trimestral: cruzar fornecedor × mês com `JOIN`s, ranquear com `ORDER BY`, validar os totais e documentar as consultas para outra pessoa conseguir reutilizá-las.

### Antes de começar

- Caminho de `JOIN`s decorado (início deste documento): `vendas → itens_venda → produtos → fornecedores/categorias/marcas`.
- Clareza sobre a métrica: aqui contamos **itens vendidos** (`COUNT(iv.produto_id)`), não vendas.

### Passo 1 — Itens vendidos por fornecedor e mês

```sql
SELECT f.nome AS Nome_Fornecedor,
       strftime('%Y-%m', v.data_venda) AS "Ano/Mes",
       COUNT(iv.produto_id) AS Qtd_Vendas
FROM vendas v
JOIN itens_venda iv ON iv.venda_id = v.id_venda
JOIN produtos p     ON p.id_produto = iv.produto_id
JOIN fornecedores f ON f.id_fornecedor = p.fornecedor_id
GROUP BY Nome_Fornecedor, "Ano/Mes"
ORDER BY Nome_Fornecedor, "Ano/Mes";
```

**Resultado esperado:** uma linha por fornecedor/mês. Lendo a série, a **NebulaNetworks** aparece como a mais fraca (pior desempenho em novembro/2022) e a **AstroSupply** como a mais forte — esse contraste vira o fio condutor das próximas aulas.

### Passo 2 — Ranking de fornecedores em novembro

Recorte para o mês da Black Friday e ordene do maior para o menor:

```sql
SELECT f.nome AS Nome_Fornecedor,
       COUNT(iv.produto_id) AS Qtd_Vendas
FROM vendas v
JOIN itens_venda iv ON iv.venda_id = v.id_venda
JOIN produtos p     ON p.id_produto = iv.produto_id
JOIN fornecedores f ON f.id_fornecedor = p.fornecedor_id
WHERE strftime('%m', v.data_venda) = '11'
  AND strftime('%Y', v.data_venda) = '2022'
GROUP BY Nome_Fornecedor
ORDER BY Qtd_Vendas DESC;
```

**Resultado esperado (novembro/2022, o último novembro completo da base):** AstroSupply lidera com **1.830** itens, seguida da HorizonDistributors com **1.735**; a NebulaNetworks fica na lanterna do recorte.

`ORDER BY ... DESC` é o que transforma lista em ranking: sem ele, a ordem de saída é arbitrária e a "liderança" é ilusão. `ASC` (padrão) ordena do menor para o maior.

### Passo 3 — Ranking de categorias em novembro

Mesma estrutura, trocando o `JOIN` final para `categorias` — atenção ao nome real da coluna, `nome_categoria`:

```sql
SELECT c.nome_categoria AS Categoria,
       COUNT(iv.produto_id) AS Qtd_Vendas
FROM vendas v
JOIN itens_venda iv ON iv.venda_id = v.id_venda
JOIN produtos p     ON p.id_produto = iv.produto_id
JOIN categorias c   ON c.id_categoria = p.categoria_id
WHERE strftime('%m', v.data_venda) = '11'
  AND strftime('%Y', v.data_venda) = '2022'
GROUP BY Categoria
ORDER BY Qtd_Vendas DESC;
```

**Resultado esperado (novembro/2022):** Eletrônicos **2.808**, Vestuário **2.609**, Esportes 1.454, Alimentos 1.425 e Livros **1.407** (menor). Para a Black Friday, o esforço de estoque e marketing rende mais em Eletrônicos e Vestuário.

### Passo 4 — Validar os totais antes da reunião

Número que vai para a reunião precisa fechar com a base:

```sql
-- Total geral de itens
SELECT COUNT(*) AS Total_Itens FROM itens_venda;  -- 150.034

-- Soma dos novembros agrupados deve bater com a contagem direta
SELECT SUM(Qtd) AS Total_Novembros
FROM (
    SELECT COUNT(iv.produto_id) AS Qtd
    FROM vendas v
    JOIN itens_venda iv ON iv.venda_id = v.id_venda
    WHERE strftime('%m', v.data_venda) = '11'
    GROUP BY strftime('%Y', v.data_venda)
);
```

**Resultado esperado:** 150.034 itens no total; a subquery soma os três novembros sem perder nem duplicar linhas. Se os dois caminhos divergem, há `JOIN` multiplicando linhas ou filtro errado — investigue antes de apresentar.

### Passo 5 — Dever de casa: CSV mensal da NebulaNetworks

Exportar a série mensal de um fornecedor específico, sem a coluna do nome (o arquivo já é dele), ordenada por mês e com cabeçalho:

```sql
SELECT strftime('%Y-%m', v.data_venda) AS "Ano/Mes",
       COUNT(iv.produto_id) AS Qtd_Vendas
FROM vendas v
JOIN itens_venda iv ON iv.venda_id = v.id_venda
JOIN produtos p     ON p.id_produto = iv.produto_id
JOIN fornecedores f ON f.id_fornecedor = p.fornecedor_id
WHERE f.nome = 'NebulaNetworks'
GROUP BY "Ano/Mes"
ORDER BY "Ano/Mes";
```

Depois, exporte o resultado como CSV **com cabeçalho** pela ferramenta. Arquivo sem cabeçalho obriga quem recebe a adivinhar as colunas.

### Passo 6 — Documentar a consulta

Consulta que só o autor entende morre com ele. Padrão mínimo:

```sql
-- Objetivo: itens vendidos por fornecedor em novembro/2022 (preparo Black Friday)
-- Autor: Felipe | Data: 2026-12-14
-- Métrica: itens (itens_venda), não vendas
SELECT ...
```

- Comentário `--` com objetivo, autor e data no topo.
- Aliases legíveis (`Nome_Fornecedor`, `Qtd_Vendas`), não `f.nome` cru.
- Blocos organizados: `SELECT`, `FROM`/`JOIN`, `WHERE`, `GROUP BY`, `ORDER BY`, um por linha.

### Erros comuns

- **Nome de coluna errado:** `categorias.nome` não existe — é `nome_categoria`; já em `marcas` e `fornecedores` é só `nome`. Confira o schema antes de culpar a consulta.
- **Ranking sem `ORDER BY`:** a primeira linha não é o líder.
- **Não validar:** apresentar total que não fecha com `COUNT(*)` da tabela.
- **Alias com barra sem aspas:** `"Ano/Mes"` precisa das aspas duplas por causa do `/`.

### Checklist

- [ ] Fornecedor × mês executado e NebulaNetworks/AstroSupply identificadas
- [ ] Rankings de novembro/2022 conferidos (AstroSupply 1.830; Eletrônicos 2.808)
- [ ] Total de 150.034 itens validado por dois caminhos
- [ ] CSV da NebulaNetworks exportado com cabeçalho
- [ ] Consultas documentadas com objetivo/autor/data

---

## Aula 04 · Análises para o time de negócio

### Objetivo

Transformar contagens em leitura de tendência: série temporal mensal, comparação de fornecedores lado a lado com `SUM(CASE WHEN ...)` e participação percentual de cada categoria/marca/fornecedor no total.

### Antes de começar

- Consultas da Aula 03 funcionando (fornecedor × mês, rankings de novembro).

### Conceito central: tendência pede série, não foto

Uma contagem isolada ("vendemos X em novembro") não diz se o negócio cresce ou encolhe. A **série temporal** — a mesma métrica mês a mês — mostra direção, ritmo e sazonalidade. É a diferença entre planilha de números soltos e análise: o SQL entrega a série ordenada e repetível; a planilha entra depois, para gráfico e apresentação, não como fonte da verdade.

### Passo 1 — Série mensal de vendas

```sql
SELECT strftime('%Y-%m', data_venda) AS "Ano/Mes",
       COUNT(*) AS Total_Vendas
FROM vendas
GROUP BY "Ano/Mes"
ORDER BY "Ano/Mes";
```

**Resultado esperado:** crescimento ano a ano com picos todo novembro (1.628 em 2020, 2.471 em 2021, 3.200 em 2022) e vales nos meses seguintes.

### Passo 2 — Comparar fornecedores lado a lado

Para colocar três fornecedores em colunas da mesma série, some condicionalmente com `CASE WHEN`:

```sql
SELECT strftime('%Y-%m', v.data_venda) AS "Ano/Mes",
       SUM(CASE WHEN f.nome = 'NebulaNetworks'     THEN 1 ELSE 0 END) AS Qtd_NebulaNetworks,
       SUM(CASE WHEN f.nome = 'HorizonDistributors' THEN 1 ELSE 0 END) AS Qtd_HorizonDistributors,
       SUM(CASE WHEN f.nome = 'AstroSupply'        THEN 1 ELSE 0 END) AS Qtd_AstroSupply
FROM vendas v
JOIN itens_venda iv ON iv.venda_id = v.id_venda
JOIN produtos p     ON p.id_produto = iv.produto_id
JOIN fornecedores f ON f.id_fornecedor = p.fornecedor_id
GROUP BY "Ano/Mes"
ORDER BY "Ano/Mes";
```

Cada linha de `itens_venda` contribui `1` para a coluna do seu fornecedor e `0` para as outras; o `SUM` por mês fecha a contagem. É a técnica de "pivot" do SQL.

**Resultado esperado:** AstroSupply e HorizonDistributors crescem nos novembros; a **NebulaNetworks fica para trás e em queda relativa** — em novembro/2022 são 529 itens contra 1.830 da AstroSupply. É a evidência que o time de negócio precisa para renegociar ou substituir esse fornecedor.

### Passo 3 — Participação percentual por categoria

Percentual responde "de cada 100 itens vendidos, quantos são de cada categoria?":

```sql
SELECT c.nome_categoria AS Categoria,
       COUNT(iv.produto_id) AS Qtd_Vendas,
       ROUND(100.0 * COUNT(iv.produto_id) / (SELECT COUNT(*) FROM itens_venda), 2) || '%' AS Percentual
FROM itens_venda iv
JOIN produtos p   ON p.id_produto = iv.produto_id
JOIN categorias c ON c.id_categoria = p.categoria_id
GROUP BY Categoria
ORDER BY Qtd_Vendas DESC;
```

Detalhes que fazem a consulta funcionar:

- **`100.0` com decimal** força divisão real. Com `100` inteiro, o SQLite faz divisão inteira e o percentual sai truncado/zerado.
- A **subquery** `(SELECT COUNT(*) FROM itens_venda)` traz o total (150.034) para dentro do cálculo.
- `ROUND(..., 2)` arredonda para 2 casas e `|| '%'` concatena o símbolo.

**Resultado esperado:** Eletrônicos lidera com ~28,96% dos itens, Vestuário ~27,51%, e Livros fecha com ~14,40%. Somando os percentuais, o total fecha em ~100% (diferenças de centésimos são arredondamento).

### Passo 4 — Mão na massa: replicar o percentual por marca e fornecedor

A mesma consulta, trocando o `JOIN` e a coluna de nome — lembrando que em `marcas` a coluna é `nome`:

```sql
-- Por marca
SELECT m.nome AS Marca,
       COUNT(iv.produto_id) AS Qtd_Vendas,
       ROUND(100.0 * COUNT(iv.produto_id) / (SELECT COUNT(*) FROM itens_venda), 2) || '%' AS Percentual
FROM itens_venda iv
JOIN produtos p ON p.id_produto = iv.produto_id
JOIN marcas m   ON m.id_marca = p.marca_id
GROUP BY Marca
ORDER BY Qtd_Vendas DESC;

-- Por fornecedor: troque marcas m por fornecedores f
-- (f.id_fornecedor = p.fornecedor_id, f.nome AS Fornecedor)
```

**Resultado esperado:** BluePeak lidera as marcas com ~21,37% dos itens. Nos fornecedores, AstroSupply e HorizonDistributors concentram a maior fatia — e a NebulaNetworks, a menor entre os três acompanhados.

### Exercício — Análise avançada

Monte, em uma única consulta, a série mensal com os três fornecedores (Passo 2) restrita aos meses de novembro, para comparar só as Black Fridays.

<details>
<summary>Solução comentada (solução própria, não é o gabarito oficial)</summary>

Basta acrescentar o filtro de mês antes do `GROUP BY`:

```sql
SELECT strftime('%Y-%m', v.data_venda) AS "Ano/Mes",
       SUM(CASE WHEN f.nome = 'NebulaNetworks'      THEN 1 ELSE 0 END) AS Qtd_NebulaNetworks,
       SUM(CASE WHEN f.nome = 'HorizonDistributors' THEN 1 ELSE 0 END) AS Qtd_HorizonDistributors,
       SUM(CASE WHEN f.nome = 'AstroSupply'         THEN 1 ELSE 0 END) AS Qtd_AstroSupply
FROM vendas v
JOIN itens_venda iv ON iv.venda_id = v.id_venda
JOIN produtos p     ON p.id_produto = iv.produto_id
JOIN fornecedores f ON f.id_fornecedor = p.fornecedor_id
WHERE strftime('%m', v.data_venda) = '11'
GROUP BY "Ano/Mes"
ORDER BY "Ano/Mes";
```

Saem três linhas (2020-11, 2021-11, 2022-11) e a distância da NebulaNetworks para os outros dois fica evidente: ela cresce em número absoluto, mas perde participação a cada Black Friday.

</details>

### Erros comuns

- **Divisão inteira:** `100 * qtd / total` zera/trunca; use `100.0`.
- **Percentual sobre a base errada:** dividir itens por total de vendas (50.000) infla tudo para mais de 100%.
- **`CASE WHEN` sem `ELSE 0`:** linhas de outros fornecedores viram `NULL` e o `SUM` pode sair `NULL` em mês sem o fornecedor.
- **Nome de fornecedor digitado errado** (`HorizonTraders`): a coluna volta zerada sem erro nenhum — confira os nomes com `SELECT * FROM fornecedores`.

### Checklist

- [ ] Série mensal executada e picos de novembro conferidos
- [ ] Comparação dos 3 fornecedores executada; queda relativa da NebulaNetworks identificada
- [ ] Percentual por categoria somando ~100%
- [ ] Percentual replicado por marca e por fornecedor

---

## Aula 05 · Relatório de negócios

### Objetivo

Fechar o ciclo: medir a sazonalidade, comparar múltiplos períodos com métricas e KPIs usando `WITH` (CTE), e montar um relatório com storytelling — contexto, evidência e recomendação — sem inventar conclusão que a consulta não sustenta.

### Antes de começar

- Série mensal (Aula 04, Passo 1) e rankings de novembro (Aula 03) prontos para exportar.

### Conceito central: sazonalidade, métrica e KPI

- **Sazonalidade** é o padrão que se repete em ciclos (aqui, o pico de novembro todo ano). Reconhecer o padrão permite planejar estoque, equipe e marketing **antes** do pico, não durante.
- **Métrica** é o número medido (vendas em novembro/2022 = 3.200).
- **KPI** é a métrica ligada a uma meta ou comparação que orienta decisão (variação de novembro/2022 contra a média dos novembros anteriores = +56,14%).

### Passo 1 — Quadro geral e gráfico da sazonalidade

1. Execute a série mensal da Aula 04.
2. Exporte o resultado como `quadro_geral.csv` (com cabeçalho).
3. Gere um gráfico de linha (mês × vendas) na planilha ou ferramenta de BI.

**Resultado esperado:** a linha sobe ano a ano e faz pico todo novembro, chegando a ~3.200 vendas em novembro/2022. O gráfico é a prova visual da sazonalidade para quem não lê SQL.

### Passo 2 — Comparar os novembros

```sql
SELECT strftime('%Y', data_venda) AS Ano,
       COUNT(*) AS Vendas_Novembro
FROM vendas
WHERE strftime('%m', data_venda) = '11'
GROUP BY Ano
ORDER BY Ano;
```

**Resultado esperado:** 2020 = **1.628**, 2021 = **2.471**, 2022 = **3.200**. Cada Black Friday vende bem mais que a anterior.

### Passo 3 — Organizar com `WITH` (CTE) e calcular a variação

`WITH` nomeia uma subconsulta e permite reutilizá-la na consulta principal, deixando o raciocínio em etapas legíveis:

```sql
WITH Vendas_Novembro AS (
    SELECT strftime('%Y', data_venda) AS Ano,
           COUNT(*) AS Qtd
    FROM vendas
    WHERE strftime('%m', data_venda) = '11'
    GROUP BY Ano
)
SELECT
    (SELECT AVG(Qtd) FROM Vendas_Novembro WHERE Ano IN ('2020', '2021')) AS Media_2020_2021,
    (SELECT Qtd FROM Vendas_Novembro WHERE Ano = '2022') AS Novembro_2022,
    ROUND(
        ((SELECT Qtd FROM Vendas_Novembro WHERE Ano = '2022')
         - (SELECT AVG(Qtd) FROM Vendas_Novembro WHERE Ano IN ('2020', '2021')))
        / (SELECT AVG(Qtd) FROM Vendas_Novembro WHERE Ano IN ('2020', '2021')) * 100,
        2
    ) || '%' AS Variacao;
```

**Resultado esperado:** média 2020–2021 = **2.049,5** vendas; novembro/2022 = **3.200**; variação = **+56,14%**. Esse é o KPI da capa do relatório: a última Black Friday superou em mais da metade a média das duas anteriores.

O mesmo recurso serve para recortes menores, por exemplo produtos de uma categoria:

```sql
WITH Produtos_Categoria AS (
    SELECT p.*
    FROM produtos p
    JOIN categorias c ON c.id_categoria = p.categoria_id
    WHERE c.nome_categoria = 'Eletrônicos'
)
SELECT COUNT(*) AS Qtd_Produtos_Eletronicos FROM Produtos_Categoria;
```

### Passo 4 — Montar o relatório

Estrutura que amarra as aulas anteriores:

1. **Capa e sumário** — título, período analisado, perguntas respondidas.
2. **Quadro geral** — série mensal e gráfico de sazonalidade (Passo 1).
3. **Comparação de períodos** — novembros lado a lado e o KPI de +56,14% (Passos 2 e 3).
4. **Fornecedor em queda** — série comparativa da Aula 04 mostrando a NebulaNetworks perdendo participação.
5. **Categorias e marcas** — rankings e percentuais (Aulas 03 e 04).
6. **Conclusão e recomendação** — somente o que as consultas sustentam.

> **Regra do relatório:** não invente conclusão sem consulta. Se o número não foi medido, ele não entra — ou entra marcado como hipótese a validar.

### Passo 5 — Storytelling com dados

Número solto não convence; narrativa com evidência, sim. Para cada achado, monte três frases:

1. **Contexto:** "A Black Friday é o pico anual da Zoop MegaStore."
2. **Evidência:** "Novembro/2022 teve 3.200 vendas, +56,14% sobre a média de 2020–2021; Eletrônicos e Vestuário concentraram os itens."
3. **Recomendação:** "Reforçar estoque de Eletrônicos/Vestuário e revisar o contrato da NebulaNetworks, cuja participação caiu a cada novembro."

### Exercícios — Mão na massa (10 práticas) e projeto final

A bateria de práticas reaplica as consultas das Aulas 02–04 em novos recortes (contagens por período, rankings, percentuais, comparações) e fecha com CTE. Exemplo do padrão esperado — categoria líder em novembro contra a média das categorias:

<details>
<summary>Solução comentada de exemplo (solução própria, não é o gabarito oficial)</summary>

```sql
WITH Itens_Novembro_Categoria AS (
    SELECT c.nome_categoria AS Categoria,
           COUNT(iv.produto_id) AS Qtd
    FROM vendas v
    JOIN itens_venda iv ON iv.venda_id = v.id_venda
    JOIN produtos p     ON p.id_produto = iv.produto_id
    JOIN categorias c   ON c.id_categoria = p.categoria_id
    WHERE strftime('%m', v.data_venda) = '11'
    GROUP BY Categoria
)
SELECT Categoria,
       Qtd,
       (SELECT ROUND(AVG(Qtd), 2) FROM Itens_Novembro_Categoria) AS Media_Categorias
FROM Itens_Novembro_Categoria
ORDER BY Qtd DESC
LIMIT 1;
```

A CTE calcula os itens de novembro por categoria uma única vez; a consulta principal pega a líder (`ORDER BY ... DESC LIMIT 1`) e a compara com a média — Eletrônicos lidera bem acima da média das cinco categorias.

</details>

### Exercícios — Gerenciamento escolar (10 práticas)

No banco escolar (`avaliacoes`, `alunos`, `disciplinas`), as práticas reaplicam o mesmo repertório: `COUNT`/`AVG` por disciplina ou aluno, rankings com `ORDER BY ... DESC LIMIT 1` (ex.: maior média) e recortes temporais com `strftime` (Aula 02). A técnica não muda — muda o domínio; é assim que se confirma que o aprendizado transferiu.

### Erros comuns

- **KPI sem base de comparação:** "+56%" sem dizer "sobre a média de 2020–2021" não significa nada.
- **CTE que ninguém lê:** nomear a etapa (`Vendas_Novembro`) é o que dá legibilidade; `WITH t AS (...)` desperdiça o recurso.
- **Gráfico sem exportar com cabeçalho:** a planilha recebe números órfãos.
- **Conclusão além do dado:** a base termina em outubro/2023; projetar novembro/2023 como fato é invenção — no máximo, estimativa declarada.

### Checklist

- [ ] `quadro_geral.csv` exportado e gráfico de sazonalidade gerado
- [ ] Novembros comparados (1.628 / 2.471 / 3.200)
- [ ] KPI calculado com CTE: média 2.049,5, variação +56,14%
- [ ] Relatório montado com contexto + evidência + recomendação
- [ ] Nenhuma conclusão sem consulta que a sustente

---

## Glossário rápido

| Termo | Significado |
|---|---|
| **Alias (`AS`)** | Nome legível dado a uma coluna ou tabela no resultado |
| **`COUNT(*)`** | Conta linhas; atenção a **qual** tabela está sendo contada |
| **CTE (`WITH`)** | Subconsulta nomeada, reutilizável e legível em etapas |
| **Dados brutos (raw data)** | Dado como veio do sistema, com erros e anomalias a tratar |
| **`GROUP BY`** | Agrupa linhas para agregar por categoria, mês, fornecedor etc. |
| **`JOIN`** | Cruza tabelas por chaves; aqui o caminho é vendas → itens → produtos → dimensões |
| **KPI** | Métrica ligada a meta/comparação que orienta decisão |
| **`LIMIT`** | Restringe quantas linhas voltam; amostra controlada |
| **Métrica** | Número medido (ex.: vendas de novembro/2022) |
| **`ORDER BY ... DESC`** | Ordena do maior para o menor; transforma lista em ranking |
| **Sazonalidade** | Padrão que se repete em ciclos (pico de novembro) |
| **Série temporal** | A mesma métrica ao longo do tempo, mês a mês |
| **`strftime`** | Extrai pedaços de data no SQLite (`%Y` ano, `%m` mês, `%d` dia) |
| **Subquery** | Consulta dentro de outra, ex.: total para o cálculo percentual |
| **`SUM(CASE WHEN ...)`** | Soma condicional; "pivot" que vira colunas por categoria/fornecedor |
| **`UNION ALL`** | Empilha resultados de vários `SELECT` mantendo todas as linhas |

## Modelo para as próximas aulas

```markdown
## Aula XX · Nome da aula

### Objetivo
### Antes de começar
### Passo a passo
### Código
### Resultado esperado
### Erros comuns
### Checklist
```
