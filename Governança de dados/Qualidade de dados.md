# Governança de dados: qualidade de dados (Alura)

> **Objetivo destas anotações:** ser um guia prático de consulta. Quem ler deve conseguir entender os conceitos e executar os passos mesmo sem ter assistido às aulas.

## Como usar este documento

Para cada tema, siga sempre esta ordem:

1. **Objetivo** — o que você vai conseguir fazer ao final.
2. **Antes de começar** — o que precisa estar pronto.
3. **Passo a passo** — ações na ordem em que devem ser executadas.
4. **Código** — comandos prontos para copiar e adaptar.
5. **Resultado esperado** — como confirmar que deu certo.
6. **Erros comuns** — o que verificar quando algo não funcionar.
7. **Checklist** — marque somente depois de executar, não apenas de assistir.

> **Regra de ouro:** conceito sem prática vira só leitura. Ao terminar cada tema, execute pelo menos um exemplo com suas próprias mãos e anote o resultado.

## Progresso do curso

As anotações originais não traziam a numeração oficial das primeiras aulas; o notebook da prática começa em "4.2. Configurando o ambiente". Por isso o guia é organizado por tema, sem inventar numeração.

| Tema | Conteúdo | Status |
|---|---|---|
| 01 | Relevância da qualidade e quem é responsável | Anotado |
| 02 | Framework FMI | Anotado |
| 03 | Framework DAMA: as seis dimensões | Anotado |
| 04 | PyDeequ: ambiente e preparação dos dados | Anotado |
| 05 | PyDeequ Analyzers | Anotado |
| 06 | PyDeequ Profiles | Anotado |
| 07 | PyDeequ Checks | Anotado |
| 08 | DAMA na prática: acurácia, validade, completude e unicidade | Anotado |
| 09 | Consistência, temporalidade e sugestão de regras | Anotado |

> **Aulas oficiais do curso:** 01 O que é qualidade de dados?; 02 O Framework FMI para qualidade de dados; 03 O Framework Dama de qualidade de dados; 04 Qualidade de dados na prática; 05 Se aprofundando na Pydeequ. Os temas deste guia desdobram essas aulas.

## O contexto do curso

Dois cenários atravessam o curso:

- **Cenário de negócio (conceitos):** a diretora de vendas de uma distribuidora de filmes precisa consolidar as vendas de três canais — aplicativo, telefone e site — e bater os números com o financeiro. Os números não batem: esse é o problema de qualidade de dados que motiva os temas 01 a 03.
- **Cenário prático (PyDeequ):** dados diários de bilheteria de filmes por distribuidora (arquivo `bilheteria-diaria-obras-por-distribuidoras-2023-12.csv`), com colunas como `DATA_EXIBICAO`, `TITULO_ORIGINAL`, `NOME_SALA`, `PUBLICO`, `MUNICIPIO_SALA_COMPLEXO` e `UF_SALA_COMPLEXO`. É sobre esse DataFrame que rodam Analyzers, Profiles, Checks e sugestões de regras.

> **Fonte oficial:** ANCINE (Agência Nacional do Cinema), dados de bilheteria de filmes de dezembro de 2023 a fevereiro de 2024.

---

## Tema 01 · Relevância da qualidade e quem é responsável

### Objetivo

Entender o que é qualidade de dados, o que causa a má qualidade, qual o impacto no negócio e quem responde por ela.

### Antes de começar

- Nada técnico. Só o cenário da distribuidora de filmes em mente.

### Passo a passo

**Passo 1 — Definir qualidade de dados**

- Qualidade de dados é uma subárea da Governança de Dados (**DAMA**).
- Definição: dados que **representam fielmente a realidade** e estão **disponíveis quando necessários**.
- Objetivo final: tornar as operações eficientes.

**Passo 2 — Reconhecer as duas causas de problema**

| Causa | Exemplo do cenário |
|---|---|
| Não representam a realidade | Vendas duplicadas que não ocorreram |
| Não estão disponíveis | Dados não consolidados ou não inseridos pelas equipes |

**Passo 3 — Medir o impacto da má qualidade**

- **Decisões erradas:** excluir um canal de vendas performático por causa de dados incorretos.
- **Ineficiência e retrabalho:** refazer relatórios depois da correção dos dados.

**Passo 4 — Identificar os responsáveis: a tríade**

Não há uma única área responsável. A responsabilidade é compartilhada por três partes:

1. **Governança de Dados**
   - Conhece a disciplina de qualidade de dados.
   - Ajuda a definir processos, ferramentas e o número de regras necessárias para cada base.
   - Limite: pode não ter o conhecimento de negócio para identificar, por exemplo, que o DDD de uma compra por telefone deve corresponder ao estado do comprador.
2. **Entidade proprietária (owner) dos dados**
   - Possui o maior conhecimento de negócio sobre os dados.
   - É fundamental para propor regras de qualidade específicas.
   - Exemplo: a área de vendas sabe que, em compras por telefone, o DDD deve ser do mesmo estado do comprador.
3. **Pessoa usuária dos dados**
   - É a maior interessada na qualidade, pois dados de qualidade economizam tempo na análise.
   - Trabalha com os dados no dia a dia e conhece suas características; contribui com regras importantes para o consumo.
   - Exemplo: para a diretora de vendas, as bases dos canais precisam de uma coluna de canal e um ID de venda — daí a regra "a coluna de canais nunca deve vir vazia".

A colaboração entre as três partes garante uma abordagem completa e eficaz.

### Resultado esperado

Você consegue explicar, com o exemplo da distribuidora, por que "os números não batem" é um problema de qualidade — e por que nenhuma área resolve isso sozinha.

### Erros comuns

- **Achar que qualidade é só problema da TI/governança:** sem o owner e o usuário, as regras não capturam o conhecimento de negócio (caso do DDD).
- **Confundir dado errado com dado atrasado:** são causas diferentes (representação da realidade × disponibilidade) e pedem regras diferentes.

### Checklist

- [ ] Sei definir qualidade de dados em uma frase.
- [ ] Sei dar um exemplo de cada causa de problema.
- [ ] Sei nomear a tríade de responsáveis e o papel de cada um.

---

## Tema 02 · Framework FMI para qualidade de dados

### Objetivo

Conhecer os princípios do framework FMI, que servem de base para garantir qualidade mesmo para quem não é especialista na área.

### Antes de começar

- Tema 01 concluído (definição e tríade de responsáveis).

### Passo a passo

O FMI é uma solução para garantir a qualidade de dados estabelecendo **princípios** a serem seguidos. São cinco grupos:

**1. Pré-requisitos de qualidade**

- **Ambiente legal e institucional:** permissão para trabalhar com os dados (ex.: LGPD) e escopo das atribuições.
- **Recursos:** investimento em ferramentas e profissionais capacitados (ambiente de desenvolvimento, catálogo de dados, governança de dados).
- **Relevância:** focar os esforços nos dados mais relevantes para a organização, considerando o custo das ações.

**2. Garantias de integridade**

- **Profissionalismo:** atuação profissional na gestão dos dados.
- **Transparência:** clareza nas etapas e processos de coleta e transformação.
- **Ética de uso:** preocupação com o uso ético dos dados da organização.

**3. Solidez metodológica**

- **Conceitos e definições:** clareza nos termos usados (nomes de colunas, informações em gráficos), para todos compreenderem as definições.
- **Escopo do projeto:** definição clara do escopo é crucial para a entrega de valor ao final.
- **Classificação e setorização:** identificar quais partes da organização ou pessoas se beneficiarão mais dos dados.
- **Vieses:** tratar influências não intencionais ou preconceitos aplicados durante a coleta, garantindo representação fiel e ética da realidade.

**4. Precisão e confiabilidade**

- **Manutenibilidade:** o processo de dados deve ser fácil de manter. Como na engenharia de software — onde programas são escritos para serem lidos e alterados por outros —, os processos de coleta e tratamento precisam ser claros e bem definidos, para que alterações sejam feitas facilmente, via documentação ou código.

**5. Acessibilidade**

- **Interpretação e disponibilidade:** dados acessíveis e compreensíveis para o público-alvo. Exemplo prático: evitar termos em inglês nos conjuntos de dados se a organização opera majoritariamente em português.

> **FMI** é o Fundo Monetário Internacional. Os cinco princípios do framework são: necessidade do usuário, custo-benefício, transparência, integridade científica e melhoria contínua.

### Resultado esperado

Você consegue percorrer os cinco grupos como um checklist de princípios antes de desenhar qualquer regra de qualidade.

### Erros comuns

- **Pular os pré-requisitos:** criar regras sem permissão legal (LGPD), sem recursos ou para dados irrelevantes desperdiça esforço.
- **Tratar acessibilidade como detalhe:** dado correto que ninguém entende não gera decisão.

### Checklist

- [ ] Sei listar os cinco grupos de princípios do FMI.
- [ ] Sei explicar relevância e manutenibilidade com exemplos próprios.

---

## Tema 03 · Framework DAMA: as seis dimensões de qualidade

### Objetivo

Avaliar qualquer base de dados pelas seis dimensões do DAMA e transformar cada dimensão em uma regra verificável.

### Antes de começar

- Temas 01 e 02 concluídos. O FMI é mais principiológico; o DAMA ajuda a aplicar os princípios em organizações específicas, com regras simples de verificação. Um dado de qualidade atende a **todas** as dimensões.

### Passo a passo

As seis dimensões, com o exemplo de cada uma:

**1. Acurácia** — o quão próximos os dados estão da realidade material.

- Exemplo: na base, o filme Titanic tem 132 minutos; na realidade, tem 145 minutos. Problema de acurácia: a base não reflete a realidade fielmente.

**2. Completude** — a presença de todos os dados necessários; dados faltantes indicam problema.

- Exemplo: se a informação da pessoa diretora falta para alguns filmes, há problema de completude.
- Medição percentual: se 9 de 100 filmes não têm diretor registrado, a completude é de 91%.
- Regra possível: "trabalhar apenas com dados com 100% de completude" na coluna de pessoa diretora.

**3. Consistência** — se o dado é coerente e esperado em relação ao restante do banco, especialmente ao longo do tempo.

- Exemplo: a empresa só trabalha com longas-metragens (80 minutos a 3 horas) e uma nova base de filmes iranianos mostra média de duração de 4 horas (240 minutos, contra média de 200 minutos dos filmes existentes). Isso levanta questão de consistência: pode haver erro ou incoerência com o padrão estabelecido.

**4. Unicidade** — registros que deveriam ser únicos são, de fato, únicos, sem repetições.

- Exemplo: cada filme do catálogo deve ter um ID único; um agrupamento revela dois filmes com o mesmo ID. Problema de unicidade.

**5. Validade** — se o dado está dentro de um conjunto de valores aceitáveis da realidade.

- Exemplo 1: um filme não pode ter zero atores — zero é inválido.
- Exemplo 2: um filme não pode ter 8 bilhões de atores — fora da validade do mundo real.
- Parece com consistência, mas foca na aceitabilidade do valor em si.

**6. Temporalidade** — disponibilidade dos dados no tempo certo: atualizados e disponíveis quando deveriam estar.

- Exemplo: relatório de vendas com dados de duas semanas atrás, quando a diretora precisa de dados diários para decisões rápidas.
- Regra possível: "os dados devem ser atualizados no final de cada dia útil".

### Resultado esperado

Dado um problema qualquer (duplicidade, atraso, valor absurdo, campo vazio), você sabe dizer a qual dimensão ele pertence — é essa classificação que vira regra no PyDeequ (temas 08 e 09).

### Erros comuns

- **Confundir validade com consistência:** validade julga o valor isolado (zero atores); consistência julga o valor contra o conjunto/tempo (média de 4 horas).
- **Confundir acurácia com validade:** 132 minutos é um valor válido, mas não é o valor real (145) — acurácia pede fonte externa de verdade.

### Checklist

- [ ] Sei listar as seis dimensões sem consultar.
- [ ] Sei dar um exemplo e uma regra para cada dimensão.

---

## Tema 04 · PyDeequ: ambiente e preparação dos dados

### Objetivo

Subir o ambiente Spark com PyDeequ, carregar os dados de bilheteria e corrigir os problemas do DataFrame antes de medir qualidade.

### Antes de começar

- Python com Jupyter/notebook.
- O arquivo de bilheteria na pasta `dados_bilheteria_filmes/` (relativa ao notebook).

### Conceito central: o que é o PyDeequ

- **Premissa:** criar testes unitários para dados.
- **Função:** aplicar testes para garantir qualidade, do dataset inteiro até colunas específicas.
- **Base:** biblioteca baseada em Spark (implementação PySpark para Python), a partir da biblioteca Deequ (originalmente em Scala), mantida e usada pela AWS (ex.: Glue Data Quality).
- **Três objetos principais:** **Profilers**, **Analyzers** e **Checks**.
- **Objetivo:** criar restrições para aferir a qualidade e gerar métricas — e acompanhar essas métricas ao longo do tempo para entender melhorias ou pioras.

### Passo a passo

**Passo 1 — Instalar as bibliotecas**

```python
%pip install pyspark==3.5.3
%pip install pydeequ
```

> **Versões recomendadas pelo curso:** `pyspark==3.3.4` e `PyDeequ==1.1.0`. No notebook, o código instalou PySpark 3.5.3 e o PyDeequ já instalado era o 1.6.0 — divergência registrada; para reproduzir a aula, prefira as versões recomendadas.

**Passo 2 — Definir a variável de ambiente e importar**

```python
import os
os.environ['SPARK_VERSION'] = '3.5.3'

import pydeequ
from pydeequ.analyzers import *
from pydeequ.verification import *
from pyspark.sql import SparkSession, Row
from pyspark.sql.functions import regexp_replace, expr
```

**Passo 3 — Criar a sessão Spark com as configurações do PyDeequ**

```python
spark = (
    SparkSession.builder
    .config("spark.jars.packages", pydeequ.deequ_maven_coord)
    .config("spark.jars.excludes", pydeequ.f2j_maven_coord)
    .getOrCreate()
)
```

**Passo 4 — Carregar os dados de bilheteria**

O CSV usa `;` como delimitador e codificação UTF-16:

```python
df = spark.read \
    .option("header", "true") \
    .option("delimiter", ";") \
    .option('encoding', 'UTF-16') \
    .csv('./dados_bilheteria_filmes/bilheteria-diaria-obras-por-distribuidoras-2023-12.csv')

df.show(5)
df.dtypes
```

Resultado observado: 15 colunas, **todas como string** — inclusive `PUBLICO` — e a última coluna com um caractere estranho no nome: `CNPJ_DISTRIBUIDORA�`.

**Passo 5 — Corrigir os problemas do DataFrame**

```python
# Renomear a coluna CNPJ removendo o caractere extra do nome
df = df.withColumnRenamed(df.columns[-1], df.columns[-1][:-1])

# Retirar o caractere extra dos valores do CNPJ
df = df.withColumn('CNPJ_DISTRIBUIDORA', expr("substring(CNPJ_DISTRIBUIDORA, 1, length(CNPJ_DISTRIBUIDORA)-1)"))

# Alterar o tipo da coluna PUBLICO para inteiro
df = df.withColumn('PUBLICO', df['PUBLICO'].cast('integer'))

df.printSchema()
```

### Resultado esperado

Schema com `PUBLICO: integer` e `CNPJ_DISTRIBUIDORA` sem o caractere estranho no nome nem nos valores. O dataset tem **141.350 linhas** (confirmado no Tema 05).

### Erros comuns

- **Esquecer o `SPARK_VERSION` ou as configs de jars:** o PyDeequ precisa do jar do Deequ na sessão; sem isso, Analyzers e Checks falham ao rodar.
- **Ler o CSV sem `encoding UTF-16`:** nomes de coluna e valores vêm com caracteres quebrados (foi a origem do `�` no CNPJ).
- **Medir qualidade com tudo string:** média e comparações numéricas exigem o cast de `PUBLICO` antes.

### Checklist

- [ ] Ambiente instalado e sessão Spark criada com as configs do PyDeequ.
- [ ] Dados carregados, CNPJ corrigido e `PUBLICO` como inteiro.

---

## Tema 05 · PyDeequ Analyzers: fazendo perguntas aos dados

### Objetivo

Medir métricas de qualidade com Analyzers e interpretar o DataFrame de resultados.

### Antes de começar

- Tema 04 concluído: sessão `spark` ativa e `df` corrigido.

### Conceito central

Analyzers interagem com os dados fazendo perguntas específicas. Três tipos:

1. **Do dataset todo** — métricas do conjunto completo. O mais simples é o `Size()`, que retorna a quantidade de linhas.
2. **De colunas específicas** — métricas de uma única coluna. Exemplo: `Completeness()`, a razão de linhas não nulas.
3. **De comparação** — comparam duas ou mais colunas. Exemplo: `Correlation()`, a correlação de Pearson entre duas colunas.

Padrão de uso: definir o objeto de resultado, especificar os dados com `.onData(df)`, adicionar análises com `.addAnalyzer(...)` e rodar com `.run()`.

### Passo a passo

**Passo 1 — Criar o primeiro Analyzer**

```python
resultado_analise = (
    AnalysisRunner(spark)
    .onData(df)
    .addAnalyzer(Size())
    .addAnalyzer(Completeness('NOME_SALA'))
    .addAnalyzer(Completeness('PUBLICO'))
    .addAnalyzer(Mean('PUBLICO'))
    .addAnalyzer(CountDistinct('MUNICIPIO_SALA_COMPLEXO'))
    .addAnalyzer(Compliance('PUBLICO', 'PUBLICO > 10'))
    .run()
)
```

- `Size()` — tamanho do dataset.
- `Completeness('NOME_SALA')` / `Completeness('PUBLICO')` — completude de colunas específicas.
- `Mean('PUBLICO')` — média de uma coluna numérica.
- `CountDistinct('MUNICIPIO_SALA_COMPLEXO')` — contagem de valores distintos.
- `Compliance('PUBLICO', 'PUBLICO > 10')` — fração de registros que atendem à regra (sintaxe tipo SQL).

**Passo 2 — Converter o resultado para DataFrame**

`resultado_analise` retorna um `JavaObject` (não legível diretamente). Converta:

```python
resultado_df = AnalyzerContext.successMetricsAsDataFrame(spark, resultado_analise)
resultado_df.show()
```

**Passo 3 — Interpretar as colunas do resultado**

| entity | instance | name | value |
|---|---|---|---|
| Column | NOME_SALA | Completeness | 1.0 |
| Column | PUBLICO | Mean | 44.088970640254686 |
| Dataset | * | Size | 141350.0 |
| Column | PUBLICO | Completeness | 1.0 |
| Column | MUNICIPIO_SALA_COMPLEXO | CountDistinct | 443.0 |
| Column | PUBLICO | Compliance | 0.6735267067562788 |

- **entity** — o que está sendo avaliado (Column, Dataset).
- **instance** — a coluna específica, se aplicável.
- **name** — nome da análise (Completeness, Mean, Size, Compliance...).
- **value** — o resultado da métrica.

Leitura: completude de 1.0 (100%) em `NOME_SALA` e `PUBLICO`, público médio de ~44,09, 141.350 linhas, 443 municípios distintos e 67,35% dos registros com público maior que 10. Conclusão da aula: não foram identificados problemas de qualidade nos dados analisados inicialmente.

**Passo 4 — Comparar contagem exata × aproximada (exercício do notebook)**

```python
tarefa = (
    AnalysisRunner(spark)
    .onData(df)
    .addAnalyzer(ApproxCountDistinct('MUNICIPIO_SALA_COMPLEXO'))
    .addAnalyzer(CountDistinct('MUNICIPIO_SALA_COMPLEXO'))
    .run()
)

tarefa_df = AnalyzerContext.successMetricsAsDataFrame(spark, tarefa)
tarefa_df.show()
```

Resultado: `ApproxCountDistinct` = 414,0 contra `CountDistinct` = 443,0 — a contagem aproximada é mais barata, mas erra; use-a só quando a precisão exata não importar.

### Resultado esperado

Um DataFrame de métricas legível, com entity/instance/name/value, e a leitura de cada número em linguagem de negócio.

### Erros comuns

- **Tentar ler o objeto Java direto:** sempre passe por `AnalyzerContext.successMetricsAsDataFrame`.
- **Confundir métrica com regra:** Analyzer mede (67,35% acima de 10); quem aprova/reprova é o Check (Tema 07).

### Checklist

- [ ] Rodei Analyzers de dataset, de coluna e sei citar um de comparação.
- [ ] Converti e interpretei o resultado linha a linha.

---

## Tema 06 · PyDeequ Profiles: o perfil estatístico das colunas

### Objetivo

Gerar perfis estatísticos para entender rapidamente o comportamento de dados desconhecidos, antes de criar regras.

### Antes de começar

- Tema 04 concluído (`spark` e `df` prontos).

### Passo a passo

**Passo 1 — Importar e criar o profile de colunas específicas**

```python
# importação
from pydeequ.profiles import *

# Criação do profile para colunas específicas
profile = ColumnProfilerRunner(spark) \
    .onData(df.select('TITULO_ORIGINAL', 'PUBLICO')) \
    .run()
```

**Passo 2 — Acessar os perfis**

Os resultados ficam em um dicionário; itere sobre os itens para visualizar:

```python
for col, profile in profile.profiles.items():
    print(profile)
```

**Passo 3 — Interpretar o resultado**

- **TITULO_ORIGINAL (perfil de string):**
  - `completeness`: 1.0 (100%)
  - `approximateNumDistinctValues`: 150
  - `dataType`: "String" — todos os 141.350 registros são string
  - `minLength`: 4, `maxLength`: 57
- **PUBLICO (perfil numérico):**
  - `completeness`: 1.0 (100%)
  - `approximateNumDistinctValues`: 582
  - `dataType`: "Integral"
  - `mean`: 44,08 (média de público)
  - `maximum`: 906,0 · `minimum`: 1,0
  - `sum`: 6.231.976,0
  - `stdDev`: 61,57 (desvio padrão)

### Resultado esperado

Você conhece completude, tipos, valores distintos, média, máximo, mínimo e desvio padrão das colunas — a base para decidir quais testes e regras fazem sentido e se o conjunto é utilizável.

### Erros comuns

- **Criar regra sem profile:** sem conhecer mínimo/máximo/distintos, qualquer limiar vira chute.
- **Reutilizar a variável `profile` no loop:** funciona no notebook, mas sobrescreve o objeto original; se precisar dele depois, use outro nome no `for`.

### Checklist

- [ ] Gerei profile de uma coluna de texto e uma numérica.
- [ ] Sei explicar cada campo do perfil retornado.

---

## Tema 07 · PyDeequ Checks: testes de qualidade

### Objetivo

Impor condições de qualidade com Checks, executar com `VerificationSuite` e ler o resultado condição a condição.

### Antes de começar

- Tema 04 concluído. Idealmente, profiles do Tema 06 já conhecidos.

### Conceito central

Checks são condições que, se satisfeitas, indicam que os dados têm qualidade para um propósito específico. Cada check tem um **nível**: `CheckLevel.Warning` (aviso) ou `CheckLevel.Error` (erro).

### Passo a passo

**Passo 1 — Importar e criar um check padrão**

```python
from pydeequ.checks import *
from pydeequ.verification import *

# Criação de um Check padrão
# Um check padrão é um construtor genérico onde as condições serão adicionadas.
teste = Check(spark, CheckLevel.Warning, 'Teste de qualidade')
```

Parâmetros: `spark` (sessão), `CheckLevel` (nível do teste) e o nome do teste.

**Passo 2 — Criar e executar um teste com condições**

`VerificationSuite` agrupa e executa os checks sobre os dados:

```python
teste1 = (
    VerificationSuite(spark)
    .onData(df)
    .addCheck(
        teste.isUnique('PUBLICO', hint='Falha quando há valores iguais no campo público')
        .isNonNegative('PUBLICO', hint='Falha quando há valores negativos no campo público')
    )
    .run()
)
```

- `.onData(df)` — DataFrame sobre o qual o teste roda.
- `.addCheck(...)` — adiciona as condições ao check genérico.
- `isUnique('coluna', hint='mensagem')` — valores da coluna devem ser únicos.
- `isNonNegative('coluna', hint='mensagem')` — valores não podem ser negativos.
- `.run()` — executa.

**Passo 3 — Analisar os resultados**

```python
resultado_teste_1 = VerificationResult.checkResultsAsDataFrame(spark, teste1)
resultado_teste_1.show()
```

| check | check_level | check_status | constraint | constraint_status | constraint_message |
|---|---|---|---|---|---|
| Teste de qualidade | Warning | Warning | UniquenessConstraint | Failure | Value: 6.29642730... |
| Teste de qualidade | Warning | Warning | ComplianceConstraint | Success | |

- **check** — nome do teste genérico.
- **check_level** — nível (Warning/Error).
- **check_status** — status geral (Success/Failure/Warning).
- **constraint** — a condição específica aplicada.
- **constraint_status** — status da condição (Success/Failure).
- **constraint_message** — detalhe da falha, incluindo o `hint`.

Para o primeiro resultado detalhado: `resultado_teste_1.first()` retorna uma `Row` com `constraint_message='Value: 6.29642730810046E-4 does not meet the constraint requirement! Falha quando há valores iguais no campo público'`.

Leitura: `PUBLICO` não é único (esperado — público se repete entre sessões; era demonstração), mas não há valores negativos. Como o nível era Warning, o status geral ficou Warning, não erro.

### Resultado esperado

Um DataFrame de resultados por condição, e a capacidade de dizer qual condição falhou, com qual valor e por quê.

### Erros comuns

- **Usar Warning onde deveria ser Error (ou o contrário):** Warning avisa e segue; Error reprova. A escolha depende do impacto no negócio.
- **Esquecer o `hint`:** sem ele, a mensagem de falha é só o número cru, sem explicação para quem lê o relatório.

### Checklist

- [ ] Criei um check, executei via VerificationSuite e li o resultado.
- [ ] Sei a diferença entre check_status e constraint_status.

---

## Tema 08 · DAMA na prática: checks por dimensão

### Objetivo

Traduzir as dimensões do DAMA (Tema 03) em funções de verificação reutilizáveis com PyDeequ.

### Antes de começar

- Temas 03, 04 e 07 concluídos.

### Passo a passo

**Passo 0 — Função auxiliar para criar checks**

Agiliza a criação de objetos `Check` para os testes seguintes:

```python
def cria_check(spark):
    return Check(spark, CheckLevel.Error, 'Teste generico')
```

**Passo 1 — Acurácia: o tamanho do dataset está dentro do esperado?**

Acurácia é difícil de traduzir em regras, pois normalmente exige uma fonte externa que confirme as informações. A saída da aula: regras de conformidade que garantam que os dados não reflitam uma realidade absurda — aqui, a quantidade de linhas dentro de uma faixa em torno do tamanho esperado (150.000).

```python
def verifica_acuracia(spark, df):
    tamanho = 150000
    teste_generico = Check(spark, CheckLevel.Error, 'Acuracia')
    teste = (
        VerificationSuite(spark)
        .onData(df)
        .addCheck(
            teste_generico.hasSize(lambda size: size >= 0.5 * tamanho and size <= 2.5 * tamanho)
        )
        .run()
    )
    return teste.checkResults

resultado_acuracia = verifica_acuracia(spark, df)
```

`hasSize` verifica se a quantidade de registros está no intervalo definido (de 75.000 a 375.000). Resultado: `check_status: 'Success'`, constraint `SizeConstraint(Size(None))` — as 141.350 linhas estão na faixa.

Para reaplicar a regra em outros meses, o notebook criou uma função que corrige qualquer DataFrame do mesmo formato:

```python
def corrige_df(df):
    df = df.withColumnRenamed(df.columns[-1], df.columns[-1][:-1])
    df = df.withColumn('CNPJ_DISTRIBUIDORA', expr('substring(CNPJ_DISTRIBUIDORA, 1, length(CNPJ_DISTRIBUIDORA) -1)'))
    df = df.withColumn('PUBLICO', df['PUBLICO'].cast('integer'))
    return df
```

> **Atenção ao notebook:** `df_janeiro` e `df_fevereiro` foram lidos do **mesmo arquivo** de 2023-12 (ambos com 141.350 linhas). Isso é erro de caminho não trocado: os meses de comparação são janeiro e fevereiro de 2024. Corrija os caminhos antes de reaplicar a regra.

**Passo 2 — Validade: os rótulos estão no conjunto esperado?**

Verificar se as siglas de estado em `UF_SALA_COMPLEXO` pertencem à lista oficial de UFs:

```python
siglas_estados = [
    "AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA", "MT", "MS",
    "MG", "PA", "PB", "PR", "PE", "PI", "RJ", "RN", "RS", "RO", "RR", "SC",
    "SP", "SE", "TO"
]

# Função de verificação (verifica_validade):
def verifica_validade(spark, df, teste_generico):
    verificacao = (
        VerificationSuite(spark)
        .onData(df)
        .addCheck(
            teste_generico.isContainedIn('UF_SALA_COMPLEXO', siglas_estados)
        )
        .run()
    )
    return verificacao.checkResults[0]

resultado_validade = verifica_validade(spark, df, cria_check(spark))
```

Resultado esperado: `check_status: 'Success'` — todas as UFs são siglas válidas.

**Passo 3 — Completude: pelo menos 90% de registros não nulos?**

```python
def verifica_completude(spark, df, teste_generico):
    verificacao = (
        VerificationSuite(spark)
        .onData(df)
        .addCheck(
            teste_generico.haveCompleteness(df.columns, lambda comp: comp >= 0.9)
        )
        .run()
    )
    return verificacao.checkResults[0]

resultado_completude = verifica_completude(spark, df, cria_check(spark))
```

Resultado: **falha** — `check_status: 'Error'`, mensagem `Value: 0.6618747789175805 does not meet the constraint requirement!`. Atenção à leitura: `haveCompleteness` sobre `df.columns` mede a completude **combinada de todas as colunas** (fração de linhas sem nenhum nulo), que ficou em 66,19% — abaixo dos 90% exigidos. Para saber qual coluna puxa o número para baixo, rode `Completeness` coluna a coluna (Tema 05).

**Passo 4 — Unicidade: há valores repetidos onde não deveria?**

Útil para IDs ou CPFs. Na aula, aplicada a `PUBLICO` e a `CNPJ_DISTRIBUIDORA` sabendo que haveria repetição (demonstração):

```python
def verifica_unicidade(spark, df, teste_generico, coluna):
    verificacao = (
        VerificationSuite(spark)
        .onData(df)
        .addCheck(
            teste_generico.isUnique(coluna)
        )
        .run()
    )
    return verificacao.checkResults[0]

verifica_unicidade(spark, df, cria_check(spark), 'PUBLICO')
verifica_unicidade(spark, df, cria_check(spark), 'CNPJ_DISTRIBUIDORA')
```

Resultados: falha nas duas — `PUBLICO` com valor 6,29642730810046E-4 e `CNPJ_DISTRIBUIDORA` com 1,4149274849663954E-5 (a fração de valores únicos é praticamente zero; nenhuma das colunas é chave).

### Resultado esperado

Quatro funções reutilizáveis — acurácia, validade, completude e unicidade — cada uma retornando o dicionário de resultado do check, prontas para rodar em novas cargas.

### Erros comuns

- **Ler a completude combinada como se fosse de uma coluna:** 66,19% é do conjunto; investigue por coluna antes de concluir.
- **Testar unicidade em coluna que não é chave:** falha garantida; unicidade só faz sentido onde o negócio exige registro único.
- **Faixa de acurácia larga demais:** 0,5×–2,5× pega só o absurdo; ajuste a faixa ao comportamento real da fonte.

### Checklist

- [ ] Rodei as quatro verificações e sei interpretar sucesso e falha de cada uma.
- [ ] Sei reaplicar uma regra em outro mês com `corrige_df` + a função de verificação.

---

## Tema 09 · Consistência, temporalidade e sugestão de regras

### Objetivo

Fechar as dimensões restantes e usar o `ConstraintSuggestionRunner` para o PyDeequ sugerir regras a partir dos dados.

### Antes de começar

- Temas 03 e 08 concluídos.

### Passo a passo

**Passo 1 — Consistência**

No notebook, a função de verificação de consistência ficou vazia (célula sem código) e a explicação estava em uma imagem colada na célula.

> O curso não apresenta função/regra específica de consistência: define o conceito — dado coerente ao longo do tempo e com o restante do banco — e deixa a consistência como atividade. Por isso a célula ficou vazia.

**Passo 2 — Temporalidade via sugestões**

Em vez de criar um check manual para temporalidade, a aula verifica o que a biblioteca sugere como testes para a coluna. O mesmo mecanismo serve para descobrir regras em qualquer base nova.

**Passo 3 — Gerar as sugestões**

```python
from pydeequ.suggestions import *

sugestoes = (
    ConstraintSuggestionRunner(spark)
    .onData(df)
    .addConstraintRule(DEFAULT())
    .run()
)
```

- `ConstraintSuggestionRunner(spark)` — construtor que sugere as restrições mais adequadas.
- `.onData(df)` — dados a serem trabalhados.
- `.addConstraintRule(DEFAULT())` — regra padrão de sugestões básicas.
- `.run()` — executa a geração.

**Passo 4 — Acessar e interpretar as sugestões**

```python
for sugestao in sugestoes['constraint_suggestions']:
    print(f"Sugestão : {sugestao['column_name']} : {sugestao['description']}")
    print(f"teste sugerido: {sugestao['code_for_constraint']}")
```

Exemplos reais da saída:

- `REGISTRO_COMPLEXO` has no negative values → `.isNonNegative("REGISTRO_COMPLEXO")`
- `REGISTRO_COMPLEXO` has less than 1% missing values → `.hasCompleteness("REGISTRO_COMPLEXO", lambda x: x >= 0.99, "It should be above 0.99!")`
- `REGISTRO_COMPLEXO` has type Integral → `.hasDataType("REGISTRO_COMPLEXO", ConstrainableDataTypes.Integral)`
- `PAIS_OBRA` is not null
- `PAIS_OBRA` has value range 'ESTADOS UNIDOS', 'BRASIL', 'INGLATERRA' for at least 94.0% of values → `.isContainedIn("PAIS_OBRA", ["ESTADOS UNIDOS", "BRASIL", "INGLATERRA"], lambda x: x >= 0.94, "It should be above 0.94!")`
- `UF_SALA_COMPLEXO` has value range 'SP', 'RJ', 'MG', 'PR', 'RS', 'SC', 'BA', 'PE', 'GO', 'CE', 'DF', 'ES', ...

### Resultado esperado

Uma lista de regras candidatas com o código pronto de cada uma. É crucial a **interpretação humana** das sugestões: a biblioteca oferece o ponto de partida, mas ajustar valores e condições à necessidade real do negócio — e decidir a regra final — é responsabilidade de quem conhece os dados (a tríade do Tema 01).

### Erros comuns

- **Aceitar toda sugestão sem revisar:** sugestão descreve o dado como ele está hoje, inclusive os defeitos; regra boa descreve como ele deveria estar.
- **Limiar colado no observado:** se hoje são 94,0%, exigir 94,0% faz qualquer variação normal reprovar; deixe margem.

### Checklist

- [ ] Gerei sugestões com `DEFAULT()` e li descrição + código de cada uma.
- [ ] Sei explicar por que sugestão não é regra pronta.

---

## Glossário rápido

| Termo | Significado |
|---|---|
| Qualidade de dados | Dados que representam fielmente a realidade e estão disponíveis quando necessários |
| Owner dos dados | Área/pessoa proprietária, com o maior conhecimento de negócio sobre os dados |
| DAMA | Data Management Association; framework das seis dimensões de qualidade |
| Acurácia | Proximidade do dado em relação à realidade material |
| Completude | Presença dos dados necessários; fração de registros não nulos |
| Consistência | Coerência do dado com o restante da base, especialmente ao longo do tempo |
| Unicidade | Registros que devem ser únicos não se repetem |
| Validade | Valor dentro do conjunto aceitável da realidade |
| Temporalidade | Dado atualizado e disponível no tempo certo |
| PyDeequ | Biblioteca Python (sobre Spark/Deequ) de testes de qualidade de dados |
| Analyzer | Objeto que mede uma métrica (Size, Completeness, Mean...) |
| Profile | Perfil estatístico de uma coluna (completude, distintos, média, min/max...) |
| Check | Condição de qualidade com nível Warning ou Error |
| Constraint | A condição específica dentro de um check |
| VerificationSuite | Agrupa e executa checks sobre um DataFrame |
| Hint | Mensagem explicativa exibida quando uma condição falha |
| Compliance | Fração de registros que atendem a uma regra tipo SQL |
| Suggestion | Regra candidata gerada automaticamente a partir dos dados |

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

- [ ]
```
