# Databricks: Transformação de Dados com PySpark (Alura)

> **Objetivo destas anotações:** ser um guia prático de consulta. Quem ler deve conseguir entender os conceitos e executar os passos mesmo sem ter assistido às aulas.

> **Como foram feitas:** leitura somente leitura das 6 aulas e 70 tarefas, sem marcar concluir, sem responder exercícios e sem executar código na conta. Os gabaritos comentados são **próprios (do Batman)**, porque o gabarito oficial não fica visível antes de responder na plataforma. Responda primeiro na Alura e só depois abra o `<details>`.

## Como usar este documento

Para cada aula, siga sempre esta ordem:

1. **Objetivo** — o que você vai conseguir fazer ao final.
2. **Antes de começar** — o que precisa estar pronto.
3. **Passo a passo** — ações na ordem em que devem ser executadas.
4. **Código** — comandos prontos para copiar e adaptar.
5. **Resultado esperado** — como confirmar que deu certo.
6. **Erros comuns** — o que verificar quando algo não funcionar.
7. **Checklist** — marque somente depois de executar, não apenas de assistir.

> **Regra de ouro:** conceito sem prática vira só leitura. Ao terminar cada aula, execute pelo menos um exemplo com suas próprias mãos e anote o resultado.

## Progresso do curso

| Aula | Tema | Tarefas | Status |
|---|---|---:|---|
| 01 | Introdução ao Spark | 13 | Anotada |
| 02 | DataFrames na prática | 11 | Anotada |
| 03 | Tratamento e enriquecimento de dados | 11 | Anotada |
| 04 | Organizando transformações no PySpark | 11 | Anotada |
| 05 | Performance básica | 11 | Anotada |
| 06 | Consolidando transformações com IA | 13 | Anotada |
| | **Total** | **70** | |

Progresso na plataforma no momento da leitura: **0% (0/70)** — a leitura não alterou nada; quem avança é você, assistindo e fazendo.

## Contexto e projeto do curso

Não há uma única empresa fictícia contínua, como a Tecnova do curso anterior. O fio técnico é um só: **transformar dados tabulares no Databricks com PySpark (DataFrame API) e Spark SQL**, do CSV bruto até a tabela Delta pronta. Os exercícios usam cenários curtos de empresas fictícias: Jornada Milhas, Luz & Cena, Indexa, Hermex Log, HomeHub, Calmaria Spas, Cinetopia, Freelando, Clínica Médica Voll, CodeConnect, Meteora, Checklist, CodeChella, UseDev, Runner Circle e Techsafe.

### Arquivos e tabelas recorrentes

| Onde | O quê |
|---|---|
| Aula 01 | Exemplos em memória: passageiros (`nome`, `idade`, `preco_passagem`) e funcionários (`nome`, `idade`, `salario`) |
| Aula 02 | `clientes.csv`, `pedidos.csv`, `produtos.csv` lidos de um **Volume** do Databricks |
| Aula 06 | `vendas_clientes`, `vendas_pedidos`, `catalogo_produtos` em Volume; saída em Bronze → Silver → Gold, tabelas Delta (ex.: `gold_vendas_clientes`) |

Colunas típicas da Aula 02:

- `clientes`: `cliente_id`, `nome`, `cidade`, `email`, `data_cadastro`
- `pedidos`: `pedido_id`, `cliente_id`, `produto_id`, `quantidade`, `preco`, `data_pedido`
- `produtos`: `produto_id`, `nome_produto`, `categoria`, `preco`

### Caminhos de Volume (placeholders)

Nestas anotações, todo caminho de Volume usa placeholders — troque pelos nomes reais do seu workspace:

```text
/Volumes/<catalogo>/<schema>/<volume>/raw/clientes.csv
```

> ⚠️ **Divergência do curso:** o texto da Aula 02, tarefa 4, usa a pasta `.../arquivos/`, enquanto os vídeos leem de `.../raw/clientes.csv`. Se seguir o texto à risca, pode não achar o arquivo do vídeo (e vice-versa). Confira onde os CSVs realmente estão no seu Volume antes de rodar a leitura.

### Objetivo final do curso

Montar um pipeline Databricks completo:

1. Ler CSV do Volume e inspecionar o schema.
2. Limpar nulos, tipos, datas e strings.
3. Enriquecer com joins e agregar.
4. Organizar em funções reutilizáveis.
5. Otimizar com cache, particionamento e formato colunar.
6. Salvar em Delta com `saveAsTable`, usando IA para gerar, revisar e depurar — sempre conferindo.

### O que este curso NÃO cobre

Registrado para você não procurar aqui o que está em outro lugar da trilha:

- **Window functions** (`row_number`, `rank`, partição analítica): não aparecem em nenhum vídeo, texto ou exercício.
- **UDF prática**: o tema só aparece como conceito em alternativas de exercício; o curso não ensina a criar uma.
- **Duplicados com tarefa dedicada**: tratados só indiretamente, via idempotência na Aula 06.
- **JSON/Avro na prática**: apenas citados como alternativas em exercícios; a prática é CSV → Parquet/Delta.

---

## Aula 01 · Introdução ao Spark (13 tarefas)

Tarefas: Introdução · Preparando o ambiente: Arquivos do projeto · O problema que o Spark resolve · Otimização de busca de passagens na Jornada Milhas (exercício) · Como o Spark funciona no Databricks · Trailers na Luz & Cena (exercício) · Spark vs SQL-quando usar cada um · Para saber mais: comandos mágicos no databricks · Escolhendo a ferramenta certa para análise de contatos na Indexa (exercício) · Estrutura de um job Spark básico · Eficiência na entrega de pacotes com Hermex Log (exercício) · Faça como eu fiz: PySpark no Databricks · O que aprendemos?

### Objetivo

Entender por que usar Spark/Databricks, quando usar Spark SQL e quando usar a DataFrame API, e montar a estrutura mínima de um job PySpark.

### Antes de começar

- Workspace Databricks com cluster disponível (Free Edition serve).
- Acesso a um Volume e aos arquivos CSV do projeto (tarefa 2, "Preparando o ambiente: Arquivos do projeto").
- Saber executar células de notebook (curso anterior da trilha).

### Conceitos centrais

**O problema que o Spark resolve.** Ferramentas locais como o pandas leem tudo para a memória de uma máquina só. Quando volume, variedade e velocidade crescem (o cenário de Big Data), uma máquina vira gargalo: lentidão e limite de memória. O Spark resolve com **processamento distribuído**: os dados são divididos entre várias máquinas de um cluster, que processam em paralelo.

- **Driver**: coordena o trabalho, monta o plano e distribui as tarefas.
- **Executors**: executam o processamento nas partições dos dados.
- **Lazy evaluation**: transformações (`filter`, `select`, `join`...) só montam o plano; nada roda de verdade até uma **ação** (`show`, `count`, `collect`, escrita).
- **Catalyst optimizer**: otimizador do Spark que melhora o plano antes da execução.

> ⚠️ **Ressalva:** o curso simplifica dizendo que o pandas suporta "até ~100 MB" e que o DataFrame do Spark é "ilimitado". Na prática, o limite do pandas é a memória da sua máquina e o do Spark é o tamanho do cluster. E "transformações não executam nada" também é simplificação: a análise e a otimização do plano acontecem antes da ação; o que espera a ação é o processamento dos dados.

**Como o Spark funciona no Databricks.** No Databricks, o `SparkSession` já vem configurado e o notebook roda sobre um cluster gerenciado pela plataforma. O `SparkSession` é a porta de entrada: é dele que saem `createDataFrame`, `read` e `sql`.

**Spark SQL vs DataFrame API.**

| | Spark SQL | DataFrame API |
|---|---|---|
| Como pensa | Declara o resultado em SQL | Monta a transformação passo a passo em Python |
| Melhor para | Consultas simples, agregações, joins declarativos | Lógica complexa, reuso em funções, pipelines |
| Exemplo | `SELECT cidade, AVG(preco) FROM pedidos GROUP BY cidade` | `df.groupBy("cidade").agg(avg("preco"))` |

Não é uma briga: dá para misturar os dois no mesmo notebook expondo o DataFrame como visão temporária (passo 4 abaixo).

**Comandos mágicos.** Começam com `%` e trocam a linguagem da célula:

- `%sql` — magic de **linha**: o resto da linha é SQL.
- `%%sql` — magic de **célula**: a célula inteira é SQL.
- `%md` — célula de Markdown, para documentar o notebook.

> ⚠️ **Ressalva:** o texto do curso descreve o `%sql` como "para uma linha" de forma imprecisa e mistura os dois conceitos. Guarde assim: um `%` = linha, dois `%%` = célula inteira.

### Passo a passo

#### Passo 1 — Criar o notebook e ligar no cluster

1. No workspace, crie um notebook novo.
2. Selecione o cluster disponível no topo do notebook.
3. Confirme que a primeira célula executa sem erro antes de seguir.

#### Passo 2 — Estrutura mínima de um job Spark

A ordem é sempre: criar/obter o `SparkSession` → criar ou ler o DataFrame → transformar → ação.

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("ExemploSpark").getOrCreate()

dados = [("Ana", 28, 3500.0), ("Bruno", 35, 4200.0), ("Carla", 22, 2800.0),
         ("Diego", 40, 5000.0), ("Elisa", 31, 3900.0)]
df = spark.createDataFrame(dados, ["nome", "idade", "salario"])

df_filtrado = df.filter(df["idade"] >= 30)
df_filtrado.show()
```

**Resultado esperado:** tabela só com Bruno, Diego e Elisa (idade >= 30). O `show()` é a ação que dispara a execução; sem ele, o `filter` é só plano.

No Databricks, o `spark` já existe na sessão do notebook; o `getOrCreate()` acima é o jeito portátil de garantir a sessão em qualquer ambiente.

#### Passo 3 — Primeira transformação com função do PySpark

```python
from pyspark.sql.functions import upper

df_transformado = df.withColumn("nome_maiusculo", upper("nome"))
display(df_transformado)
```

`display()` é específico do Databricks e mostra o DataFrame como tabela interativa. Fora dele, use `show()`.

#### Passo 4 — Misturar DataFrame API e Spark SQL (Faça como eu fiz)

1. Célula 1: obtenha/crie o `SparkSession`.
2. Célula 2: crie o DataFrame de passageiros em memória, filtre `preco_passagem < 500` e registre a visão temporária:

```python
passagens_baratas = df_passagens.filter(df_passagens["preco_passagem"] < 500)
passagens_baratas.createOrReplaceTempView("passagens_baratas")
```

3. Célula SQL consultando a visão:

```sql
%sql
SELECT * FROM passagens_baratas
```

4. Célula 3: ações de conferência — `count()`, `show()` e `collect()`.

**Conceito-chave:** a mesma transformação pode ser consumida pela DataFrame API e pelo Spark SQL via visão temporária. A visão vive só na sessão; fechou o cluster, ela some.

> ⚠️ **Cuidado com `collect()`:** ele traz **todos** os dados para a memória do driver. Em base grande, isso derruba a sessão. Use `show(n)`, `count()` ou `limit()` para conferir.

### Exercícios da aula

Gabaritos comentados próprios — o oficial não fica visível antes de responder.

**Tarefa 4 — Otimização de busca de passagens na Jornada Milhas.** Escolher a ferramenta adequada para buscar passagens baratas numa base grande.

<details>
<summary>Gabarito comentado (próprio)</summary>

A decisão é pelo **Spark/processamento distribuído**. O ponto do exercício não é o filtro em si (`preco_passagem < 500` é trivial), e sim a escala: base grande não cabe confortavelmente na memória de uma máquina só, então o trabalho é dividido entre os executors do cluster. Se a base fosse pequena e coubesse em memória, pandas resolveria com menos cerimônia — a ferramenta certa depende do volume, não da complexidade da consulta.

</details>

**Tarefa 6 — Trailers na Luz & Cena.** Escolher a abordagem para processar/exibir muitos registros.

<details>
<summary>Gabarito comentado (próprio)</summary>

Mesma lógica da tarefa 4, outro cenário: muitos registros pedem processamento distribuído e ações de exibição limitadas (`show(n)`/`display` com amostra), nunca `collect()` trazendo tudo para o driver. Quem confunde "exibir" com "trazer tudo para a memória" acerta a ferramenta e erra a ação.

</details>

**Tarefa 9 — Escolhendo a ferramenta certa para análise de contatos na Indexa.** Decidir entre SQL declarativo e DataFrame API conforme a complexidade.

<details>
<summary>Gabarito comentado (próprio)</summary>

Consulta simples e declarativa (filtrar, agrupar, ordenar) → **Spark SQL**, mais legível para quem pensa em SQL. Lógica com etapas, condições encadeadas, reuso em função ou parte de um pipeline → **DataFrame API**. E os dois convivem: transforme com a API e exponha com `createOrReplaceTempView` para consultar em `%sql`.

</details>

**Tarefa 11 — Eficiência na entrega de pacotes com Hermex Log.** Conceito de processamento distribuído/paralelo.

<details>
<summary>Gabarito comentado (próprio)</summary>

O ganho vem de **paralelismo entre executors**: cada um processa suas partições ao mesmo tempo, sob coordenação do driver. Não é "uma máquina mais rápida", é várias máquinas dividindo o trabalho — e o plano só executa quando uma ação é chamada (lazy evaluation).

</details>

### Erros comuns

- Tratar transformação como se executasse na hora: sem ação, nada roda — e nenhum erro aparece até a ação.
- Confundir driver (coordena) com executors (processam).
- Usar `collect()` em base grande e estourar a memória do driver.
- Esquecer de ligar o notebook no cluster e achar que o código quebrou.

### Checklist da Aula 01

- [ ] Sei por que o pandas não escala e o que o Spark distribui
- [ ] Sei o papel do cluster e do `SparkSession` no Databricks
- [ ] Sei a diferença prática entre Spark SQL e DataFrame API
- [ ] Sei o que são `%sql`, `%%sql` e `%md`
- [ ] Sei montar SparkSession → DataFrame → transformação → ação
- [ ] Sei expor um DataFrame como visão temporária para SQL

---

## Aula 02 · DataFrames na prática (11 tarefas)

Tarefas: Leitura de dados com PySpark · Padronização de dados para o HomeHub (exercício) · Entendendo schema na prática · Para saber mais: catalog e volumes no databricks · Garantindo a integridade dos dados de agendamento na Calmaria Spas (exercício) · Primeiras transformações · Aprimorando a recomendação de filmes no Cinetopia (exercício) · Filtros, agregações e ordenação · Analisando a eficácia dos freelancers na plataforma Freelando (exercício) · Faça como eu fiz: PySpark e dados · O que aprendemos?

### Objetivo

Ler CSV do Volume, entender e inspecionar o schema, aplicar as primeiras transformações (`select`, cast, rename, `drop`) e fazer filtros, agregações e ordenação.

### Antes de começar

- Arquivos `clientes.csv`, `pedidos.csv` e `produtos.csv` no Volume (confira se estão em `raw/` ou `arquivos/` — ver divergência no início).
- Notebook ligado no cluster, com o `spark` disponível.

### Conceitos centrais

**Schema** é a estrutura do DataFrame: nomes das colunas e tipos de cada uma. Tipos comuns: `string`, `int`/`long`, `double`, `boolean`, `date`/`timestamp`. Schema não é dado: é o "molde" que diz como interpretar o dado.

**Catalog e Volumes.** No Databricks, o **Catalog** (Unity Catalog) cuida de governança e permissões; **Volumes** guardam arquivos não tabulares, como CSVs. O caminho segue o padrão:

```text
/Volumes/<catalogo>/<schema>/<volume>/<arquivo>
```

### Passo a passo

#### Passo 1 — Ler o CSV do Volume

```python
caminho_clientes = "/Volumes/<catalogo>/<schema>/<volume>/raw/clientes.csv"

df = (spark.read
      .option("header", "true")
      .option("inferSchema", "true")
      .csv(caminho_clientes))

display(df)
df.printSchema()
df.show(5)
```

- `header="true"`: a primeira linha do arquivo vira o **nome das colunas**.
- `inferSchema="true"`: o Spark tenta adivinhar o tipo de cada coluna.
- `printSchema()`: mostra nome e tipo de cada campo — confira sempre depois de ler.
- `show(5)`: amostra das 5 primeiras linhas.

**Resultado esperado:** DataFrame com colunas nomeadas e tipadas conforme a inferência; `printSchema()` lista cada campo com seu tipo.

> ⚠️ **Ressalvas:** o curso diz que `header=true` "remove o cabeçalho" — impreciso: ele **usa** a primeira linha como nome das colunas (a própria aula corrige em seguida). E o `inferSchema` lê apenas uma **amostra** do arquivo para adivinhar os tipos; em arquivo sujo, ele erra — por isso o `printSchema()` logo depois da leitura não é opcional. Em pipeline sério, o caminho é declarar o schema explicitamente em vez de inferir.

#### Passo 2 — Primeiras transformações

```python
from pyspark.sql.functions import col

df2 = (df
       .withColumn("preco", col("preco").cast("double"))   # criar/substituir coluna
       .withColumnRenamed("nome_produto", "produto")        # renomear
       .drop("coluna_inutil")                               # remover
       .select("produto_id", "produto", "preco"))           # escolher colunas
```

- `withColumn(nome, expressao)`: cria a coluna se não existe; substitui se já existe. É assim que se faz cast de tipo, por exemplo `preco_passagem` para `double`.
- `withColumnRenamed(antigo, novo)`: renomeia sem mexer nos dados.
- `drop(coluna)`: remove a coluna do DataFrame resultante (o original não muda — DataFrame é imutável, cada transformação gera um novo).
- `select(...)`: projeta só as colunas que interessam.

> **Nota:** no vídeo aparece import de `cast` junto das funções; na prática, cast se faz com `col("preco").cast("double")`, como acima.

#### Passo 3 — Filtros, agregações e ordenação

```python
from pyspark.sql.functions import col, count, avg

df_filtrado = df.filter(col("preco_passagem") < 500)

resumo = (df.groupBy("cidade_origem")
            .agg(count("*").alias("total"),
                 avg("preco_passagem").alias("media")))

resumo_ordenado = resumo.orderBy(col("media").desc())
resumo_ordenado.show()
```

**Resultado esperado:** uma linha por `cidade_origem`, com o total de registros e a média de preço, ordenada da maior média para a menor.

- `filter(condicao)`: mantém só as linhas que satisfazem a condição. Use `col("nome")` para referenciar a coluna.
- `groupBy(...).agg(...)`: agrupa e agrega com `count`, `avg`, `sum`, `min`, `max`. Sempre dê `alias` — sem ele, o nome da coluna vira algo como `avg(preco_passagem)`, ruim de usar depois.
- `orderBy(col("media").desc())`: ordena de forma descendente; sem `.desc()`, é ascendente.

#### Passo 4 — Repetir para os três arquivos (Faça como eu fiz)

Leia `clientes.csv`, `pedidos.csv` e `produtos.csv` com o mesmo padrão, conferindo `printSchema()` e `show(5)` de cada um. Esses três DataFrames são a matéria-prima das próximas aulas.

### Exercícios da aula

**Tarefa 2 — Padronização de dados para o HomeHub.** Leitura e schema de dados de clientes.

<details>
<summary>Gabarito comentado (próprio)</summary>

O coração do exercício é ler com `header` + `inferSchema` e **conferir** com `printSchema()` antes de transformar qualquer coisa. Padronizar sem olhar o schema é chute: se o `cliente_id` veio como string ou a data como texto, a correção começa aí, não depois do join que falhou.

</details>

**Tarefa 5 — Garantindo a integridade dos dados de agendamento na Calmaria Spas.** Tipos e schema ao ler.

<details>
<summary>Gabarito comentado (próprio)</summary>

Integridade começa na leitura: tipos certos desde a origem. Se a inferência trouxer número como string ou data como texto, corrija com cast explícito e valide com `printSchema()`. Confiar cegamente no `inferSchema` em arquivo sujo é o erro que o exercício quer expor.

</details>

**Tarefa 7 — Aprimorando a recomendação de filmes no Cinetopia.** Primeiras transformações e filtros.

<details>
<summary>Gabarito comentado (próprio)</summary>

A combinação esperada é `select` das colunas úteis + `filter` com `col()` na condição de recomendação + eventual `withColumn` para uma coluna derivada. Lembre: cada transformação devolve um DataFrame novo; encadear ou reatribuir a variável é obrigatório, senão você filtra e joga o resultado fora.

</details>

**Tarefa 9 — Analisando a eficácia dos freelancers na plataforma Freelando.** Agregações e ordenação.

<details>
<summary>Gabarito comentado (próprio)</summary>

`groupBy` pelo freelancer (ou categoria) + `agg` com `count`/`avg` e **alias** em cada métrica + `orderBy(...desc())` para ranquear. Sem alias, a coluna agregada fica com nome ilegível e a ordenação vira loteria.

</details>

### Erros comuns

- Achar que `header="true"` apaga a primeira linha: ele a usa como cabeçalho. Sem header, a primeira linha de dados vira dado e as colunas viram `_c0`, `_c1`...
- Confiar no `inferSchema` sem conferir o `printSchema()`.
- Transformar e esquecer de guardar o resultado: `df.filter(...)` sozinho não muda o `df`.
- Esquecer que sem ação (`show`/`display`/`count`) a transformação não executa — nem o erro aparece.

### Checklist da Aula 02

- [ ] Leio CSV do Volume com `header` + `inferSchema`
- [ ] Confiro `printSchema()` e `show(5)` depois de ler
- [ ] Sei a diferença entre schema e dados
- [ ] Uso `withColumn`, `withColumnRenamed`, `drop` e `select`
- [ ] Filtro com `col()`
- [ ] Agrego com `groupBy` + `agg` + alias
- [ ] Ordeno com `orderBy` e `.desc()`

---

## Aula 03 · Tratamento e enriquecimento de dados (11 tarefas)

Tarefas: Limpeza e tratamento de nulos · Garantindo a integridade dos dados de interação na CodeConnect (exercício) · Tratamento de tipos e formatos · Tratamento de dados inconsistentes na Clínica Médica Voll (exercício) · Joins e enriquecimento de dados · Para saber mais: chaves de join e integridade referencial · Otimizando o inventário da Meteora com dados enriquecidos (exercício) · Explorando dados com IA · Padronização de dados para insights mais precisos (exercício) · Faça como eu fiz: tratamento de dados · O que aprendemos?

### Objetivo

Limpar nulos e tipos/formatos (datas, strings, números) e enriquecer os dados com joins.

### Antes de começar

- Os três DataFrames da Aula 02 lidos e com schema conferido.
- Saber quais colunas são chave (`cliente_id`, `produto_id`) em cada tabela.

### Conceitos centrais

**Nulos: remover ou preencher é regra de negócio, não gosto.** Linha sem `email` pode ser inútil para campanha, mas perfeitamente válida para contar pedidos. A ferramenta oferece os dois caminhos; a decisão é sua, e precisa ser consciente.

**Ordem de limpeza ensinada:** tratar nulos → ajustar tipos → padronizar strings e datas. Na prática, um ajuste importante: cast de texto inválido gera `null` silenciosamente, então vale conferir nulos **depois** do cast também.

**Chave de join e integridade referencial.** A chave precisa ser compatível nas duas tabelas (mesmo tipo e formato: `cliente_id` inteiro de um lado e string do outro não casa). Integridade referencial é garantir que a chave do fato existe na tabela de referência antes de juntar — senão o join produz nulos que parecem "dado faltando" quando o problema é chave órfã.

### Passo a passo

#### Passo 1 — Tratar nulos com critério

```python
# Remove só linhas sem email (as outras colunas podem ter nulo)
df_limpo = df.dropna(subset=["email"])

# Preenche nulos com valor padrão, por coluna
df_preenchido = df.fillna({"cidade": "Não informada", "quantidade": 0})
```

- `dropna()` sem `subset`: remove a linha se **qualquer** coluna for nula — agressivo demais na maioria dos casos.
- `dropna(subset=[...])`: só considera as colunas citadas. É o uso certo quase sempre.
- `fillna(valor)` ou `fillna({coluna: valor})`: preenche em vez de remover.

**Validação:** compare `df.count()` antes e depois. Se sumiu linha demais, o critério estava largo.

#### Passo 2 — Tipos e formatos

```python
from pyspark.sql.functions import col, to_date, trim, lower

df_tipos = (df
    .withColumn("quantidade", col("quantidade").cast("int"))
    .withColumn("preco", col("preco").cast("double"))
    .withColumn("data_pedido", to_date(col("data_pedido"), "dd/MM/yyyy"))
    .withColumn("email", lower(trim(col("email")))))
```

- `cast("int")` / `cast("double")`: converte string em número; valor inválido vira `null` **sem erro**. Confira os nulos depois.
- `to_date(coluna, "dd/MM/yyyy")`: interpreta a data no formato brasileiro e devolve tipo `date`. Formato errado também vira `null`.
- `trim` tira espaços das pontas; `lower`/`upper` padronizam caixa. Essencial antes de agrupar ou juntar por texto: `" São Paulo "`, `"são paulo"` e `"SÃO PAULO"` são três cidades diferentes para o `groupBy`.

#### Passo 3 — Enriquecer com join

```python
df_enriquecido = df_pedidos.join(df_clientes, on="cliente_id", how="left")
```

Tipos de join:

| `how` | O que mantém |
|---|---|
| `inner` | Só linhas com correspondência dos dois lados |
| `left` | Todas as linhas da esquerda; nulos onde não há par |
| `right` | Todas as linhas da direita; nulos onde não há par |
| `full` | Todas as linhas dos dois lados |

**Resultado esperado (left):** pedidos com nome/cidade do cliente, **sem perder** pedidos cujo cliente não existe na tabela de clientes — esses vêm com nulos nas colunas do cliente, e é assim que você enxerga o problema de integridade em vez de escondê-lo.

Se os dois lados tiverem colunas com o mesmo nome (ex.: `preco` em pedidos e produtos), renomeie antes com alias/`withColumnRenamed` ou selecione as colunas depois do join — coluna duplicada quebra o próximo `select`.

> ⚠️ **Ressalva:** o curso sugere que no join "o Spark não move os dados". É simplificação: joins distribuídos em geral exigem **shuffle** — embaralhar as partições para juntar linhas com a mesma chave no mesmo executor. É justamente por isso que join é uma das operações caras do Spark.

#### Passo 4 — Explorar com IA, conferindo

A IA do Databricks (chat) pode descrever o DataFrame e sugerir próximos passos de limpeza. Use como ponto de partida, nunca como verdade: confira schema, contagens e amostras do que ela sugerir. A Aula 06 volta a esse tema com os limites da IA.

### Exercícios da aula

**Tarefa 2 — Garantindo a integridade dos dados de interação na CodeConnect.** Nulos em colunas-chave.

<details>
<summary>Gabarito comentado (próprio)</summary>

`dropna(subset=[colunas_chave])`, não `dropna()` puro. Nulo em coluna-chave quebra join e agregação; nulo em coluna descritiva pode ser tolerável ou preenchível com `fillna`. Remover a linha inteira por qualquer nulo joga dado bom fora.

</details>

**Tarefa 4 — Tratamento de dados inconsistentes na Clínica Médica Voll.** Tipos e formatos misturados.

<details>
<summary>Gabarito comentado (próprio)</summary>

A sequência é cast de tipos + `to_date` com o formato certo + padronização de strings, conferindo nulos **depois** de cada conversão, porque cast inválido vira `null` em silêncio. Quem só converte e não confere troca "dado inconsistente" por "dado sumido".

</details>

**Tarefa 7 — Otimizando o inventário da Meteora com dados enriquecidos.** Join com produtos.

<details>
<summary>Gabarito comentado (próprio)</summary>

Join pela chave (`produto_id`) com o tipo certo para a pergunta: inventário não pode perder item sem cadastro correspondente, então `left` a partir do inventário; `inner` esconderia justamente os itens problemáticos. Antes, confira se a chave tem o mesmo tipo dos dois lados e resolva colunas duplicadas com rename.

</details>

**Tarefa 9 — Padronização de dados para insights mais precisos.** Strings e formatos antes de analisar.

<details>
<summary>Gabarito comentado (próprio)</summary>

`trim` + `lower`/`upper` nas colunas de texto que serão agrupadas ou juntadas, e datas convertidas com `to_date`. Sem isso, a mesma categoria escrita de três jeitos vira três grupos no relatório e o insight sai errado com cara de certo.

</details>

### Erros comuns

- `dropna()` sem `subset` removendo linha boa por nulo em coluna irrelevante.
- Cast que gera `null` silencioso e ninguém confere a contagem depois.
- Join com chave de tipos incompatíveis (string vs int): não casa, e o `left` enche de nulo.
- Colunas duplicadas após o join quebrando o `select` seguinte.
- Agrupar por texto sem `trim`/`lower` e multiplicar categorias.

### Checklist da Aula 03

- [ ] Uso `dropna(subset=...)` e `fillna` com critério de negócio
- [ ] Converto tipos com `cast` e datas com `to_date`
- [ ] Padronizo strings com `trim`/`lower`/`upper`
- [ ] Escolho o tipo de join certo para a pergunta
- [ ] Confiro os tipos das chaves antes do join
- [ ] Resolvo colunas duplicadas com alias/rename

---
</atem:parameter>
</atem:invoke>
</atem:function_calls>
## Aula 04 · Organizando transformações no PySpark (11 tarefas)

Tarefas: Organizando etapas de transformação · Estruturando o fluxo de tarefas na plataforma Checklist (exercício) · Criando um fluxo reutilizável · Gerenciando dados de ingressos no CodeChella (exercício) · Boas práticas de organização de código · Para saber mais: usar markdown para organizar notebooks · Melhorando a manutenção do e-commerce UseDev (exercício) · IA para revisar e melhorar transformações · Aplicando boas práticas no Checklist (exercício) · Faça como eu fiz: organizar pipeline · O que aprendemos?

### Objetivo

Transformar código solto em pipeline organizado: etapas nomeadas, funções reutilizáveis, notebook documentado com Markdown e revisão com IA.

### Antes de começar

- As transformações das Aulas 02 e 03 funcionando, mesmo que em células soltas.
- Clareza do fluxo: ler → limpar → transformar → agregar → salvar.

### Conceitos centrais

**Cada etapa vira uma função que recebe um DataFrame e devolve um DataFrame.** É o padrão `df -> df`: a função não lê arquivo, não salva, não imprime — só transforma. Isso permite testar cada etapa isolada e reaplicar a mesma limpeza em clientes, pedidos e produtos.

**Função pura:** mesma entrada, mesma saída, sem efeitos colaterais escondidos e sem depender de variável global de célula.

> ⚠️ **Ressalva:** "função pura sempre dá o mesmo resultado" vale apenas sem fontes de não-determinismo. Se dentro da função houver `rand()`, `current_date()` ou leitura de relógio, a mesma entrada gera saídas diferentes — a ressalva não é feita no vídeo.

**Markdown organiza o notebook.** Células `%md` com títulos e listas separam as etapas e explicam o porquê de cada uma. Notebook sem Markdown é um monte de célula que só o autor entende — e só na semana em que escreveu.

### Passo a passo

#### Passo 1 — Quebrar o fluxo em etapas nomeadas

Antes de codar, escreva as etapas em células Markdown:

```markdown
%md
# Pipeline de vendas
## 1. Leitura
## 2. Limpeza de nulos
## 3. Padronização de tipos e textos
## 4. Enriquecimento (joins)
## 5. Agregação
## 6. Escrita
```

#### Passo 2 — Encapsular cada etapa numa função

```python
from pyspark.sql.functions import col, lower, trim, to_date

def limpar_nulos(df, colunas_chave):
    """Remove linhas sem valor nas colunas-chave."""
    return df.dropna(subset=colunas_chave)

def padronizar_texto(df, coluna):
    """Tira espaços das pontas e deixa em minúsculas."""
    return df.withColumn(coluna, lower(trim(col(coluna))))

def converter_data(df, coluna, formato="dd/MM/yyyy"):
    """Converte texto em data no formato informado."""
    return df.withColumn(coluna, to_date(col(coluna), formato))
```

Regras que o curso reforça:

- **Nome claro**: `limpar_nulos` diz o que faz; `processa2` não diz nada.
- **Uma responsabilidade por função**: limpar é uma, agregar é outra.
- **Sem variável global**: tudo que a função usa entra por parâmetro. Se ela lê um `df_clientes` de outra célula, não dá para reusar nem testar.
- **Sem célula gigante**: se a célula não cabe na tela, provavelmente são duas etapas.

#### Passo 3 — Compor o fluxo reaplicando as funções

```python
clientes = padronizar_texto(limpar_nulos(df_clientes, ["cliente_id", "email"]), "email")
pedidos = converter_data(limpar_nulos(df_pedidos, ["pedido_id", "cliente_id"]), "data_pedido")
produtos = limpar_nulos(df_produtos, ["produto_id"])
```

A mesma `limpar_nulos` serve para os três DataFrames — é esse o ganho do fluxo reutilizável em vez de copiar e colar a limpeza três vezes.

#### Passo 4 — Revisar com IA, testando o resultado

Peça à IA revisão de legibilidade e reuso do código, aplique o que fizer sentido e **rode de novo conferindo contagens e schema**. Sugestão de IA sem teste é só opinião com sintaxe.

### Exercícios da aula

**Tarefa 2 — Estruturando o fluxo de tarefas na plataforma Checklist.** Etapas e funções.

<details>
<summary>Gabarito comentado (próprio)</summary>

A resposta certa organiza o fluxo em etapas nomeadas, cada uma como função `df -> df`, na ordem ler → limpar → transformar → salvar. Fluxo em célula única gigante ou função que lê arquivo e já salva misturando responsabilidades é o erro que o exercício quer identificar.

</details>

**Tarefa 4 — Gerenciando dados de ingressos no CodeChella.** Pipeline organizado aplicado.

<details>
<summary>Gabarito comentado (próprio)</summary>

Aplicar o padrão: funções reutilizáveis por etapa, sem dependência de variável global, com Markdown separando as seções. Se a mesma limpeza aparece copiada para cada tabela de ingressos, o desenho está errado — era para ser uma função chamada várias vezes.

</details>

**Tarefa 7 — Melhorando a manutenção do e-commerce UseDev.** Refatorar para funções reutilizáveis.

<details>
<summary>Gabarito comentado (próprio)</summary>

Manutenção melhora quando a regra mora num lugar só: extrair a transformação repetida para uma função nomeada e chamar onde precisar. Corrigiu a regra, corrigiu em todo lugar. Copiar-colar é o que transforma uma mudança simples em caça ao tesouro pelo notebook.

</details>

**Tarefa 9 — Aplicando boas práticas no Checklist.** Nomes, Markdown, funções puras.

<details>
<summary>Gabarito comentado (próprio)</summary>

O conjunto: nomes que dizem o que a função faz, uma responsabilidade por função, Markdown documentando as etapas e funções sem efeito colateral escondido. Qualquer alternativa que dependa de variável global de célula ou misture leitura, transformação e escrita na mesma função fere o padrão da aula.

</details>

### Erros comuns

- Função que depende de variável global de célula: difícil de reusar e de testar.
- Copiar e colar a mesma limpeza em vez de criar a função.
- Célula gigante fazendo leitura, limpeza, join e escrita de uma vez.
- Notebook sem Markdown: ninguém sabe onde uma etapa termina e outra começa.
- Aceitar revisão da IA sem rodar e conferir o resultado.

### Checklist da Aula 04

- [ ] Quebro o fluxo em etapas nomeadas
- [ ] Cada etapa é uma função `df -> df`
- [ ] Documento as etapas com Markdown
- [ ] Removo dependências de variáveis globais
- [ ] Reviso com IA e confiro a saída executando

---

## Aula 05 · Performance básica (11 tarefas)

Tarefas: Caching e quando usar · Otimização de consultas na plataforma Runner Circle (exercício) · Particionamento básico · Otimizando a entrega de produtos geeks (exercício) · Leitura eficiente de arquivos · Para saber mais: renomeação de colunas em joins no Spark · Otimização de dados para agendamentos no Calmaria Spas (exercício) · IA para otimizar e explicar código · Melhoria na categorização de produtos na Meteora (exercício) · Faça como eu fiz: otimizar pipeline · O que aprendemos?

### Objetivo

Usar cache/persist, particionamento na escrita e leitura eficiente (Parquet/Delta) para acelerar o reuso dos dados — sem otimizar o que não precisa.

### Antes de começar

- Pipeline das aulas anteriores funcionando ponta a ponta.
- Saber quais DataFrames são reutilizados mais de uma vez no fluxo.

### Conceitos centrais

**Cache é para reuso, não para enfeite.** `df.cache()` guarda o DataFrame calculado para as próximas ações não recomputarem tudo do zero. Vale quando o mesmo `df` alimenta vários filtros/agregações. Em pipeline linear de uso único, cache só custa memória e tempo.

> ⚠️ **Ressalva:** o curso descreve `cache()` apenas como "guardar em memória". Na prática, o padrão do Spark é memória **e** disco (`MEMORY_AND_DISK`): o que não cabe na memória vai para o disco. Quem permite escolher o nível de armazenamento é o `persist()` — a diferença não é explorada no vídeo.

**Particionamento na escrita** agrupa os arquivos por valor de uma coluna: escrever particionado por `ano` cria pastas `ano=2023/`, `ano=2024/`... Ler um ano específico só abre aquela pasta — menos I/O, leitura mais rápida.

**Formato colunar (Parquet/Delta) vence CSV na releitura**: lê só as colunas necessárias, comprime melhor e já carrega os tipos. CSV é formato de troca; Parquet/Delta é formato de trabalho.

### Passo a passo

#### Passo 1 — Cache só onde há reuso

```python
df_limpo = limpar_nulos(df_pedidos, ["pedido_id", "cliente_id"]).cache()

total = df_limpo.count()                                   # 1ª ação: calcula e guarda
por_cliente = df_limpo.groupBy("cliente_id").count()       # reusa o cache
por_produto = df_limpo.groupBy("produto_id").count()       # reusa de novo

df_limpo.unpersist()  # libera quando não precisar mais
```

`persist()` é a forma configurável, quando você quer escolher o nível de armazenamento em vez do padrão do `cache()`.

#### Passo 2 — Escrever particionado

```python
(df.write
   .partitionBy("ano")
   .parquet("/Volumes/<catalogo>/<schema>/<volume>/silver/pedidos"))
```

Ou em Delta:

```python
(df.write
   .format("delta")
   .partitionBy("ano")
   .mode("overwrite")
   .save("/Volumes/<catalogo>/<schema>/<volume>/silver/pedidos"))
```

**Resultado esperado:** pastas `ano=2023/`, `ano=2024/` dentro do destino, cada uma com os arquivos daquele ano.

> ⚠️ **Armadilha:** particionar por coluna com valores demais (ex.: `cliente_id`, `pedido_id`) gera milhares de pastas e arquivos pequenos — o famoso *small files problem*, que deixa a leitura mais lenta, não mais rápida. Particione por coluna de **baixa cardinalidade** e usada nos filtros: ano, mês, região, categoria. O curso avisa verbalmente, mas não quantifica o risco.

#### Passo 3 — Ler só o necessário

```python
df_2024 = (spark.read.parquet("/Volumes/<catalogo>/<schema>/<volume>/silver/pedidos")
           .filter(col("ano") == 2024)
           .select("pedido_id", "cliente_id", "preco"))
```

Filtrar pela coluna de partição faz o Spark pular as outras pastas (*partition pruning*); `select` antes da ação evita ler coluna que ninguém vai usar.

#### Passo 4 — Colunas duplicadas em join (Para saber mais)

Ao juntar tabelas com colunas de mesmo nome, renomeie antes do join ou selecione explicitamente depois:

```python
produtos = df_produtos.withColumnRenamed("preco", "preco_catalogo")
df_join = df_pedidos.join(produtos, on="produto_id", how="left")
```

#### Passo 5 — IA para otimizar, com validação

Peça à IA para explicar o código/plano e sugerir otimização, mas **meça**: rode antes e depois e compare tempo e resultado. Otimização sem medição é superstição.

### Exercícios da aula

**Tarefa 2 — Otimização de consultas na plataforma Runner Circle.** Cache vs. recomputar.

<details>
<summary>Gabarito comentado (próprio)</summary>

Cache compensa quando o mesmo DataFrame é usado várias vezes; em uso único, é custo sem ganho. A alternativa certa é a que casa a técnica com o padrão de reuso — nem "cache em tudo", nem "nunca cachear".

</details>

**Tarefa 4 — Otimizando a entrega de produtos geeks.** Particionamento por período/categoria.

<details>
<summary>Gabarito comentado (próprio)</summary>

Particionar pela coluna que os filtros usam e que tem poucos valores distintos (período, categoria). Particionar por identificador único explode o número de pastas/arquivos pequenos e piora a leitura — é a armadilha central do exercício.

</details>

**Tarefa 7 — Otimização de dados para agendamentos no Calmaria Spas.** Formato e partição.

<details>
<summary>Gabarito comentado (próprio)</summary>

Trocar releitura de CSV por Parquet/Delta particionado pela coluna de filtro frequente. CSV obriga reler e re-inferir tudo a cada execução; formato colunar lê só colunas e partições necessárias.

</details>

**Tarefa 9 — Melhoria na categorização de produtos na Meteora.** Leitura eficiente e agregação.

<details>
<summary>Gabarito comentado (próprio)</summary>

Ler só as colunas necessárias, agregar com alias e, se o DataFrame categorizado for reutilizado em várias análises, cachear uma vez. A ordem importa: reduzir o que se lê vem antes de acelerar o que se computa.

</details>

### Erros comuns

- Cachear DataFrame de uso único e pagar memória à toa.
- Esquecer o `unpersist()` e segurar memória do cluster sem necessidade.
- Particionar por coluna de alta cardinalidade e criar milhares de arquivos pequenos.
- Reler CSV com `inferSchema` em todo pipeline em vez de gravar Parquet/Delta uma vez.
- Ler todas as colunas quando só três são usadas.

### Checklist da Aula 05

- [ ] Sei quando cache/persist vale a pena (reuso) e quando não vale
- [ ] Sei o que o `partitionBy` faz na escrita e na leitura
- [ ] Evito particionar por coluna de alta cardinalidade
- [ ] Prefiro Parquet/Delta para releituras
- [ ] Leio só as colunas e partições necessárias

---
</atem:parameter>
</atem:invoke>
</atem:function_calls>
## Aula 06 · Consolidando transformações com IA (13 tarefas)

Tarefas: Revisão do fluxo de transformação · Aprimorando a experiência do usuário no CodeChella (exercício) · IA para gerar e revisar transformações de dados · Para saber mais: idempotência em pipelines de dados · Padronização de dados de pacientes na Clínica Médica Voll (exercício) · IA para debug-identificando e corrigindo erros · Identificando e corrigindo erros em transações financeiras (exercício) · Limitações do uso de IA no desenvolvimento · Avaliando sugestões de IA na Techsafe (exercício) · Faça como eu fiz: pipeline Databricks · Projeto final do curso · O que aprendemos? · Conclusão

### Objetivo

Revisar o fluxo completo, usar IA para gerar, revisar e depurar transformações com ceticismo, garantir idempotência e entregar o pipeline final em camadas Bronze/Silver/Gold.

### Antes de começar

- Todas as etapas anteriores funcionando: leitura, limpeza, joins, funções, performance.
- Arquivos do projeto final no Volume: `vendas_clientes`, `vendas_pedidos`, `catalogo_produtos`.

### Conceitos centrais

**Idempotência:** rodar o pipeline de novo produz o mesmo resultado, sem duplicar linhas. Na prática deste curso: sobrescrever a saída (`mode("overwrite")`) em vez de anexar (`append`) às cegas. Pipeline que duplica a cada reexecução é bomba-relógio — um dia alguém roda duas vezes.

**IA como copiloto, não como piloto.** A IA gera código a partir de um pedido claro, revisa transformações e ajuda a depurar a partir do erro. Mas ela também alucina função e parâmetro inexistentes, troca nome de coluna e gera código que roda e está errado. A validação — schema, contagens, amostras — continua sendo sua.

### Passo a passo

#### Passo 1 — Revisar o fluxo ponta a ponta

Recapitulação prática do curso inteiro numa sequência só: ler os CSVs do Volume → inspecionar schema → limpar → juntar → agregar → salvar em Delta. Se alguma etapa falhar aqui, volte à aula dela antes do projeto final.

#### Passo 2 — Gerar transformação com IA do jeito certo

Um bom pedido para a IA inclui o contrato completo:

```text
Tenho um DataFrame PySpark com as colunas: pedido_id (long), cliente_id (long),
preco (string), data_pedido (string no formato dd/MM/yyyy).
Gere uma função df -> df que converta preco para double, data_pedido para date
e remova linhas sem cliente_id. Não use UDF.
```

Depois: leia o código gerado, teste numa amostra (`limit(100)`) e só então aplique na base toda.

#### Passo 3 — Depurar com IA

Cole o erro (stack trace) **e** o trecho de código, peça a causa provável, corrija e reteste. Erros típicos trabalhados na aula:

- Coluna inexistente (nome trocado ou rename esquecido).
- Tipo incompatível no join ou no cast.
- Função usada sem import.

#### Passo 4 — Pipeline final guiado (Faça como eu fiz)

```python
from pyspark.sql.functions import col, count, sum as soma

base = "/Volumes/<catalogo>/<schema>/<volume>"

clientes = spark.read.option("header", "true").option("inferSchema", "true").csv(f"{base}/raw/vendas_clientes.csv")
pedidos = spark.read.option("header", "true").option("inferSchema", "true").csv(f"{base}/raw/vendas_pedidos.csv")
produtos = spark.read.option("header", "true").option("inferSchema", "true").csv(f"{base}/raw/catalogo_produtos.csv")

# Padronizar: nulos, tipos, datas (Aulas 02-03), em funções (Aula 04)
pedidos_limpos = converter_data(limpar_nulos(pedidos, ["pedido_id", "cliente_id"]), "data_pedido")

# Enriquecer com joins (Aula 03)
vendas = (pedidos_limpos
          .join(clientes, on="cliente_id", how="left")
          .join(produtos, on="produto_id", how="left"))

# Agregar por cliente (Aula 02)
gold = (vendas.groupBy("cliente_id")
              .agg(count("*").alias("total_pedidos"),
                   soma("preco").alias("valor_total")))

# Salvar em Delta com sobrescrita = idempotência (Aula 06)
(gold.write
     .format("delta")
     .mode("overwrite")
     .saveAsTable("gold_vendas_clientes"))
```

**Resultado esperado:** tabela Delta `gold_vendas_clientes` com uma linha por cliente, total de pedidos e valor total. Rodar o notebook de novo **não duplica** nada, porque a escrita sobrescreve.

#### Passo 5 — Projeto final sozinho

Montar o pipeline em camadas no Volume, com as etapas das Aulas 02–05:

| Camada | Conteúdo | Formato |
|---|---|---|
| Bronze | CSVs como chegaram, sem tratamento | Arquivos originais no Volume |
| Silver | Limpos, tipados, padronizados, enriquecidos | Parquet/Delta |
| Gold | Agregados prontos para análise | Delta (`saveAsTable`) |

Checklist de validação do projeto: schema conferido em cada camada, contagens antes/depois de cada limpeza, joins sem explosão de linhas, reexecução sem duplicar.

### Exercícios da aula

**Tarefa 2 — Aprimorando a experiência do usuário no CodeChella.** Revisar sugestão de código.

<details>
<summary>Gabarito comentado (próprio)</summary>

A sugestão certa é a que resolve o problema sem quebrar o contrato do DataFrame (colunas e tipos de saída) e sem custo escondido, como `collect()` ou cache desnecessário. Código de IA se avalia como código de qualquer pessoa: lendo e testando.

</details>

**Tarefa 5 — Padronização de dados de pacientes na Clínica Médica Voll.** Gerar transformação com IA e conferir.

<details>
<summary>Gabarito comentado (próprio)</summary>

Pedido com schema de entrada/saída explícito, teste em amostra e conferência de nulos depois dos casts. Aceitar o código gerado sem validar é o erro; a IA não sabe quais colunas são chave nem qual formato de data a base usa, se você não disser.

</details>

**Tarefa 7 — Identificando e corrigindo erros em transações financeiras.** Debug de código dado.

<details>
<summary>Gabarito comentado (próprio)</summary>

Os suspeitos de sempre: nome de coluna trocado, tipo incompatível em join/cast e função sem import. O método é ler o stack trace até a linha do erro, corrigir a causa (não o sintoma) e retestar conferindo contagens — inclusive se a correção não criou nulos novos via cast.

</details>

**Tarefa 9 — Avaliando sugestões de IA na Techsafe.** Reconhecer acerto, erro e limite.

<details>
<summary>Gabarito comentado (próprio)</summary>

A IA acerta no padrão comum e erra no detalhe do seu contexto: inventa função/parâmetro, troca nome de coluna e entrega código que roda errado. A postura certa é ceticismo operacional — validar schema, contagens e amostras de toda sugestão antes de promover para o pipeline.

</details>

### Erros comuns

- Usar `mode("append")` sem pensar e duplicar a tabela a cada reexecução.
- Colar código de IA direto na base toda, sem testar em amostra.
- Pedir código para a IA sem informar o schema de entrada e o de saída.
- Depurar pelo sintoma: silenciar o erro sem entender a causa.
- Salvar a Gold sem conferir contagens e schema da Silver que a alimentou.

### Checklist da Aula 06

- [ ] Reviso o fluxo ponta a ponta sem pular validação
- [ ] Escrevo pedidos para a IA com schema de entrada/saída
- [ ] Testo código de IA em amostra antes de aplicar
- [ ] Garanto idempotência com sobrescrita consciente
- [ ] Confiro contagens e schema após cada etapa
- [ ] Organizo a saída em Bronze/Silver/Gold

---

## Glossário curto

| Termo | Significado |
|---|---|
| **Spark** | Motor de processamento distribuído: divide os dados entre máquinas de um cluster |
| **PySpark** | API Python do Spark |
| **Driver** | Processo que coordena o job e distribui as tarefas |
| **Executor** | Processo que executa o trabalho nas partições |
| **Lazy evaluation** | Transformações montam o plano; só a ação executa |
| **Transformação** | Operação que gera novo DataFrame (`filter`, `select`, `join`...) sem executar |
| **Ação** | Operação que dispara a execução (`show`, `count`, escrita) |
| **Schema** | Estrutura do DataFrame: nomes e tipos das colunas |
| **Volume** | Área do Databricks para arquivos não tabulares (CSV etc.) |
| **Catalog** | Governança e permissões dos dados no Databricks (Unity Catalog) |
| **Visão temporária** | DataFrame exposto para consulta SQL na sessão (`createOrReplaceTempView`) |
| **Shuffle** | Embaralhamento de partições para juntar/agrupar pela mesma chave; operação cara |
| **Cache/Persist** | Guardar o DataFrame calculado para reuso rápido |
| **Particionamento** | Organizar os arquivos de saída em pastas por valor de uma coluna |
| **Parquet** | Formato colunar, comprimido, lê só as colunas necessárias |
| **Delta** | Camada transacional sobre Parquet; neste curso, destino final via `saveAsTable` |
| **Idempotência** | Reexecutar produz o mesmo resultado, sem duplicar |
| **Bronze/Silver/Gold** | Camadas medalhão: bruto → limpo → pronto para análise |

## Template final — pipeline Bronze/Silver/Gold

Esqueleto reutilizável juntando o curso inteiro. Adapte nomes, chaves e regras:

```python
from pyspark.sql.functions import col, count, lower, sum as soma, to_date, trim

BASE = "/Volumes/<catalogo>/<schema>/<volume>"

# ---------- funções de etapa (Aula 04) ----------
def ler_csv(nome):
    return (spark.read
            .option("header", "true")
            .option("inferSchema", "true")
            .csv(f"{BASE}/raw/{nome}"))

def limpar_nulos(df, colunas_chave):
    return df.dropna(subset=colunas_chave)

def padronizar_texto(df, coluna):
    return df.withColumn(coluna, lower(trim(col(coluna))))

def converter_data(df, coluna, formato="dd/MM/yyyy"):
    return df.withColumn(coluna, to_date(col(coluna), formato))

# ---------- Bronze: como chegou ----------
clientes_raw = ler_csv("vendas_clientes.csv")
pedidos_raw = ler_csv("vendas_pedidos.csv")
produtos_raw = ler_csv("catalogo_produtos.csv")
for df in (clientes_raw, pedidos_raw, produtos_raw):
    df.printSchema()  # conferir antes de transformar (Aula 02)

# ---------- Silver: limpo, tipado, enriquecido ----------
clientes = padronizar_texto(limpar_nulos(clientes_raw, ["cliente_id"]), "email")
pedidos = converter_data(limpar_nulos(pedidos_raw, ["pedido_id", "cliente_id"]), "data_pedido")
produtos = limpar_nulos(produtos_raw, ["produto_id"])

silver = (pedidos
          .join(clientes, on="cliente_id", how="left")
          .join(produtos, on="produto_id", how="left"))

(silver.write.format("delta").mode("overwrite")
       .save(f"{BASE}/silver/vendas"))

# ---------- Gold: agregado pronto para análise ----------
gold = (silver.groupBy("cliente_id")
              .agg(count("*").alias("total_pedidos"),
                   soma("preco").alias("valor_total")))

(gold.write.format("delta").mode("overwrite")
     .saveAsTable("gold_vendas_clientes"))
```

### Checklist final do projeto

- [ ] Bronze guarda o dado como chegou, sem tratamento
- [ ] Schema conferido com `printSchema()` em cada leitura
- [ ] Nulos tratados com critério (`subset`/`fillna`), contagens comparadas
- [ ] Tipos, datas e strings padronizados; nulos pós-cast conferidos
- [ ] Chaves de join com tipos compatíveis; colunas duplicadas resolvidas
- [ ] Etapas em funções `df -> df`, notebook documentado com Markdown
- [ ] Cache só onde há reuso; partição só em coluna de baixa cardinalidade
- [ ] Escrita idempotente (`overwrite` consciente); reexecução não duplica
- [ ] Código de IA testado em amostra e validado por schema/contagens
- [ ] Gold conferida: uma linha por entidade, métricas com alias

## Divergências do curso registradas

Resumo das ressalvas sinalizadas ao longo das aulas, sem apagar a versão do curso:

1. **Caminho do Volume:** texto usa `.../arquivos/`, vídeos leem de `.../raw/` (Aula 02).
2. **Limites simplificados:** pandas "até ~100 MB" e DataFrame "ilimitado" (Aula 01) — os limites reais são memória da máquina e tamanho do cluster.
3. **Comandos mágicos:** descrição de `%sql` imprecisa (Aula 01) — um `%` é linha, `%%` é célula.
4. **`header=true`:** não "remove o cabeçalho", usa a primeira linha como nomes; `inferSchema` lê só uma amostra (Aula 02).
5. **Join e shuffle:** "o Spark não move os dados" é simplificação; join distribuído embaralha partições (Aula 03).
6. **Funções puras:** mesmo resultado só sem não-determinismo (`rand`, relógio) (Aula 04).
7. **Cache:** padrão é memória e disco, não só memória; nível se escolhe com `persist()` (Aula 05).
8. **Particionamento:** risco de arquivos pequenos avisado, mas não quantificado (Aula 05).

Nenhuma dessas divergências impede seguir o curso; ficam registradas para você saber onde a explicação simplificou.
</atem:parameter>
</atem:invoke>
</atem:function_calls>