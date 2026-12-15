# Databricks: Delta Lake e Arquitetura Medalhão (Alura)

> **Objetivo destas anotações:** ser um guia prático de consulta. Quem ler deve conseguir entender os conceitos e executar os passos mesmo sem ter assistido às aulas.

> **Como foram feitas:** leitura somente leitura das 5 aulas e 60 tarefas, sem marcar concluir, sem responder exercícios e sem executar código na conta. Os gabaritos comentados são **próprios (do Batman)**, porque o gabarito oficial não fica visível antes de responder na plataforma. Responda primeiro na Alura e só depois abra o `<details>`.

> ⚠️ **Sobre nomes no código:** onde a transcrição dos vídeos traz placeholders ou nomes genéricos, o código abaixo usa os nomes reais dos contextos do curso (`ecommerce_lakehouse.demo_pedidos_delta`, tabelas da ADOPET e `bronze_raw`) e sinaliza a troca. Colunas de exemplo devem ser conferidas com `DESCRIBE`/`printSchema()` no seu ambiente antes de executar.

## Como usar este documento

Para cada aula, siga sempre esta ordem:

1. **Objetivo** — o que você vai conseguir fazer ao final.
2. **Antes de começar** — o que precisa estar pronto.
3. **Conceitos** — a ideia por trás da prática.
4. **Passo a passo** — ações na ordem em que devem ser executadas.
5. **Código** — comandos prontos para copiar e adaptar.
6. **Resultado esperado** — como confirmar que deu certo.
7. **Erros comuns** — o que verificar quando algo não funcionar.
8. **Checklist** — marque somente depois de executar, não apenas de assistir.

> **Regra de ouro:** Delta Lake se aprende escrevendo, quebrando e voltando no tempo. A cada operação nova, rode `DESCRIBE HISTORY` e veja a versão que nasceu.

## Contexto e projetos do curso

O curso trabalha com **três contextos** que se complementam:

| Contexto | Onde aparece | Para quê |
|---|---|---|
| `ecommerce_lakehouse.demo_pedidos_delta` | Aulas 01–03 | Tabela Delta de pedidos de um e-commerce fictício: criar, carregar, atualizar, apagar, fazer merge, versionar e otimizar. |
| ADOPET (arquitetura medalhão) | Aula 04 | Pipeline completo Bronze → Silver → Gold com dados de adoção de pets: ingestão bruta, limpeza/deduplicação e agregações de negócio. |
| Auto Loader → `bronze_raw` | Aula 05 | Ingestão incremental de arquivos que chegam em um Volume, gravando na camada Bronze sem reprocessar o que já entrou. |

Além dos três contextos principais, os exercícios usam empresas fictícias curtas (Petpark, SwiftBank, Cookin'UP, Clickbonus, Meteora, Cinetopia, Indexa, HomeHub, UseDev, Checklist, Hermex Log, Gatito Petshop, Jornada Viagens, Serenatto Café & Bistrô e Fokus) para testar a decisão certa em cada cenário.

**Objetivo final do curso:** sair do pipeline tradicional frágil (arquivos soltos, sobrescrita cega, sem histórico) para um Lakehouse confiável: tabelas Delta com transações ACID, operações de update/delete/merge, Time Travel para auditoria e recuperação, arquitetura medalhão para organizar a qualidade dos dados e Auto Loader para ingestão incremental.

## Mapa do curso

| Aula | Título | Tarefas |
|---|---|---|
| 01 | Construindo um pipeline Lakehouse | 13 |
| 02 | Trabalhando com tabelas Delta | 11 |
| 03 | Versionamento e confiabilidade dos dados | 11 |
| 04 | Construindo a arquitetura Medalhão | 13 |
| 05 | Automatizando a ingestão com Auto Loader | 12 |
| | **Total** | **60** |

### Tarefas por aula

**Aula 01 — Construindo um pipeline Lakehouse (13)**
1. Apresentação
2. Preparando o ambiente
3. O problema dos pipelines tradicionais
4. Gerenciamento de dados no Petpark *(exercício)*
5. Arquitetura Lakehouse e o papel do Delta Lake
6. Organização de dados no SwiftBank *(exercício)*
7. Criando a primeira tabela Delta
8. Atualização de receitas no Cookin'UP *(exercício)*
9. Entendendo as transações ACID na prática
10. Para saber mais: tratamento de erros em escrita no delta lake
11. Histórico de recompensas no Clickbonus *(exercício)*
12. Faça como eu fiz: tabela Delta e ACID
13. O que aprendemos?

**Aula 02 — Trabalhando com tabelas Delta (11)**
1. Criando e carregando tabelas Delta
2. Atualização de inventário na Meteora *(exercício)*
3. Atualizando dados com Update e Delete
4. Garantindo a qualidade dos dados no Cinetopia *(exercício)*
5. Merge realizando Upserts de forma eficiente
6. Integração de dados de receitas no Cookin'UP *(exercício)*
7. Utilizando IA para criar e revisar operações Delta
8. Para saber mais: revisão de merge com IA
9. Revisando a sincronização de contatos na Indexa *(exercício)*
10. Faça como eu fiz: operações Delta Lake
11. O que aprendemos?

**Aula 03 — Versionamento e confiabilidade dos dados (11)**
1. Explorando o histórico de alterações com DESCRIBE HISTORY
2. Gerenciando histórico de transações no Petpark *(exercício)*
3. Recuperando versões com Time Travel
4. Utilizando versões anteriores para resolver conflitos no Petpark *(exercício)*
5. Mantendo tabelas Delta organizadas
6. Para saber mais: compactação automática no Delta Lake
7. Otimizando a performance do Clickbonus *(exercício)*
8. Validando a qualidade dos dados antes da escrita
9. Validação de dados no clube de vantagens Clickbonus *(exercício)*
10. Faça como eu fiz: Delta Lake e Time Travel
11. O que aprendemos?

**Aula 04 — Construindo a arquitetura Medalhão (13)**
1. Conhecendo a arquitetura Medalhão
2. Implementando a arquitetura Medalhão na ADOPET *(exercício)*
3. Construindo a camada Bronze
4. Gerenciamento de dados em camadas para HomeHub *(exercício)*
5. Transformando dados na camada Silver
6. Para saber mais: uso de janela para deduplicação
7. Garantindo a qualidade dos dados na UseDev *(exercício)*
8. Disponibilizando dados na camada Gold
9. Otimização de tarefas na plataforma Checklist *(exercício)*
10. Boas práticas de organização entre camadas no Databricks
11. Otimização de entregas com a arquitetura Medalhão na Hermex Log *(exercício)*
12. Faça como eu fiz: pipeline Medalhão
13. O que aprendemos?

**Aula 05 — Automatizando a ingestão com Auto Loader (12)**
1. O desafio da ingestão incremental
2. Gerenciamento de estoque no Gatito Petshop *(exercício)*
3. Conhecendo o Auto Loader
4. Escolhendo a estratégia de ingestão de dados para a Jornada Viagens *(exercício)*
5. Implementando a ingestão incremental
6. Gerenciamento de inventário no Serenatto Café & Bistrô *(exercício)*
7. Batch x Incremental quando utilizar cada abordagem
8. Para saber mais: gatilho available now no spark streaming
9. Otimizando a gestão de tarefas no aplicativo Fokus *(exercício)*
10. Faça como eu fiz: ingestão incremental
11. O que aprendemos?
12. Conclusao

---

## Aula 01 — Construindo um pipeline Lakehouse

### Objetivo
Entender por que pipelines tradicionais quebram, o que é a arquitetura Lakehouse, qual o papel do Delta Lake nela e criar a primeira tabela Delta com transações ACID.

### Antes de começar
- Workspace Databricks com cluster disponível (o curso usa o ambiente preparado na tarefa "Preparando o ambiente").
- Catálogo/schema de trabalho acessível; o contexto principal usa `ecommerce_lakehouse` como schema.
- Saber executar células de notebook em Python e SQL (`%sql`), como nos cursos anteriores da formação.

### Conceitos

**O problema dos pipelines tradicionais.** Arquivos soltos (CSV/Parquet em pastas) não têm transação: se a escrita falha no meio, sobra arquivo parcial; se duas pessoas escrevem ao mesmo tempo, uma sobrescreve a outra; não há histórico do que mudou, nem como voltar atrás. Atualizar um registro significa reescrever o arquivo inteiro, e ninguém sabe dizer qual versão dos dados um relatório usou.

**Arquitetura Lakehouse.** Combina o data lake (arquivos abertos e baratos, em qualquer formato) com garantias de data warehouse (transações, schema, governança). A peça que entrega essas garantias sobre os arquivos é o **Delta Lake**: uma camada de armazenamento aberta que grava os dados em Parquet e mantém um **log de transações** (`_delta_log`) registrando cada operação como uma nova versão da tabela.

**Transações ACID no Delta:**
- **Atomicidade:** a escrita entra inteira ou não entra; nada de tabela pela metade.
- **Consistência:** o schema é respeitado; escrita incompatível é recusada.
- **Isolamento:** leituras enxergam um retrato consistente, mesmo com escrita acontecendo.
- **Durabilidade:** depois de confirmada, a versão está gravada no log e nos arquivos.

### Passo a passo

1. Crie um notebook no workspace e conecte ao cluster.
2. Garanta o schema de trabalho e confira o catálogo atual.
3. Crie a primeira tabela Delta de pedidos (`ecommerce_lakehouse.demo_pedidos_delta`) a partir de um DataFrame ou de um `CREATE TABLE ... USING DELTA`.
4. Insira registros e confira a contagem.
5. Rode `DESCRIBE HISTORY` e observe a versão 0 (criação) e as versões seguintes (escritas).
6. Provoque uma escrita inválida (tipo incompatível) e veja a transação ser recusada sem corromper a tabela — é o ACID na prática.
7. Leia o "Para saber mais" sobre tratamento de erros em escrita: entenda a diferença entre erro de schema, conflito de escrita concorrente e falha de permissão antes de sair corrigindo no escuro.

### Código

```python
# Schema de trabalho do contexto do curso
spark.sql("CREATE SCHEMA IF NOT EXISTS ecommerce_lakehouse")
spark.sql("USE ecommerce_lakehouse")
```

```python
from pyspark.sql import Row

pedidos = [
    Row(pedido_id=1, cliente_id=101, produto="teclado", quantidade=2, valor=349.90, status="pago"),
    Row(pedido_id=2, cliente_id=102, produto="mouse", quantidade=1, valor=129.90, status="pendente"),
    Row(pedido_id=3, cliente_id=101, produto="monitor", quantidade=1, valor=1199.00, status="pago"),
]
df = spark.createDataFrame(pedidos)

# Primeira tabela Delta do curso
(df.write
   .format("delta")
   .mode("overwrite")
   .saveAsTable("ecommerce_lakehouse.demo_pedidos_delta"))
```

```sql
-- Conferência e histórico de versões
SELECT COUNT(*) AS total FROM ecommerce_lakehouse.demo_pedidos_delta;
DESCRIBE HISTORY ecommerce_lakehouse.demo_pedidos_delta;
```

> ⚠️ **Placeholder corrigido:** se a transcrição mostrar algo como `<sua_tabela>` ou `minha_tabela`, o nome real do contexto é `ecommerce_lakehouse.demo_pedidos_delta`. As colunas acima são de exemplo: confira as suas com `DESCRIBE ecommerce_lakehouse.demo_pedidos_delta` antes de adaptar consultas.

### Resultado esperado
- A tabela existe no catálogo e responde a `SELECT` como qualquer tabela SQL.
- `DESCRIBE HISTORY` mostra pelo menos a versão de criação e a da carga, com operação, horário e usuário.
- Uma escrita com tipo incompatível falha com erro claro e a contagem da tabela não muda.

### Erros comuns
- **Salvar como Parquet achando que é Delta:** sem `.format("delta")` não há log de transações, ACID nem Time Travel.
- **Confundir tabela com pasta:** no Unity Catalog, a tabela é o objeto governado; os arquivos Parquet são detalhe interno do Delta.
- **Achar que ACID dispensa validação:** ACID garante atomicidade e schema, não que o valor de negócio esteja certo (isso é a Aula 03).
- **Sobrescrever sem pensar:** `mode("overwrite")` em Delta cria nova versão (dá para voltar), mas em produção prefira operações cirúrgicas (Aula 02).

### Exercícios da aula

**1. Gerenciamento de dados no Petpark** — cenário de dados de pets/serviços sofrendo com arquivos sem controle; a decisão é sobre como organizar/garantir integridade.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

A resposta certa aponta para tabela Delta: transações ACID evitam escrita parcial e o log de transações dá histórico auditável. Arquivos soltos com sobrescrita manual são exatamente o problema que a aula apresenta.
</details>

**2. Organização de dados no SwiftBank** — cenário bancário pedindo organização e confiabilidade dos dados.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

Em contexto financeiro, o critério é governança + ACID + histórico: Lakehouse com Delta e Unity Catalog. Soluções baseadas só em pastas/arquivos não entregam isolamento nem auditoria.
</details>

**3. Atualização de receitas no Cookin'UP** — receitas precisam ser atualizadas sem bagunçar o restante da base.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

Atualização pontual pede operação transacional sobre tabela Delta (update/merge, aprofundado na Aula 02), não reescrever o arquivo inteiro nem apagar e recarregar tudo.
</details>

**4. Histórico de recompensas no Clickbonus** — é preciso saber como o saldo/histórico de recompensas evoluiu.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

Histórico é o log de transações do Delta: cada escrita vira uma versão consultável (`DESCRIBE HISTORY` + Time Travel, Aula 03). Sem Delta, reconstruir o passado vira arqueologia de arquivos.
</details>

### Checklist da Aula 01
- [ ] Sei explicar por que arquivo solto não é tabela
- [ ] Sei o papel do `_delta_log` e das versões
- [ ] Criei `ecommerce_lakehouse.demo_pedidos_delta` em formato Delta
- [ ] Conferi o resultado com `SELECT` e `DESCRIBE HISTORY`
- [ ] Vi uma escrita inválida ser recusada sem corromper a tabela

---

## Aula 02 — Trabalhando com tabelas Delta

### Objetivo
Criar e carregar tabelas Delta de verdade e operar sobre elas: `UPDATE`, `DELETE` e `MERGE` (upsert), incluindo o uso de IA para gerar e revisar essas operações sem confiar cegamente.

### Antes de começar
- Tabela `ecommerce_lakehouse.demo_pedidos_delta` criada na Aula 01.
- Um lote novo de pedidos (arquivo ou DataFrame) para simular carga incremental e atualizações.
- Chave de negócio definida: nos pedidos, `pedido_id`. Sem chave, não há merge confiável.

### Conceitos

**Criar e carregar.** Além do `saveAsTable`, dá para criar a tabela com DDL (`CREATE TABLE ... USING DELTA`) e carregar com `INSERT`, `mode("append")` ou `COPY INTO`. O ponto da aula: a carga é uma transação; ou o lote inteiro entra, ou nada entra.

**UPDATE e DELETE.** Em Delta, atualizar/apagar linhas é operação normal de tabela, não reescrita manual de arquivo. Cada `UPDATE`/`DELETE` gera uma nova versão no log — ou seja, dá para auditar e voltar atrás (Aula 03).

**MERGE (upsert).** O `MERGE` compara um lote de origem com a tabela de destino pela chave:
- casou (`WHEN MATCHED`) → atualiza;
- não casou (`WHEN NOT MATCHED`) → insere.
É a operação central de carga incremental: o mesmo comando trata pedidos novos e pedidos que mudaram de status, de forma idempotente se a chave estiver certa.

**IA para gerar/revisar operações.** A IA do Databricks ajuda a montar o `MERGE`, mas a revisão é sua: chave de junção, condições `WHEN`, colunas atualizadas e risco de duplicar linhas precisam ser conferidos antes de executar. O "Para saber mais" reforça revisar merge gerado por IA linha a linha.

### Passo a passo

1. Recrie/carregue a tabela Delta com um lote inicial e confira a contagem.
2. Faça um `UPDATE` pontual (ex.: mudar o `status` de um pedido) e um `DELETE` controlado (ex.: remover pedido cancelado de teste).
3. Confira com `SELECT` e veja as novas versões no `DESCRIBE HISTORY`.
4. Monte o lote de origem do merge: pedidos existentes com status novo + pedidos inéditos.
5. Execute o `MERGE` pela chave `pedido_id`.
6. Valide: contagem total, nenhum `pedido_id` duplicado, status atualizados só onde deviam.
7. Repita o mesmo `MERGE` e confirme que rodar de novo não duplica nada (idempotência).
8. Peça à IA uma revisão do seu `MERGE` e compare com o que você escreveu antes de aceitar qualquer sugestão.

### Código

```sql
-- UPDATE pontual
UPDATE ecommerce_lakehouse.demo_pedidos_delta
SET status = 'enviado'
WHERE pedido_id = 2;

-- DELETE controlado
DELETE FROM ecommerce_lakehouse.demo_pedidos_delta
WHERE status = 'cancelado';
```

```python
from pyspark.sql import Row

# Lote de origem: 1 pedido existente (status mudou) + 1 pedido novo
lote = spark.createDataFrame([
    Row(pedido_id=2, cliente_id=102, produto="mouse", quantidade=1, valor=129.90, status="pago"),
    Row(pedido_id=4, cliente_id=103, produto="headset", quantidade=1, valor=299.90, status="pago"),
])
lote.createOrReplaceTempView("lote_pedidos")
```

```sql
-- MERGE (upsert) pela chave de negócio
MERGE INTO ecommerce_lakehouse.demo_pedidos_delta AS destino
USING lote_pedidos AS origem
ON destino.pedido_id = origem.pedido_id
WHEN MATCHED THEN UPDATE SET
  destino.status = origem.status,
  destino.valor = origem.valor,
  destino.quantidade = origem.quantidade
WHEN NOT MATCHED THEN INSERT *;
```

```sql
-- Validações pós-merge
SELECT COUNT(*) AS total,
       COUNT(DISTINCT pedido_id) AS pedidos_unicos
FROM ecommerce_lakehouse.demo_pedidos_delta;

DESCRIBE HISTORY ecommerce_lakehouse.demo_pedidos_delta;
```

> ⚠️ **Placeholder corrigido:** nomes genéricos de transcrição (`tabela_destino`, `tabela_origem`) foram trocados pelos nomes reais do contexto: destino `ecommerce_lakehouse.demo_pedidos_delta`, origem como view temporária `lote_pedidos`. Ajuste as colunas do `UPDATE SET` às da sua tabela.

### Resultado esperado
- `UPDATE`/`DELETE` alteram só as linhas do `WHERE` e geram novas versões no histórico.
- Depois do `MERGE`, `total = pedidos_unicos` (sem duplicar) e o pedido novo entrou.
- Rodar o mesmo `MERGE` outra vez não muda a contagem.

### Erros comuns
- **Merge sem chave única:** se a origem tem a mesma chave repetida, o Delta pode recusar ou duplicar; deduplique a origem antes (Aula 04, Silver).
- **`WHEN MATCHED` atualizando tudo sem critério:** sobrescrever colunas que não deviam mudar (ex.: data de criação). Liste só o que muda.
- **Esquecer o `WHERE` no UPDATE/DELETE:** vira operação na tabela inteira. Confira com um `SELECT` com o mesmo filtro antes.
- **Confiar no merge da IA sem ler:** chave errada ou `INSERT *` com colunas fora de ordem são erros clássicos de código gerado.
- **Usar append para carga que atualiza:** append puro duplica pedido que só mudou de status; para isso existe o merge.

### Exercícios da aula

**1. Atualização de inventário na Meteora** — estoque muda e precisa refletir sem duplicar produto.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

Inventário é caso clássico de upsert: `MERGE` pela chave do produto, atualizando quantidade/preço quando existe e inserindo quando é produto novo. Append duplicaria; overwrite total é desperdício e risco.
</details>

**2. Garantindo a qualidade dos dados no Cinetopia** — dados de filmes/sessões precisam entrar consistentes.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

Qualidade começa na escrita: tabela Delta com schema respeitado e operações transacionais; lote inválido não entra pela metade. Validação de conteúdo antes da escrita é aprofundada na Aula 03.
</details>

**3. Integração de dados de receitas no Cookin'UP** — integrar um lote novo de receitas à base existente.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

Integração de lote com registros novos e alterados pede `MERGE` pela chave da receita, não append cego nem recarga completa.
</details>

**4. Revisando a sincronização de contatos na Indexa** — sincronizar contatos revisando o que a IA sugeriu.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

A decisão certa é revisar a chave de sincronização e as cláusulas `WHEN` do merge gerado, testando em amostra e conferindo duplicidades antes de aplicar na tabela real.
</details>

### Checklist da Aula 02
- [ ] Carreguei uma tabela Delta e conferi a contagem
- [ ] Fiz `UPDATE` e `DELETE` com `WHERE` conferido antes
- [ ] Executei `MERGE` pela chave e validei sem duplicados
- [ ] Repeti o merge e confirmei idempotência
- [ ] Revisei código de IA antes de executar

---

## Aula 03 — Versionamento e confiabilidade dos dados

### Objetivo
Explorar o histórico da tabela com `DESCRIBE HISTORY`, recuperar versões antigas com Time Travel, manter a tabela organizada (compactação/`OPTIMIZE`) e validar a qualidade dos dados antes da escrita.

### Antes de começar
- Tabela Delta com várias versões geradas (cargas, updates, deletes e merge das Aulas 01–02).
- Saber qual versão você quer inspecionar: o histórico mostra número, horário, operação e usuário.

### Conceitos

**DESCRIBE HISTORY.** Lista as versões da tabela a partir do log de transações: cada escrita (append, update, delete, merge, overwrite) é uma versão numerada. É a ferramenta de auditoria: quem escreveu, quando e o quê.

**Time Travel.** Ler a tabela como ela estava em uma versão ou instante anterior, sem alterar nada:
- `VERSION AS OF <n>` ou `TIMESTAMP AS OF '<data-hora>'` no SQL;
- `option("versionAsOf", n)` / `option("timestampAsOf", ...)` no PySpark.
Serve para investigar "o relatório de ontem usou quais dados?", comparar antes/depois de uma carga e recuperar registros apagados por engano (lendo a versão antiga e reinserindo o que falta). Restaurar a tabela inteira para uma versão é operação separada (`RESTORE`) — use com critério, porque ela também vira uma nova versão.

**Manutenção e compactação.** Muitas escritas pequenas geram muitos arquivos pequenos, e a leitura fica lenta. `OPTIMIZE` compacta arquivos pequenos em arquivos maiores. O "Para saber mais" trata da compactação automática. ⚠️ **Ressalva do curso:** `VACUUM` (remoção física de arquivos antigos não referenciados) é apenas citado, sem prática dedicada — e é justamente a operação que apaga a possibilidade de Time Travel para versões antigas. Não rode `VACUUM` sem entender a retenção.

**Validação antes da escrita.** ACID não impede dado errado de negócio. A aula trabalha validar o lote antes de gravar: nulos em chave, duplicidades, valores fora do domínio e tipos. Lote reprovado não entra; lote aprovado entra inteiro.

### Passo a passo

1. Rode `DESCRIBE HISTORY` e identifique as versões de cada operação que você fez.
2. Leia a tabela em uma versão antiga e compare a contagem com a atual.
3. Simule um acidente: apague um registro, confirme o sumiço e recupere a partir da versão anterior.
4. Rode `OPTIMIZE` e observe a nova versão de manutenção no histórico.
5. Monte um lote com problemas de propósito (chave nula, duplicado, valor negativo) e valide antes de escrever.
6. Só grave o lote que passar nas validações; confira o histórico depois.

### Código

```sql
-- Histórico completo de versões
DESCRIBE HISTORY ecommerce_lakehouse.demo_pedidos_delta;

-- Time Travel: ler como estava na versão 0
SELECT COUNT(*) FROM ecommerce_lakehouse.demo_pedidos_delta VERSION AS OF 0;

-- Time Travel por instante
SELECT * FROM ecommerce_lakehouse.demo_pedidos_delta
TIMESTAMP AS OF '2026-12-15 10:00:00';
```

```python
# Time Travel no PySpark
df_antigo = (spark.read.format("delta")
    .option("versionAsOf", 0)
    .table("ecommerce_lakehouse.demo_pedidos_delta"))
display(df_antigo)
```

```sql
-- Compactação de arquivos pequenos
OPTIMIZE ecommerce_lakehouse.demo_pedidos_delta;
```

```python
from pyspark.sql.functions import col, count

# Validação do lote ANTES da escrita
problemas = {
    "chave_nula": lote.filter(col("pedido_id").isNull()).count(),
    "valor_negativo": lote.filter(col("valor") < 0).count(),
    "duplicados": lote.groupBy("pedido_id").count().filter(col("count") > 1).count(),
}
assert all(v == 0 for v in problemas.values()), f"Lote reprovado: {problemas}"
# Só depois de passar: MERGE/append na tabela Delta
```

> ⚠️ **Ressalva:** os horários de `TIMESTAMP AS OF` precisam existir no histórico da sua tabela; prefira `VERSION AS OF` enquanto estiver aprendendo, porque a versão é exata e não depende de fuso.

### Resultado esperado
- Você sabe dizer qual operação gerou cada versão.
- A leitura em versão antiga mostra os dados daquele momento, sem alterar a tabela atual.
- Registro apagado é recuperável a partir da versão anterior.
- Lote inválido é barrado antes da escrita, com o motivo identificado.

### Erros comuns
- **Confundir Time Travel com backup:** ele depende dos arquivos antigos existirem; `VACUUM` agressivo destrói o passado.
- **Restaurar a tabela inteira para corrigir uma linha:** prefira ler a versão antiga e reinserir só o que falta.
- **`OPTIMIZE` achando que apaga histórico:** compactar não é vacuum; são operações diferentes.
- **Validar depois de gravar:** qualidade se garante antes da escrita; depois, o dado errado já virou versão e pode ter sido consumido.
- **Ignorar o histórico ao investigar erro:** a primeira pergunta é "qual versão introduziu isso?", e o `DESCRIBE HISTORY` responde.

### Exercícios da aula

**1. Gerenciando histórico de transações no Petpark** — acompanhar o que mudou nas transações ao longo do tempo.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

A ferramenta é o log de transações: `DESCRIBE HISTORY` para auditar versões e Time Travel para ler o estado em cada momento. Sem Delta, não há histórico confiável.
</details>

**2. Utilizando versões anteriores para resolver conflitos no Petpark** — um conflito de dados precisa ser resolvido olhando o passado.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

Compare a versão atual com a anterior ao conflito, identifique o que a escrita problemática mudou e corrija de forma cirúrgica (reinserir/atualizar), em vez de restaurar tudo no escuro.
</details>

**3. Otimizando a performance do Clickbonus** — consultas lentas por excesso de arquivos pequenos.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

Compactação com `OPTIMIZE` (e compactação automática quando aplicável) resolve o sintoma clássico de muitas escritas pequenas. Apagar histórico com vacuum não é otimização de leitura.
</details>

**4. Validação de dados no clube de vantagens Clickbonus** — pontos/recompensas não podem entrar errados.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

Validar o lote antes da escrita (chave, duplicidade, domínio de valores) e só gravar o que passar; ACID sozinho não barra regra de negócio violada.
</details>

### Checklist da Aula 03
- [ ] Li o `DESCRIBE HISTORY` e identifiquei cada operação
- [ ] Usei Time Travel por versão e comparei contagens
- [ ] Recuperei um registro a partir de versão anterior
- [ ] Rodei `OPTIMIZE` e sei a diferença para `VACUUM`
- [ ] Validei um lote antes de escrever e barrei o inválido

---

## Aula 04 — Construindo a arquitetura Medalhão

### Objetivo
Construir o pipeline medalhão completo no contexto da ADOPET: Bronze (dado bruto), Silver (dado limpo e deduplicado) e Gold (dado agregado para consumo), com boas práticas de organização entre camadas.

### Antes de começar
- Arquivos brutos da ADOPET disponíveis em um Volume (`/Volumes/<catalogo>/<schema>/<volume>/...`).
- Schema(s) para as camadas e convenção de nomes definida antes de criar tabela.
- PySpark do curso anterior: leitura, `withColumn`, cast, filtros, agregações e joins.

### Conceitos

**Arquitetura medalhão** organiza o Lakehouse em camadas de qualidade crescente:
- **Bronze:** dado como chegou, o mais fiel possível à origem. É a rede de segurança: se a transformação tiver bug, dá para reprocessar a partir daqui sem pedir o arquivo de novo.
- **Silver:** dado limpo, tipado, padronizado e deduplicado, já confiável para análise e para alimentar várias Golds.
- **Gold:** dado agregado/modelado para um consumo específico (dashboard, relatório, feature), pronto para a pergunta de negócio.

**Deduplicação com janela.** O "Para saber mais" mostra o padrão: numerar registros por chave ordenando pelo mais recente (`row_number()` sobre `Window.partitionBy(chave).orderBy(data desc)`) e manter só o primeiro. É assim que a Silver fica com um registro por entidade mesmo recebendo o mesmo dado várias vezes.

**Organização entre camadas.** Nomes consistentes (prefixo ou schema por camada), uma responsabilidade por camada, nada de pular da Bronze direto para o dashboard, e Gold nunca é fonte de outra Gold sem critério. Cada camada é tabela Delta, então cada etapa tem histórico e Time Travel próprios.

### Passo a passo

1. Defina os nomes: ex. `adopet_bronze`, `adopet_silver`, `adopet_gold` (ou schemas `bronze`/`silver`/`gold`), e não mude no meio.
2. **Bronze:** leia os arquivos brutos do Volume e grave como Delta sem transformar o conteúdo; adicione colunas de controle de ingestão (arquivo de origem, data/hora de carga).
3. Confira a Bronze: contagem igual à origem, schema como veio.
4. **Silver:** a partir da Bronze, padronize tipos e strings, trate nulos, deduplique por chave com janela mantendo o registro mais recente e grave como Delta.
5. Valide a Silver: sem chave duplicada, sem nulo em coluna obrigatória, tipos corretos.
6. **Gold:** agregue a Silver por cliente (total gasto, nº de pedidos, maior valor) e grave como Delta.
7. Confira a Gold contra a Silver: o total agregado precisa fechar com a contagem da Silver.
8. Reexecute o pipeline e confirme que nada duplica (merge/idempotência entre camadas).

### Código

```python
from pyspark.sql.functions import current_timestamp, input_file_name

# BRONZE: bruto, fiel à origem, com controle de ingestão
df_bruto = (spark.read
    .option("header", "true")
    .option("inferSchema", "true")
    .json("/Volumes/<catalogo>/<schema>/<volume>/landing/"))

df_bronze = (df_bruto
    .withColumn("_arquivo_origem", input_file_name())
    .withColumn("_ingerido_em", current_timestamp()))

(df_bronze.write.format("delta").mode("append")
    .saveAsTable("pedidos_bronze"))
```

```python
from pyspark.sql import Window
from pyspark.sql.functions import col, row_number, trim, lower, to_date

# SILVER: limpar, tipar, padronizar e deduplicar (mais recente por chave)
janela = Window.partitionBy("pedido_id").orderBy(col("data_pedido").desc())

df_silver = (spark.table("pedidos_bronze")
    .withColumn("status_pagamento", lower(trim(col("status_pagamento"))))
    .filter(col("pedido_id").isNotNull())
    .withColumn("_rn", row_number().over(janela))
    .filter(col("_rn") == 1)
    .drop("_rn"))

(df_silver.write.format("delta").mode("overwrite")
    .saveAsTable("pedidos_silver"))
```

```python
from pyspark.sql.functions import count, sum as soma, max as maximo

# GOLD: agregado pronto para consumo
df_gold = (spark.table("pedidos_silver")
    .groupBy("cliente_id", "cliente_nome")
    .agg(soma("valor").alias("total_gasto"), count("*").alias("total_pedidos"), maximo("valor").alias("maior_valor")))

(df_gold.write.format("delta").mode("overwrite")
    .saveAsTable("pedidos_gold"))
```

```sql
-- Conferências que fecham o pipeline
SELECT COUNT(*) FROM pedidos_bronze; -- no vídeo: 11 linhas, com duplicado proposital
SELECT COUNT(*) AS total, COUNT(DISTINCT pedido_id) AS unicos FROM pedidos_silver;
SELECT SUM(total_pedidos) FROM pedidos_gold;
```

> ⚠️ **Placeholders:** caminho do Volume e o cenário da Aula 04 é de pedidos (ADOPET): tabelas `pedidos_bronze`/`pedidos_silver`/`pedidos_gold`, com enriquecimento por clientes (nome/cidade) na Silver e devem ser conferidos nos arquivos reais do curso com `printSchema()`. Não grave caminho com nome de usuário/catálogo pessoal nas anotações do repositório.

### Resultado esperado
- Bronze reproduz a origem, com colunas de controle de ingestão.
- Silver sem duplicados por chave e com tipos padronizados.
- Gold agregada fechando com a Silver.
- Reexecutar não duplica registros em nenhuma camada.

### Erros comuns
- **Transformar na Bronze:** se limpar na ingestão, perde-se o dado original e o reprocessamento fica impossível.
- **Deduplicar sem critério de recência:** manter "qualquer um" dos duplicados pode ficar com o registro velho; ordene pelo mais recente.
- **Gold lendo da Bronze:** pula a limpeza e cada dashboard inventa sua própria regra.
- **Nome de tabela sem camada:** daqui a um mês ninguém sabe o que é bruto, limpo ou agregado.
- **Overwrite cego na Silver em produção:** funciona no exercício; em pipeline real prefira merge pela chave para não perder histórico nem duplicar.

### Exercícios da aula

**1. Implementando a arquitetura Medalhão na ADOPET** — desenhar as camadas para os pedidos.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

Bronze guarda o bruto com controle de ingestão, Silver limpa/tipa/deduplica por pedido_id e Gold agrega por cliente para consumo. Cada camada com responsabilidade única e tabela Delta própria.
</details>

**2. Gerenciamento de dados em camadas para HomeHub** — organizar dados de imóveis/clientes em camadas.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

O critério é qualidade crescente: nada de relatório direto do bruto; limpeza e deduplicação moram na Silver e a Gold responde à pergunta de negócio.
</details>

**3. Garantindo a qualidade dos dados na UseDev** — qualidade dos dados do e-commerce entre camadas.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

Qualidade se impõe na passagem Bronze → Silver (tipos, nulos, duplicados, domínio), com validação antes de promover o dado; a Gold só consome o que já passou.
</details>

**4. Otimização de tarefas na plataforma Checklist** — organizar o fluxo de tarefas com camadas.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

Separar bruto, tratado e agregado evita retrabalho: cada etapa lê da camada anterior já confiável, em vez de todo mundo reler e relimpar a origem.
</details>

**5. Otimização de entregas com a arquitetura Medalhão na Hermex Log** — entregas/logística com medalhão.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

Bronze recebe eventos de entrega como chegam, Silver consolida o estado atual de cada entrega deduplicado e Gold agrega indicadores (SLA, atrasos) para operação e dashboard.
</details>

### Checklist da Aula 04
- [ ] Defini nomes/convenção das camadas antes de criar tabela
- [ ] Bronze fiel à origem, com controle de ingestão
- [ ] Silver limpa, tipada e deduplicada por janela
- [ ] Gold agregada fechando com a Silver
- [ ] Reexecutei sem duplicar

---

## Aula 05 — Automatizando a ingestão com Auto Loader

### Objetivo
Automatizar a ingestão incremental com Auto Loader: arquivos novos que chegam ao Volume entram na Bronze (`bronze_raw`) sem reprocessar os antigos, e saber escolher entre batch e incremental.

### Antes de começar
- Volume com pasta de chegada de arquivos e permissão de leitura.
- Tabela Bronze de destino definida (`bronze_raw` no contexto do curso).
- Pasta de checkpoint separada e persistente — é ela que guarda o que já foi processado.

### Conceitos

**O desafio da ingestão incremental.** Reler a pasta inteira a cada carga desperdiça compute e duplica dado. Ingestão incremental processa só o que é novo desde a última execução.

**Auto Loader.** Recurso do Databricks (sobre Spark Structured Streaming) que monitora uma pasta/Volume, detecta arquivos novos e os ingere de forma incremental e escalável, com inferência/evolução de schema e checkpoint para não reprocessar. A leitura usa `spark.readStream.format("cloudFiles")`.

**Trigger AvailableNow.** O "Para saber mais" cobre o gatilho `availableNow`: processa tudo que chegou até agora e encerra — comportamento de job batch, mas com a inteligência incremental do streaming. ⚠️ **Ressalva do curso:** streaming contínuo (processo sempre ligado) não é coberto; o curso trabalha com AvailableNow, que é o padrão certo para job agendado.

**Batch x incremental.** Batch completo faz sentido para volume pequeno, recarga total controlada ou quando a origem sempre manda a foto inteira. Incremental faz sentido quando chegam arquivos novos o tempo todo, o volume cresce e reprocessar tudo ficou caro ou lento.

### Passo a passo

1. Prepare a pasta de chegada no Volume e coloque um primeiro lote de arquivos.
2. Configure a leitura com Auto Loader (`cloudFiles`), formato do arquivo e pasta de schema.
3. Configure a escrita em streaming para a tabela Delta `bronze_raw`, com `checkpointLocation` próprio.
4. Use `trigger(availableNow=True)` para processar o que chegou e encerrar.
5. Confira a contagem da `bronze_raw`.
6. Adicione um segundo lote de arquivos e rode de novo: só o lote novo entra.
7. Rode uma terceira vez sem arquivo novo: nada muda (checkpoint funcionando).
8. Confira o histórico da tabela: cada execução é uma versão.

### Código

```python
# Auto Loader: ingestão incremental para a Bronze
consulta = (spark.readStream
    .format("cloudFiles")
    .option("cloudFiles.format", "csv")
    .option("header", "true")
    .option("cloudFiles.schemaLocation",
            "/Volumes/<catalogo>/<schema>/<volume>/_schema/bronze_raw")
    .load("/Volumes/<catalogo>/<schema>/<volume>/chegada/")
    .writeStream
    .format("delta")
    .option("checkpointLocation",
            "/Volumes/<catalogo>/<schema>/<volume>/_checkpoint/bronze_raw")
    .trigger(availableNow=True)
    .toTable("bronze_raw"))

consulta.awaitTermination()
```

```sql
-- Conferência da ingestão incremental
SELECT COUNT(*) FROM bronze_raw;
DESCRIBE HISTORY bronze_raw;
```

> ⚠️ **Placeholders:** troque `<catalogo>/<schema>/<volume>` pelos nomes do seu ambiente. Schema e checkpoint ficam em pastas próprias e **não** devem ser apagados entre execuções: apagar o checkpoint faz o Auto Loader reprocessar tudo e duplicar a Bronze.

### Resultado esperado
- Primeiro lote entra inteiro na `bronze_raw`.
- Segundo lote entra sem duplicar o primeiro.
- Execução sem arquivo novo não altera a contagem.
- Cada execução aparece como versão no histórico da tabela.

### Erros comuns
- **Apagar ou trocar o checkpoint:** sem ele, o Auto Loader não sabe o que já processou e reingere tudo.
- **Checkpoint compartilhado entre pipelines:** cada ingestão tem o seu; compartilhar corrompe o controle dos dois.
- **Esperar streaming contínuo do AvailableNow:** ele processa o disponível e encerra; para tempo real de verdade é outro desenho (fora do escopo do curso).
- **Schema mudando sem estratégia:** arquivo novo com coluna nova exige decisão (evoluir schema, resgatar dados ou barrar); não deixe o padrão decidir por você em produção.
- **Ingerir direto na Silver/Gold:** Auto Loader alimenta a Bronze; limpeza continua sendo papel da camada seguinte.

### Exercícios da aula

**1. Gerenciamento de estoque no Gatito Petshop** — estoque recebendo arquivos/atualizações recorrentes.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

Chegada recorrente de arquivos pede ingestão incremental com Auto Loader para a Bronze, processando só o novo e mantendo checkpoint; reler tudo a cada vez duplica e desperdiça.
</details>

**2. Escolhendo a estratégia de ingestão de dados para a Jornada Viagens** — decidir a estratégia de ingestão do cenário.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

A escolha depende do padrão de chegada: arquivos novos frequentes e volume crescente → incremental; foto completa esporádica e pequena → batch pode bastar. O critério é custo de reprocessamento x complexidade.
</details>

**3. Gerenciamento de inventário no Serenatto Café & Bistrô** — inventário com atualizações periódicas.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

Auto Loader com AvailableNow em job agendado resolve: processa o que chegou desde a última execução e encerra, sem manter streaming ligado o dia todo.
</details>

**4. Otimizando a gestão de tarefas no aplicativo Fokus** — otimizar o processamento recorrente de tarefas.
<details>
<summary>Gabarito comentado (próprio, não oficial)</summary>

Processar só o incremental (arquivos/registros novos) em vez de recarregar a base inteira é a otimização central; checkpoint é o que garante não repetir nem pular arquivo.
</details>

### Checklist da Aula 05
- [ ] Configurei Auto Loader com `cloudFiles` e pasta de schema
- [ ] Escrevi na `bronze_raw` com checkpoint próprio
- [ ] Usei `availableNow` e confirmei que encerra sozinho
- [ ] Segundo lote entrou sem duplicar o primeiro
- [ ] Sei decidir batch x incremental pelo padrão de chegada

---

## Divergências e lacunas do curso

Registradas para não virar armadilha depois; nenhuma impede seguir o curso.

1. **`VACUUM` só citado.** A página do curso promete manutenção com Optimize e Vacuum, mas o Vacuum não tem prática dedicada. É a operação que remove arquivos antigos e limita o Time Travel: estude retenção antes de usar.
2. **Constraints sem prática dedicada.** Regras como `CHECK` e chaves no Delta aparecem no máximo conceitualmente; a validação trabalhada é a do lote antes da escrita (Aula 03).
3. **Particionamento avançado sem prática.** Particionar tabela Delta grande (e quando não particionar) não é exercitado neste curso; o tema foi só básico no curso de PySpark.
4. **Schema evolution sem prática dedicada.** O Auto Loader infere/evolui schema, mas os modos de evolução e a coluna de dados resgatados não ganham exercício próprio.
5. **Streaming contínuo não coberto.** Só o gatilho AvailableNow; processo de streaming sempre ligado, latência e exactly-once ponta a ponta ficam para depois.
6. **Placeholders de transcrição.** Nomes genéricos nos vídeos/transcrições foram trocados nestas anotações pelos nomes reais dos contextos (`ecommerce_lakehouse.demo_pedidos_delta`, tabelas ADOPET, `bronze_raw`), sempre sinalizados.
7. **Governança citada, não aprofundada.** Unity Catalog aparece como contexto de catálogo/schema/volume; permissões finas e linhagem não são o foco deste curso.

## O que o curso não cobre

- `VACUUM` na prática e política de retenção de versões.
- Constraints (`CHECK`, chaves) e qualidade declarativa.
- Particionamento avançado, liquid clustering e data skipping em profundidade.
- Schema evolution completa do Auto Loader e do Delta.
- Streaming contínuo e ingestão de fontes que não são arquivos (Kafka, CDC de banco).
- Orquestração do pipeline medalhão em produção (tema do próximo curso da formação).

## Glossário

| Termo | Significado curto |
|---|---|
| Delta Lake | Camada de armazenamento aberta sobre Parquet com log de transações, ACID e Time Travel. |
| `_delta_log` | Pasta de log que registra cada versão/operação da tabela Delta. |
| ACID | Atomicidade, Consistência, Isolamento e Durabilidade das transações. |
| Upsert | Inserir se não existe, atualizar se existe; no Delta, via `MERGE`. |
| Time Travel | Ler a tabela como estava em versão/instante anterior. |
| `DESCRIBE HISTORY` | Lista versões, operações, horários e usuários da tabela. |
| `OPTIMIZE` | Compacta arquivos pequenos em arquivos maiores para leitura eficiente. |
| `VACUUM` | Remove fisicamente arquivos antigos não referenciados; limita o Time Travel. |
| Medalhão | Organização em Bronze (bruto), Silver (limpo) e Gold (consumo). |
| Auto Loader | Ingestão incremental de arquivos do Databricks (`cloudFiles`). |
| Checkpoint | Estado persistente do streaming/Auto Loader: o que já foi processado. |
| AvailableNow | Gatilho que processa tudo que chegou e encerra a consulta. |
| Idempotência | Rodar de novo produz o mesmo resultado, sem duplicar. |

## Template final: pipeline medalhão com Auto Loader

Esqueleto reutilizável juntando as cinco aulas. Troque nomes, colunas e caminhos pelos do seu projeto e confira cada schema antes de executar.

```python
from pyspark.sql import Window
from pyspark.sql.functions import (
    col, count, current_timestamp, date_trunc,
    input_file_name, lower, row_number, to_date, trim,
)

VOLUME = "/Volumes/<catalogo>/<schema>/<volume>"

# 1) BRONZE via Auto Loader (incremental, AvailableNow)
(spark.readStream
    .format("cloudFiles")
    .option("cloudFiles.format", "csv")
    .option("header", "true")
    .option("cloudFiles.schemaLocation", f"{VOLUME}/_schema/bronze_raw")
    .load(f"{VOLUME}/chegada/")
    .withColumn("_arquivo_origem", input_file_name())
    .withColumn("_ingerido_em", current_timestamp())
    .writeStream
    .format("delta")
    .option("checkpointLocation", f"{VOLUME}/_checkpoint/bronze_raw")
    .trigger(availableNow=True)
    .toTable("bronze_raw")
    .awaitTermination())

# 2) SILVER: limpar, tipar, deduplicar por chave (mais recente)
janela = Window.partitionBy("id").orderBy(col("_ingerido_em").desc())
df_silver = (spark.table("bronze_raw")
    .filter(col("id").isNotNull())
    .withColumn("nome", trim(col("nome")))
    .withColumn("categoria", lower(trim(col("categoria"))))
    .withColumn("data_evento", to_date(col("data_evento"), "yyyy-MM-dd"))
    .withColumn("_rn", row_number().over(janela))
    .filter(col("_rn") == 1)
    .drop("_rn"))
df_silver.createOrReplaceTempView("silver_lote")

# Merge idempotente na Silver (cria na primeira vez via saveAsTable se não existir)
spark.sql("""
MERGE INTO silver AS destino
USING silver_lote AS origem
ON destino.id = origem.id
WHEN MATCHED THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *
""")

# 3) GOLD: agregado para consumo
df_gold = (spark.table("silver")
    .groupBy(date_trunc("month", col("data_evento")).alias("mes"), "categoria")
    .agg(count("*").alias("total")))
(df_gold.write.format("delta").mode("overwrite").saveAsTable("gold_resumo"))

# 4) Manutenção e auditoria
spark.sql("OPTIMIZE silver")
spark.sql("DESCRIBE HISTORY silver").show(truncate=False)
```

> ⚠️ Na primeira execução, a tabela `silver` ainda não existe para o `MERGE`: crie-a antes com `df_silver.write.format("delta").saveAsTable("silver")` ou um `CREATE TABLE IF NOT EXISTS ... USING DELTA`. Confira também se `UPDATE SET *`/`INSERT *` combinam com as colunas reais das duas tabelas.

## Checklist final do curso

- [ ] Criei tabela Delta e expliquei o papel do log de transações
- [ ] Fiz `UPDATE`, `DELETE` e `MERGE` com validação de duplicados
- [ ] Usei `DESCRIBE HISTORY` e Time Travel para auditar e recuperar
- [ ] Rodei `OPTIMIZE` e sei por que `VACUUM` exige cuidado
- [ ] Validei lote antes da escrita
- [ ] Construí Bronze → Silver → Gold com deduplicação por janela
- [ ] Ingeri com Auto Loader + AvailableNow sem duplicar
- [ ] Sei o que o curso não cobriu e onde isso entra na formação

## Próximo passo na formação

O próximo curso da sequência é **Databricks: automatizar e operar pipelines em produção** — onde este pipeline medalhão ganha agendamento, monitoramento e operação de verdade.
