# Engenharia de Dados: Pipeline de Dados Básico na Azure (Alura)

> **Objetivo destas anotações:** ser um guia prático de consulta. Quem ler deve conseguir entender os conceitos e executar os passos mesmo sem ter assistido às aulas.

> **Fontes destas anotações:** as anotações originais do Felipe (`Aula 1.md` e `Aula2.md`, mantidas na pasta), o conteúdo das 8 aulas do curso e o código real das duas Functions (`etl-ecommerce-blobtrigger/` e `etl-ecommerce-httptrigger/`). Onde o vídeo, a anotação e o código divergem, a divergência está sinalizada com ⚠️ em vez de escondida.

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

> **Regra de segurança:** chave de acesso e connection string **nunca** vão para o código nem para o Git. Elas vivem em variável de ambiente / app setting e aparecem nestas anotações só como `<CONNECTION_STRING>`.

## Progresso do curso

| Aula | Tema | Status |
|---|---|---|
| 01 | Preparando o ambiente e o Data Lake | Anotada |
| 02 | Ingestão de dados no Data Lake | Anotada |
| 03 | Transformando dados com Azure Function | Anotada |
| 04 | Criando o primeiro pipeline no Data Factory | Anotada |
| 05 | Orquestrando o pipeline completo | Anotada |
| 06 | Publicando e executando o pipeline | Anotada |
| 07 | Consultando dados no Data Lake | Anotada |
| 08 | Monitorando e finalizando o pipeline | Anotada |

> ⚠️ **Numeração:** a anotação original `Aula2.md` do Felipe corresponde à **Aula 03 oficial** do curso. A Aula 02 oficial (ingestão) não tinha anotação própria e foi reconstruída a partir do curso.

## O projeto do curso

- **Problema:** um e-commerce gera logs de eventos (cliques, visualizações, compras) em arquivos JSON. Sem tratamento, esses logs são difíceis de consultar e analisar.
- **Meta:** montar um pipeline básico e automático na Azure: o log bruto entra, é limpo e convertido para Parquet, e fica consultável com SQL.
- **Fonte dos dados:** arquivos de log em formato **JSON Lines** (um JSON completo por linha), com campos como `timestamp`, `product_id`, `action`, `price`, `quantity`, `user_id` e `event_type`.
- **Fluxo final:** arquivo na camada **bronze** → Azure Function limpa e converte → Parquet na camada **silver** → Azure Data Factory orquestra o disparo → Synapse consulta com SQL → Monitor e alertas acompanham as execuções.
- **Recursos criados no curso:** Resource Group do projeto, Storage Account (no vídeo, `stpipedadosalura001`) com contêineres `bronze` e `silver`, Function App (no vídeo, `func-etlecommerce-prd`, Python 3.11), Data Factory e workspace do Synapse.

### Arquitetura medalhão, em uma frase por camada

| Camada | O que contém | Neste curso? |
|---|---|---|
| **Bronze** | Logs brutos, do jeito que chegam | Sim |
| **Silver** | Logs limpos, tipados e em Parquet | Sim |
| **Gold** | Dados agregados prontos para BI | Não — fora do escopo |

### Mapa de serviços: quem faz o quê

| Serviço | Papel no pipeline | Analogia |
|---|---|---|
| **Resource Group** | Agrupa todos os recursos do projeto | A pasta do projeto |
| **Storage Account / Blob** | Guarda bronze e silver | O armário de arquivos |
| **Azure Functions** | Executa a limpeza e a conversão | O robô que processa |
| **Azure Data Factory** | Orquestra e dispara o pipeline | O maestro |
| **Synapse (SQL serverless)** | Consulta o Parquet com SQL | A janela de perguntas |
| **Monitor / alertas** | Mostra execuções e avisa falhas | O painel de controle |

### ⚠️ Divergências de região e nomes entre os vídeos — leia antes de começar

Os vídeos não usam sempre a mesma região nem os mesmos nomes. Para o **seu** ambiente, escolha **uma região só** e use-a em todos os recursos; misturar regiões gera latência, custo de transferência e erros de conexão difíceis de diagnosticar.

| Item | O que aparece nas fontes | O que fazer |
|---|---|---|
| Região do Resource Group / Storage | Anotação da Aula 01: “US2” e **West US 2** | Escolha uma região e repita em tudo |
| Região da Function App | Anotação da Aula 03: **East US 2** | Mesma região do Storage |
| Região do Data Factory | Vídeo da Aula 04: **West US 2**, diferente do restante | Mesma região dos demais recursos |
| Storage Account | Vídeo: `stpipedadosalura001`; código do Felipe: conexão `stpipelinedatalake0926_STORAGE` | Use o nome da **sua** conta; o nome da app setting precisa bater com o código |
| Variável da connection string | Curso cita `STORAGE_CONNECTION_STRING`; código lê `stpipelinedatalake0926_STORAGE` | Um nome só, igual no código e nas app settings |
| Nome da função | Anotação: `func_etlecommerceprd`; código: `processar_logs_ecommerce` e `http_trigger_ecommerce_logs` | Nome de função é livre; o que importa é trigger e rota |
| Caminho do blob trigger | Anotação inicial: `stpipedadosalura001/bronze`; curso: `bronze/{year}/{month}/{day}/{name}`; código: `bronze/{ano}/{mes}/{dia}/{name}.json` | O caminho **não** inclui o nome da conta — começa no contêiner |

---

## Aula 01 · Preparando o ambiente e o Data Lake

### Objetivo

Criar a base do projeto na Azure: um Resource Group para organizar os recursos, uma Storage Account para guardar os dados e os contêineres `bronze` e `silver` da arquitetura medalhão.

### Antes de começar

- Conta Azure ativa (a gratuita serve; os créditos cobrem o uso do curso).
- Uma região escolhida — e a decisão de usá-la em **todos** os recursos.
- Nomes pensados antes: Storage Account exige nome **único no mundo inteiro**, só letras minúsculas e números.

### Conceito central: Resource Group

O **Resource Group** é um contêiner lógico — uma pasta — que reúne todos os serviços de um projeto. Com ele você:

- gerencia e monitora os serviços de forma conjunta;
- aplica permissões e políticas a vários recursos de uma vez;
- **exclui tudo de uma vez** ao apagar o grupo, evitando custo esquecido rodando.

### Passo a passo

**Passo 1 — Criar o Resource Group**

1. No portal do Azure, pesquise por **Grupo de Recursos** na barra de busca.
2. Clique em **Criar**.
3. **Assinatura:** a sua (em conta gratuita, geralmente “Azure Subscription 1”).
4. **Nome:** único dentro da assinatura, sem espaços — ex.: `primeiro-pipeline-de-dados`.
5. **Região:** a região escolhida para o projeto inteiro.
6. **Tags:** opcionais; servem para organização lógica (dono, ambiente, centro de custo).
7. **Revisar + criar** → **Criar**.

**Resultado esperado:** o grupo aparece na lista de Grupos de Recursos, inicialmente vazio.

**Passo 2 — Criar a Storage Account**

A **Storage Account** é o serviço base de armazenamento do Azure: porta de entrada para logs, vídeos, imagens e data lakes. No curso, ela guarda os logs do pipeline e pode evoluir para **Data Lake Storage Gen2** (namespace hierárquico, pastas de verdade).

1. Pesquise por **Contas de armazenamento** → **Criar**.
2. **Assinatura** e **Grupo de Recursos**: os do Passo 1.
3. **Nome:** único globalmente, minúsculas e números. Convenção do curso: `st` + projeto + número — ex.: `stpipedadosalura001`.
4. **Região:** a mesma do grupo. ⚠️ A anotação original registra West US 2 aqui e East US 2 na Function — no seu ambiente, padronize.
5. **Tipo:** Armazenamento de blobs do Azure / Azure Data Lake Storage Gen2.
6. **Desempenho:** **Standard** basta para o curso; Premium é para baixa latência.
7. **Redundância:** **LRS** (local) basta para estudo. As outras opções replicam por zona e/ou região — mais segurança, mais custo.
8. **Namespace hierárquico:** habilite, para usar Data Lake Storage Gen2 depois.
9. **Acesso à rede pública:** habilitado para todas as redes **só para estudo**; em produção, restrinja.
10. **Criptografia:** padrão. **Tags:** opcionais.
11. **Revisar + criar** → acompanhar a implantação até concluir.

**Resultado esperado:** a conta aparece na lista de recursos do grupo, vazia e pronta para uso.

**Passo 3 — Criar os contêineres bronze e silver**

Na arquitetura **medalhão**, cada camada é um contêiner:

- **Bronze:** dados brutos, sem tratamento — a evidência original.
- **Silver:** dados já tratados pelo pipeline.
- **Gold:** agregados para BI (fora deste curso).

1. Abra a Storage Account criada.
2. Vá em **Navegar no Armazenamento** (Storage browser) → **Contêineres de blobs**.
3. **+ Contêiner** → nome `bronze` → criar.
4. Repita com o nome `silver`.

**Resultado esperado:** dois contêineres vazios, `bronze` e `silver`, dentro da mesma conta.

### Código

Nesta aula não há código: tudo é portal. O “código” que importa é a convenção de nomes que você vai repetir o curso inteiro:

```text
Resource Group : primeiro-pipeline-de-dados
Storage Account: st<projeto><numero>        (ex.: stpipedadosalura001)
Contêineres    : bronze | silver
Região         : UMA só, igual em todos os recursos
```

### Erros comuns

- **Nome de Storage Account recusado:** ele já existe em alguma conta do mundo. Troque o sufixo numérico.
- **Recursos em regiões diferentes:** funciona, mas cobra transferência e confunde o diagnóstico. Padronize desde o início.
- **Esquecer o namespace hierárquico:** sem ele, não há pastas reais de Data Lake Gen2; habilitar depois exige migração.
- **Apagar recurso a recurso no fim do estudo:** apague o Resource Group inteiro e confira se nada ficou cobrando.

### Exercício — solução comentada

**Cenário típico:** “por que agrupar os recursos em vez de criar cada um solto na assinatura?”

<details>
<summary>Ver solução comentada (solução própria)</summary>

Porque o Resource Group dá um ciclo de vida único ao projeto: permissão, monitoramento e exclusão valem para o conjunto. Sem grupo, o risco clássico é esquecer um recurso ligado gerando custo depois do estudo. Agrupar é a forma mais barata de governança que a Azure oferece.

</details>

### Checklist

- [ ] Resource Group criado, na região escolhida
- [ ] Storage Account criada com nome único e namespace hierárquico
- [ ] Contêineres `bronze` e `silver` criados
- [ ] Região anotada para repetir nos próximos recursos

---

## Aula 02 · Ingestão de dados no Data Lake

### Objetivo

Colocar os primeiros logs de e-commerce na camada bronze, organizados por data, e entender o formato JSON Lines.

### Antes de começar

- Aula 01 concluída: Storage Account com contêineres `bronze` e `silver`.
- Arquivo(s) de log do curso em mãos, em JSON Lines.

### Conceito central: JSON Lines e partição por data

**JSON Lines** (também chamado NDJSON) é um arquivo de texto em que **cada linha é um JSON completo e independente**:

```json
{"timestamp": "2026-05-06T10:15:00Z", "product_id": "p001", "action": "view", "price": 19.9, "quantity": 1, "user_id": "u001", "event_type": "click"}
{"timestamp": "2026-05-06T10:16:00Z", "product_id": "p002", "action": "purchase", "price": "49,90", "quantity": 2, "user_id": "u002", "event_type": "order"}
```

Vantagens para pipeline: dá para ler linha a linha sem carregar o arquivo inteiro, uma linha ruim não invalida o arquivo todo e é fácil acrescentar eventos novos no fim.

⚠️ **Não confunda com JSON array** (`[ {...}, {...} ]`): são contratos diferentes. Isso volta na Aula 03 — a Function de Blob Trigger do código do Felipe espera **array**, enquanto a de HTTP Trigger espera **JSON Lines**. O parser precisa casar com o formato real do arquivo.

A **partição por data** organiza os arquivos em pastas `ano/mes/dia`. Quem consulta depois lê só a pasta do período que interessa, em vez de varrer o lake inteiro.

### Passo a passo

1. Abra a **Storage Account** → **Contêineres** → `bronze`.
2. Clique em **Carregar** (Upload).
3. Selecione o arquivo de log do curso.
4. Antes de confirmar, defina o caminho de destino na estrutura de partição por data, por exemplo:

```text
bronze/2026/05/06/logs.json
```

5. Confirme o upload e abra a pasta do dia para conferir o arquivo lá dentro.
6. Abra o arquivo (baixar ou visualizar) e confira: uma linha = um evento, com os campos `timestamp`, `product_id`, `action`, `price`, `quantity`, `user_id`, `event_type`.

**Resultado esperado:** o log bruto está na bronze, na pasta do dia, **sem nenhuma alteração** — bronze é a cópia fiel do que chegou.

### Código

Exemplo de conferência rápida do formato antes do upload (PowerShell ou terminal com Python):

```bash
# Cada linha precisa ser um JSON válido sozinha:
python -c "import json,sys; [json.loads(l) for l in open('logs.json',encoding='utf-8') if l.strip()]; print('JSON Lines OK')"
```

Se esse comando falhar, provavelmente o arquivo é um JSON array — e aí quem lê precisa usar `json.loads` do conteúdo inteiro, não linha a linha.

### Erros comuns

- **Subir na raiz da bronze, sem pasta de data:** o Blob Trigger da Aula 03 escuta `bronze/{ano}/{mes}/{dia}/{name}.json`; arquivo fora desse padrão **não dispara** a função.
- **Editar o arquivo “para ajudar” antes de subir:** bronze guarda o bruto. Limpeza é trabalho da silver — se você altera a origem, perde a evidência e a chance de reprocessar.
- **Misturar formatos no mesmo contêiner:** array e JSON Lines no mesmo caminho quebram o parser de um dos dois.

### Exercício — solução comentada

**Cenário típico:** “chegaram logs de três dias diferentes; como organizar na bronze?”

<details>
<summary>Ver solução comentada (solução própria)</summary>

Um arquivo (ou conjunto) por dia, cada um na sua pasta `ano/mes/dia`, sem misturar datas no mesmo arquivo. Assim o reprocessamento de um dia não toca os outros, e a consulta por período lê só as pastas necessárias. A bronze preserva o bruto; quem decide o que presta é a transformação para a silver.

</details>

### Checklist

- [ ] Arquivo de log carregado na bronze
- [ ] Caminho no padrão `ano/mes/dia/arquivo`
- [ ] Formato conferido: JSON Lines, um evento por linha
- [ ] Nenhuma edição feita no arquivo bruto

---

## Aula 03 · Transformando dados com Azure Function

> Esta é a aula que a anotação original do Felipe chamava de “Aula 2” (`Aula2.md`).

### Objetivo

Criar uma Azure Function em Python que acorda quando um log novo cai na bronze, limpa os registros e grava o resultado em Parquet na silver.

### Antes de começar

- Aulas 01 e 02 concluídas: bronze com log de teste na pasta do dia.
- VS Code instalado, com a extensão **Azure Functions**.
- Para teste local: Node.js + Azure Functions Core Tools (`npm i -g azure-functions-core-tools@4`).

### Conceito central: serverless e Blob Trigger

**Azure Functions** é computação **serverless**: você entrega um pedaço de código e a Azure cuida de servidor, escala e disponibilidade. Pense num “robô” que só acorda quando é chamado — e você paga pela execução, não por máquina ligada.

O **trigger** é o que acorda a função. Nesta aula é o **Blob Trigger**: sempre que um arquivo novo é salvo no caminho observado da bronze, a função dispara sozinha, trata o dado e grava na silver. É aqui que a transformação acontece.

**Planos de hospedagem** (escolha consciente, não padrão cego):

| Plano | Como cobra / comporta | Quando faz sentido |
|---|---|---|
| **Consumo flexível** | Paga por execução; pode ter *cold start* (primeira chamada lenta) | Estudo e cargas esporádicas — o do curso |
| **Premium** | Instâncias pré-aquecidas, sem cold start | Latência previsível |
| **App Service** | Você controla a máquina/plano | Já existe plano contratado |
| **Container** | Sua imagem, isolamento total | Dependências muito específicas |

### Passo a passo

**Passo 1 — Criar a Function App no portal**

1. Pesquise por **Aplicações de funções** (Function App) → **Criar**.
2. Modelo: **Consumo flexível** (conta gratuita: os créditos cobrem o uso do curso).
3. **Assinatura:** a padrão. **Grupo de Recursos:** o mesmo da Aula 01.
4. **Nome:** convenção `func-` + projeto + ambiente — no curso, `func-etlecommerce-prd` (`func` = tipo, `etlecommerce` = projeto ETL de e-commerce, `prd` = produção).
5. **Região:** a mesma dos outros recursos. ⚠️ A anotação registra East US 2 aqui contra West US 2 no Storage — padronize na sua conta.
6. **Linguagem:** Python 3.11. **Tamanho:** 512 (a tarefa é leve).
7. **Armazenamento:** conta associada ao pipeline (a Function precisa de uma conta para o próprio funcionamento).
8. Revisar e criar.

**Passo 2 — Criar o projeto da função no VS Code**

1. Instale a extensão **Azure Functions** e faça login na conta Azure dentro do VS Code.
2. **Create Function Project** → escolha uma pasta (ex.: `etl-ecommerce-blobtrigger`) → linguagem **Python**.
3. Trigger: **Blob Trigger**.
4. **Caminho do blob:** `bronze/{year}/{month}/{day}/{name}` no curso; no código do Felipe ficou `bronze/{ano}/{mes}/{dia}/{name}.json`. ⚠️ A anotação inicial trazia `stpipedadosalura001/bronze` — o caminho **não** leva o nome da conta, começa no contêiner. Os trechos entre chaves são variáveis capturadas do caminho real.
5. **Conexão de armazenamento:** a conta do pipeline. O VS Code gera uma app setting no padrão `<conta>_STORAGE` (no código do Felipe: `stpipelinedatalake0926_STORAGE`).

O código inicial gerado só registra nome e tamanho do arquivo:

```python
import azure.functions as func
import logging

app = func.FunctionApp()

@app.blob_trigger(arg_name="myblob", path="bronze/{ano}/{mes}/{dia}/{name}.json",
                  connection="stpipelinedatalake0926_STORAGE")
def processar_logs_ecommerce(myblob: func.InputStream):
    logging.info(f"Processando arquivo: {myblob.name}")
    logging.info(f"Tamanho do arquivo: {myblob.length} bytes")
```

**Passo 3 — Escrever a limpeza**

Regras de limpeza trabalhadas no curso: descartar registro sem identificação (`user_id`/`product_id`), tipar `price` e `quantity`, deduplicar e padronizar `timestamp`.

⚠️ **O que o código real do Felipe faz** (`etl-ecommerce-blobtrigger/function_app.py`) — confira a diferença antes de confiar:

| Regra | Curso | Código do Felipe |
|---|---|---|
| Sem `user_id` | Descarta | Descarta ✔ |
| Sem `product_id` | Descarta | **Não verifica** |
| `device` vazio | — | Preenche `"unknown"` |
| `price` com vírgula (`"49,90"`) | Tipar | Troca vírgula por ponto e converte ✔ |
| `price` inválido | Tipar | Vira `0.0` (na versão HTTP, vira nulo) |
| `quantity` | Tipar | **Não trata** |
| Duplicados | Deduplicar | **Não deduplica** |
| `timestamp` | Padronizar | `pd.to_datetime(..., errors="coerce")` ✔ |
| Formato de entrada | JSON Lines | **JSON array** (`json.loads` do conteúdo inteiro) |

Trecho real da transformação:

```python
def transform_records(records: list[dict]) -> list[dict]:
    transformed = []
    for record in records:
        user_id = record.get("user_id")
        device = record.get("device")
        price = record.get("price")

        if not user_id:                      # sem identificação, fora
            continue
        if not device:                       # device vazio vira "unknown"
            record["device"] = "unknown"
        try:                                 # "49,90" -> 49.9
            record["price"] = float(str(price).replace(",", "."))
        except (ValueError, TypeError):
            record["price"] = 0.0            # inválido vira 0.0 nesta versão
        transformed.append(record)
    return transformed
```

E a tipagem no DataFrame:

```python
def to_dataframe(records: list) -> pd.DataFrame:
    df = pd.DataFrame(records)
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    return df
```

> `errors="coerce"` transforma o que não converte em nulo (`NaN`/`NaT`) em vez de derrubar a função. É uma escolha: o pipeline segue, mas o nulo precisa ser **contado e monitorado**, senão vira perda silenciosa.

**Passo 4 — Gravar Parquet na silver**

**Parquet** é formato colunar: guarda por coluna, comprime bem e permite ler só as colunas da consulta. É o formato de saída da silver.

O padrão do código: DataFrame → Parquet em memória (`BytesIO`) → upload para o contêiner `silver`, na mesma partição de data:

```python
from io import BytesIO
from azure.storage.blob import BlobServiceClient
import os

STORAGE_CONN = os.environ.get("stpipelinedatalake0926_STORAGE")  # nunca a chave no código

def save_parquet(df: pd.DataFrame, silver_path: str) -> None:
    buffer = BytesIO()
    df.to_parquet(buffer, index=False, engine="pyarrow")
    buffer.seek(0)  # volta o cursor ao início antes do upload
    client = BlobServiceClient.from_connection_string(STORAGE_CONN)
    blob_client = client.get_blob_client(
        container="silver",
        blob=silver_path.removeprefix("silver/"),
    )
    blob_client.upload_blob(buffer, overwrite=True)
```

Dependências (`requirements.txt` da versão Blob Trigger):

```text
azure-functions
azure-storage-blob
pandas
pyarrow
```

> `pyarrow` é o engine que o `to_parquet` usa. Sem ele no `requirements.txt`, a função quebra na nuvem mesmo funcionando local — guarde isso para a Aula 05.

**Passo 5 — Testar local e fazer deploy**

1. Na pasta da função: `func start` (Core Tools).
2. Suba um arquivo de teste para `bronze/ano/mes/dia/` e acompanhe o log: no teste do curso, a função leu **54 registros**.
3. Confira o Parquet gerado na silver, na mesma pasta de data.
4. Deploy pela extensão do VS Code (ícone da Azure → Deploy to Function App) para a Function App criada no Passo 1.

**Resultado esperado:** arquivo novo na bronze dispara a função sozinho; minutos depois existe um `.parquet` correspondente na silver, com registros limpos e tipados.

### Erros comuns

- **Arquivo na bronze e nada acontece:** caminho fora do padrão `bronze/ano/mes/dia/nome.json`, extensão diferente da esperada ou app setting de conexão errada. O trigger só enxerga o caminho declarado.
- **Erro de parse no JSON:** arquivo JSON Lines sendo lido como array (ou o contrário). Confira o formato real antes de culpar o código.
- **`KeyError` em `price`/`timestamp`:** se todos os registros forem descartados ou a coluna não existir, o DataFrame nasce sem a coluna e a tipagem quebra. Valide entrada vazia.
- **Transformação chamada duas vezes:** no código atual, `transform_records` roda duas vezes sobre os mesmos dados. Funciona, mas é desperdício e fonte de efeito colateral — uma chamada basta.
- **Log com o registro inteiro:** o código registra o conteúdo dos registros. Com dado real de cliente, isso é exposição de dado pessoal em log. Logue contagens e IDs, não o payload.

### Exercício — solução comentada

**Cenário típico:** “um registro veio sem `user_id` e outro com `price` igual a `"abc"`. O que a silver deve receber?”

<details>
<summary>Ver solução comentada (solução própria)</summary>

O sem `user_id` é descartado: sem identificação, o evento não serve para análise por usuário e pode ser ruído ou bot. O de preço inválido é uma decisão de negócio: virar `0.0` contamina média de preço; virar nulo preserva a verdade (“não sabemos”) e permite contar quantos vieram quebrados. O importante é a regra ser explícita, igual nas duas versões da função e monitorada — hoje Blob e HTTP divergem nisso, e divergência silenciosa é o pior resultado.

</details>

### Checklist

- [ ] Function App criada (Consumo flexível, Python 3.11, mesma região)
- [ ] Projeto criado no VS Code com Blob Trigger no caminho particionado
- [ ] Limpeza implementada e conferida contra as regras do curso
- [ ] Parquet gravado na silver a partir de teste local (`func start`)
- [ ] Deploy feito e disparo confirmado com arquivo novo na bronze

---

## Aula 04 · Criando o primeiro pipeline no Data Factory

### Objetivo

Conhecer o Azure Data Factory (ADF) como orquestrador visual e montar o primeiro pipeline, conectando bronze e silver com linked service e datasets.

### Antes de começar

- Aulas 01–03 concluídas: Storage com bronze/silver e Function publicada.
- Clareza do papel de cada peça: **Function transforma; Data Factory orquestra.** O ADF não limpa dado — ele decide **quando** e **em que ordem** as coisas rodam.

### Conceito central: orquestração

Pipeline de verdade não é um script solto: é uma sequência com dependência (“só rode a transformação se a cópia deu certo”), agendamento, retry e histórico de execução. O **Data Factory** é o serviço visual da Azure para isso: você monta o fluxo arrastando **atividades** e ligando as setas de dependência.

Peças que você vai usar o curso inteiro:

| Peça | O que é |
|---|---|
| **Pipeline** | O fluxo completo, do início ao fim |
| **Atividade** | Um passo do fluxo (Copy, Wait, Azure Function, condicional…) |
| **Linked service** | A conexão configurada com um serviço (ex.: Blob Storage) |
| **Dataset** | A descrição do dado dentro da conexão (contêiner, caminho, formato) |
| **Trigger** | O que dispara o pipeline (horário, evento, manual) |
| **Debug** | Execução de teste, antes de publicar |

### Passo a passo

1. No portal, pesquise **Data Factory** → **Criar**: mesmo Resource Group, nome do projeto e **a mesma região dos outros recursos**. ⚠️ No vídeo o ADF nasce em West US 2 enquanto o restante está em East US 2 — na sua conta, padronize.
2. Abra o **Data Factory Studio** (Launch Studio).
3. **Author** (lápis) → **Pipelines** → **+ Novo pipeline**. Dê um nome que diga o que ele faz, ex.: `pipeline_logs_ecommerce`.
4. Arraste as atividades para a tela e ligue as dependências: a seta verde é **“em caso de sucesso”** — a próxima atividade só roda se a anterior terminar bem. Existem também caminhos de falha e de conclusão; use-os de propósito, não por acidente.
5. Crie o **linked service** do armazenamento: **Manage** → **Linked services** → **+ Novo** → **Azure Blob Storage** → autenticação por chave da conta → **Test connection**. Só avance com o teste verde: linked service que não testa é erro esperando a primeira execução.
6. Crie os **datasets**: um apontando para a bronze (JSON, caminho particionado) e outro para a silver (Parquet). Dataset é o “endereço + formato” do dado; linked service é só a conexão.
7. Monte o fluxo mínimo da aula (atividades como Copy/Wait servem para aprender o encanamento; a transformação de verdade entra na Aula 05 via atividade Azure Function).
8. Clique em **Debug** para executar em modo de teste e acompanhe cada atividade ficar verde — ou leia o erro na atividade que ficar vermelha.

**Resultado esperado:** pipeline montado no Studio, linked service testado, datasets criados e uma execução de Debug concluída com sucesso.

### Código

Nesta aula o “código” é configuração. O que vale guardar é o desenho:

```text
[Trigger] -> Pipeline
               |
               +-- Atividade 1 --(sucesso)--> Atividade 2 --(sucesso)--> Fim
               |
Linked service: Azure Blob Storage (chave, testado)
Datasets      : bronze (JSON)  |  silver (Parquet)
```

> A chave usada no linked service fica guardada no ADF. Ela não vai para o Git, não vai para anotação e não vai para print de tela.

### Erros comuns

- **Confundir salvar com publicar:** no ADF, editar e salvar o rascunho **não** coloca nada em produção. Publicar é outro botão — Aula 06.
- **Dataset apontando para o contêiner errado:** bronze e silver na mesma conta facilitam a troca. Confira contêiner e caminho antes do Debug.
- **Dependência ligada no caminho errado:** atividade ligada só no “sucesso” nunca roda se a anterior falhar — às vezes é isso mesmo que você quer; às vezes você precisava do caminho de falha para alertar.
- **Região divergente:** ADF longe do Storage funciona, mas cada execução paga o pedágio de rede.

### Exercício — solução comentada

**Cenário típico:** “se a Function já dispara sozinha pelo Blob Trigger, para que serve o Data Factory?”

<details>
<summary>Ver solução comentada (solução própria)</summary>

O Blob Trigger resolve um passo isolado: chegou arquivo, processa. O ADF resolve o processo: ordem entre passos, dependência de sucesso, agendamento, retry, histórico e alerta num lugar só. Quando o pipeline cresce (validar → transformar → agregar → avisar), quem coordena é o orquestrador — a Function continua fazendo só a transformação dela.

</details>

### Checklist

- [ ] Data Factory criado no mesmo grupo e região
- [ ] Pipeline criado no Studio com atividades e dependência de sucesso
- [ ] Linked service do Blob Storage criado e **testado**
- [ ] Datasets bronze (JSON) e silver (Parquet) criados
- [ ] Debug executado com sucesso

---

## Aula 05 · Orquestrando o pipeline completo

### Objetivo

Transformar a Function em serviço chamável sob demanda (HTTP Trigger) e fazer o Data Factory chamá-la, com disparo automático quando um blob novo chega na bronze.

### Antes de começar

- Aulas 01–04 concluídas: Function de Blob Trigger publicada e pipeline inicial no ADF.
- Entendimento da diferença: **Blob Trigger = reação a evento de arquivo; HTTP Trigger = chamada sob demanda** de quem orquestra.

### Conceito central: quem chama quem

Com Blob Trigger, a Function decide sozinha quando rodar. Isso é simples, mas o orquestrador não controla ordem nem sabe quando terminou. Com **HTTP Trigger**, a Function vira um endpoint: o ADF chama via POST, espera a resposta e só então segue o fluxo. Controle e rastreabilidade ficam com o pipeline.

### Passo a passo

**Passo 1 — Criar a versão HTTP da Function**

Reaproveite as mesmas transformações; muda só a porta de entrada. Rota do curso e do código: `POST /api/process-ecommerce-logs`, recebendo **onde** está o arquivo (não os eventos):

```json
{ "folderPath": "2026/05/06", "fileName": "logs.json" }
```

Código real resumido (`etl-ecommerce-httptrigger/function_app.py`):

```python
@app.route(route="process-ecommerce-logs", methods=["POST"])
def http_trigger_ecommerce_logs(req: func.HttpRequest) -> func.HttpResponse:
    try:
        body = req.get_json()
        folder_path = body.get("folderPath")
        file_name = body.get("fileName")

        if not folder_path or not file_name:
            return func.HttpResponse(
                json.dumps({"error": "folderPath e fileName são obrigatórios"}),
                status_code=400, mimetype="application/json",
            )

        client = BlobServiceClient.from_connection_string(STORAGE_CONN)
        blob = client.get_blob_client(container="bronze",
                                      blob=f"{folder_path}/{file_name}")
        content = blob.download_blob().readall().decode("utf-8")
        records = [json.loads(line) for line in content.split("\n") if line]

        transformed = transform_records(records)
        df = to_dataframe(transformed)
        silver_path = build_silver_path(f"bronze/{folder_path}/{file_name}")
        save_parquet(df, silver_path)

        return func.HttpResponse(
            json.dumps({"status": "sucesso", "silver_path": silver_path,
                        "total_registros": len(df)}),
            status_code=200, mimetype="application/json",
        )
    except Exception as e:
        logging.error(f"Erro ao processar: {str(e)}")
        return func.HttpResponse(json.dumps({"error": str(e)}),
                                 status_code=500, mimetype="application/json")
```

⚠️ **Divergências reais entre as duas versões do código** — não são intercambiáveis:

| Ponto | Blob Trigger | HTTP Trigger |
|---|---|---|
| Entrada | JSON **array** | JSON **Lines** (um por linha) |
| `price` inválido | `0.0` | `None` (nulo) |
| Saída na silver | `ano/mes/dia/logs.json.parquet` | `ano/mes/dia/logs/data.parquet` |
| `pyarrow` no requirements | Declarado ✔ | **Ausente** — mas o código usa `engine="pyarrow"` |

A última linha é armadilha clássica: local funciona porque o ambiente já tem o pacote; na nuvem, o deploy instala só o que está no `requirements.txt`. Dependências mínimas da versão HTTP:

```text
azure-functions
azure-storage-blob
pandas
pyarrow
```

(`io`, `json` e `os` são biblioteca padrão do Python — não entram no requirements.)

> Outro detalhe do retorno atual: o campo `parquet` da resposta carrega o caminho **bronze**, não o do Parquet. Quem consome a resposta deve usar `silver_path` — e o ideal é corrigir o nome do campo.

**Passo 2 — Testar local**

```bash
func start
```

```bash
curl -X POST http://localhost:7071/api/process-ecommerce-logs \
  -H 'Content-Type: application/json' \
  -d '{"folderPath":"2026/05/06","fileName":"logs.json"}'
```

Confira: resposta `200` com `total_registros`, Parquet novo na silver, e `400` quando falta `folderPath` ou `fileName`.

**Passo 3 — Deploy e ligação no ADF**

1. Deploy da versão HTTP para a Function App (extensão do VS Code).
2. No pipeline do ADF, adicione a atividade **Azure Function**: aponte para a Function App, função/rota `process-ecommerce-logs`, método **POST**.
3. No corpo da chamada, monte o JSON com **conteúdo dinâmico** (expressões do ADF), para `folderPath`/`fileName` virem do contexto da execução — data do dia, nome do arquivo que disparou — e não texto fixo digitado.
4. Ligue a dependência de sucesso e rode **Debug**.

**Passo 4 — Trigger de evento de armazenamento**

Para o pipeline acordar sozinho: crie um **trigger de evento de armazenamento** (storage event trigger) observando a criação de blob na bronze. Arquivo novo → pipeline dispara → ADF chama a Function → Parquet na silver, sem ninguém apertar botão.

**Resultado esperado:** subir um log novo na bronze dispara o pipeline inteiro e o Parquet aparece na silver, com a execução registrada no ADF.

### Erros comuns

- **Corpo fixo na atividade Azure Function:** funciona no teste e quebra no dia seguinte, porque a pasta da data mudou. Use conteúdo dinâmico.
- **Falta `pyarrow` no requirements da versão HTTP:** erro só aparece na nuvem, na hora de gravar o Parquet.
- **Chamar a Function sem autenticação configurada:** endpoint publicado pode exigir chave de função; o ADF precisa apresentá-la. Chave vai na configuração, nunca no corpo da anotação.
- **Dois disparos para o mesmo arquivo:** Blob Trigger da Aula 03 **e** trigger de evento do ADF ativos ao mesmo tempo processam o arquivo duas vezes. Escolha um caminho de disparo por ambiente.
- **Reprocessar sobrescreve:** o upload usa `overwrite=True`; rodar de novo substitui o Parquet do dia. Isso é bom para corrigir, perigoso se ninguém percebeu.

### Exercício — solução comentada

**Cenário típico:** “quando usar Blob Trigger e quando usar HTTP Trigger chamado pelo ADF?”

<details>
<summary>Ver solução comentada (solução própria)</summary>

Blob Trigger para o caso simples e isolado: chegou, processa, acabou — sem ordem entre passos. HTTP + ADF quando existe processo: dependência entre etapas, necessidade de saber se terminou, retry controlado e histórico único da execução. O preço do controle é mais peças para configurar; o preço da simplicidade é não ter quem coordene quando o pipeline crescer.

</details>

### Checklist

- [ ] Versão HTTP criada na rota `process-ecommerce-logs`, reaproveitando a limpeza
- [ ] `requirements.txt` conferido, com `pyarrow`
- [ ] Teste local com `func start` + `curl` (200 e 400 conferidos)
- [ ] Deploy feito e atividade Azure Function ligada no pipeline com corpo dinâmico
- [ ] Trigger de evento de armazenamento disparando o pipeline pela bronze

---

## Aula 06 · Publicando e executando o pipeline

### Objetivo

Publicar o pipeline de verdade, executar ponta a ponta e validar o Parquet que cai na silver — incluindo a configuração de segredos fora do código.

### Antes de começar

- Aulas 01–05 concluídas: pipeline montado, Function HTTP publicada, trigger de evento criado.
- Acesso às **app settings** da Function App no portal.

### Conceito central: publicar ≠ salvar

No Data Factory, **salvar** guarda o rascunho no seu espaço de trabalho; **publicar** promove a versão para produção. Trigger só enxerga **versão publicada**: você pode editar o pipeline o dia inteiro que, sem publicar, o disparo automático continua rodando a versão antiga. Metade dos “mas eu já corrigi!” em ADF é isso.

### Passo a passo

**Passo 1 — Conferir a configuração (segredos fora do código)**

1. Function App → **Configurações** → **Variáveis de ambiente / app settings**.
2. Confira a setting da connection string do Storage. ⚠️ Nome: o curso cita `STORAGE_CONNECTION_STRING`; o código do Felipe lê `stpipelinedatalake0926_STORAGE`. O nome na nuvem tem que ser **exatamente** o que o código lê em `os.environ.get(...)` — um caractere diferente e a função sobe sem conexão.
3. Localmente, o mesmo valor vive no `local.settings.json`, que **não** vai para o Git:

```json
{
  "IsEncrypted": false,
  "Values": {
    "FUNCTIONS_WORKER_RUNTIME": "python",
    "AzureWebJobsStorage": "<CONNECTION_STRING_DO_HOST>",
    "stpipelinedatalake0926_STORAGE": "<CONNECTION_STRING_DOS_DADOS>"
  }
}
```

**Passo 2 — Publicar**

1. No Studio do ADF, clique em **Publish all**.
2. Revise a lista do que será publicado (pipeline, datasets, linked services, trigger) e confirme.
3. Aguarde a publicação concluir sem erro.

**Passo 3 — Executar**

1. Dispare do jeito real: suba um log novo na bronze e deixe o trigger de evento chamar o pipeline — ou use **Trigger now** para uma execução manual controlada.
2. Acompanhe em **Monitor**: execução do pipeline → atividades → status de cada uma.

**Passo 4 — Validar a silver**

Não confie no verde do Monitor sozinho. Abra o Parquet gerado e confira:

- **Colunas:** as esperadas existem, com os nomes certos.
- **Amostra:** alguns registros fazem sentido contra o log bruto.
- **Nulos:** quantos `price`/`timestamp` viraram nulo na coerção — número alto é sintoma, não detalhe.
- **Duplicados:** o mesmo evento apareceu duas vezes? (O código atual não deduplica.)
- **Tipos:** `price` numérico, `timestamp` como data/hora, não texto.
- **Campos vazios:** na amostra narrada no curso, `event_type` veio vazio — investigue se é a origem que não manda ou a transformação que perde.

**Resultado esperado:** pipeline publicado, execução completa registrada no Monitor e Parquet validado na silver contra o bruto da bronze.

### Código

Validação rápida do Parquet baixado da silver, antes da Aula 07 fazer isso com SQL:

```python
import pandas as pd

df = pd.read_parquet("data.parquet")  # arquivo baixado da silver
print(df.dtypes)                       # tipos por coluna
print(df.isna().sum())                 # nulos por coluna
print("duplicados:", df.duplicated().sum())
print(df.head())                       # amostra para conferir com a bronze
```

### Erros comuns

- **Trigger rodando a versão antiga:** editou e não publicou. Publish all depois de qualquer ajuste.
- **Função sem conexão na nuvem, funcionando local:** app setting ausente ou com nome divergente do código. Local usa `local.settings.json`; nuvem usa app settings — são dois lugares para manter iguais.
- **Connection string colada no código “só para testar”:** teste vira commit, commit vira vazamento. Variável de ambiente desde o primeiro dia.
- **Validar só pelo status verde:** pipeline verde com dado errado é pior que pipeline vermelho — ninguém investiga. Confira a silver.

### Exercício — solução comentada

**Cenário típico:** “corrigi o pipeline, o trigger disparou, mas o erro antigo continua. Por quê?”

<details>
<summary>Ver solução comentada (solução própria)</summary>

Porque trigger executa a **versão publicada**, e a correção ficou só no rascunho salvo. O ciclo certo é: corrigir → Debug para testar → **Publish all** → disparar de novo → conferir no Monitor. Sem o passo de publicar, produção nem sabe que a correção existe.

</details>

### Checklist

- [ ] App setting da connection string conferida, nome igual ao do código
- [ ] Nenhum segredo no código nem no Git
- [ ] Pipeline publicado com Publish all
- [ ] Execução ponta a ponta registrada no Monitor
- [ ] Parquet da silver validado: colunas, amostra, nulos, duplicados, tipos

---

## Aula 07 · Consultando dados no Data Lake

### Objetivo

Consultar o Parquet da silver direto com SQL, usando o pool SQL serverless do Synapse — sem carregar o dado para outro banco.

### Antes de começar

- Aulas 01–06 concluídas: Parquet validado na silver, na partição do dia.
- Workspace do Synapse criado no mesmo Resource Group (e, de novo, na mesma região).
- Caminho exato do arquivo Parquet na silver.

### Conceito central: consultar onde o dado está

O **SQL serverless** do Synapse lê arquivos direto do Data Lake com T-SQL: você aponta para o Parquet e pergunta. Não há servidor para dimensionar nem carga prévia — paga-se pelo dado lido na consulta. É a prova de que a silver ficou utilizável: se o SQL lê e os números batem, o pipeline entregou.

A peça central é o `OPENROWSET` com `BULK`: ele trata o arquivo como se fosse uma tabela.

### Passo a passo

1. Abra o **Synapse Studio** → **Develop** → novo **script SQL**, conectado ao pool **Built-in** (serverless).
2. Monte a consulta apontando para o seu arquivo. ⚠️ Troque `<storage>` e o caminho pelos **seus** — e confira se a saída da sua Function é `.../logs.json.parquet` (Blob) ou `.../logs/data.parquet` (HTTP), porque o caminho muda:

```sql
SELECT TOP 100 *
FROM OPENROWSET(
    BULK 'https://<storage>.dfs.core.windows.net/silver/2026/05/06/logs/data.parquet',
    FORMAT = 'PARQUET'
) AS logs;
```

3. Rode e confira a amostra: colunas, tipos e valores contra o que você validou na Aula 06.
4. Conte o total e compare com o `total_registros` que a Function retornou:

```sql
SELECT COUNT(*) AS total
FROM OPENROWSET(
    BULK 'https://<storage>.dfs.core.windows.net/silver/2026/05/06/logs/data.parquet',
    FORMAT = 'PARQUET'
) AS logs;
```

5. Explore padrões com agregação — por exemplo, eventos por tipo de ação:

```sql
SELECT action, COUNT(*) AS eventos
FROM OPENROWSET(
    BULK 'https://<storage>.dfs.core.windows.net/silver/2026/05/06/logs/data.parquet',
    FORMAT = 'PARQUET'
) AS logs
GROUP BY action
ORDER BY eventos DESC;
```

6. Confira os nulos que a limpeza pode ter gerado:

```sql
SELECT
    SUM(CASE WHEN price IS NULL THEN 1 ELSE 0 END)     AS price_nulo,
    SUM(CASE WHEN timestamp IS NULL THEN 1 ELSE 0 END) AS timestamp_nulo,
    SUM(CASE WHEN user_id IS NULL THEN 1 ELSE 0 END)   AS user_nulo
FROM OPENROWSET(
    BULK 'https://<storage>.dfs.core.windows.net/silver/2026/05/06/logs/data.parquet',
    FORMAT = 'PARQUET'
) AS logs;
```

**Resultado esperado:** o SQL lê o Parquet da silver, o total bate com o retorno da Function e as agregações mostram o comportamento dos eventos do dia.

### Erros comuns

- **Caminho do Parquet errado:** `logs.json.parquet` × `logs/data.parquet` conforme a versão da Function. Erro de “arquivo não encontrado” quase sempre é isso — ou a partição do dia trocada.
- **Permissão de leitura:** o Synapse precisa de acesso ao Storage. Sem papel de leitura no contêiner, a consulta falha mesmo com o caminho certo.
- **Consultar a bronze achando que é silver:** JSON bruto não é Parquet; `FORMAT = 'PARQUET'` sobre JSON só gera erro. Confira o contêiner no caminho.
- **Total não bate com a Function:** ou a validação da Aula 06 falhou, ou você está consultando o arquivo de outro dia/versão. Volte um passo antes de culpar o SQL.

### Exercício — solução comentada

**Cenário típico:** “como descobrir, só com SQL, se a limpeza está descartando registro demais?”

<details>
<summary>Ver solução comentada (solução própria)</summary>

Compare três números: linhas do arquivo bruto na bronze, `total_registros` retornado pela Function e `COUNT(*)` no Parquet da silver. A diferença entre bruto e silver é o descarte (sem `user_id`, no código atual); se ela crescer sem explicação, a origem mudou ou a regra ficou agressiva. Some a isso a contagem de nulos por coluna: descarte e coerção para nulo são as duas formas de “perder” dado, e as duas precisam de número acompanhado, não de achismo.

</details>

### Checklist

- [ ] Script SQL serverless conectado ao pool Built-in
- [ ] `OPENROWSET` lendo o Parquet certo da silver
- [ ] Total conferido contra o retorno da Function
- [ ] Agregação por `action` executada
- [ ] Nulos por coluna contados

---

## Aula 08 · Monitorando e finalizando o pipeline

### Objetivo

Acompanhar execuções no Monitor, diagnosticar falha pela causa certa, configurar alerta de falha e fechar o pipeline com validação de entrada.

### Antes de começar

- Aulas 01–07 concluídas: pipeline publicado, executando e consultável.
- Pelo menos uma execução registrada no Monitor para inspecionar.

### Conceito central: pipeline bom é pipeline observável

Pipeline que só funciona quando alguém está olhando não está pronto. Fechar o curso é deixar três coisas de pé: **histórico** (o que rodou, quando, com que resultado), **diagnóstico** (onde quebrou e por quê) e **alerta** (avisar antes de o usuário perceber).

### Passo a passo

**Passo 1 — Ler o Monitor**

1. ADF Studio → **Monitor** → **Pipeline runs**: lista de execuções com início, duração e status. Filtre por status para achar as falhas.
2. Clique numa execução para abrir as **atividades**: qual passo falhou, quanto tempo levou e qual foi a mensagem de erro.
3. Abra o log da atividade com erro antes de sair corrigindo — a mensagem costuma dizer exatamente a camada do problema.

**Passo 2 — Diagnosticar pela causa**

| Sintoma | Causa provável | Onde conferir |
|---|---|---|
| Erro de conexão / autenticação | Linked service, chave trocada, app setting ausente | Test connection; app settings da Function |
| Erro HTTP na atividade Azure Function | Rota errada, corpo inválido, função fora do ar | Resposta da atividade; log da Function |
| Erro de dados / parse | Formato do arquivo (array × JSON Lines), coluna faltando | Arquivo na bronze; validação da entrada |
| Pipeline “não disparou” | Trigger não publicado ou caminho fora do padrão | Publish all; caminho `ano/mes/dia` |
| Sucesso, mas silver errada | Regra de limpeza, caminho de saída, arquivo de outro dia | Validação da Aula 06; consulta da Aula 07 |

Ciclo de correção: **corrigir → Debug → Publish all → reexecutar → conferir no Monitor e na silver.** Pular o publicar é repetir o erro da Aula 06.

**Passo 3 — Alerta de falha**

Configure um alerta para falha de execução do pipeline, com notificação para quem opera (e-mail ou canal do time). Alerta bom diz **qual pipeline, quando e onde ver o erro** — alerta que só diz “falhou” vira ruído e passa a ser ignorado.

**Passo 4 — Validar a entrada e falhar rápido**

Antes de transformar, confira o que chegou: formato esperado, tamanho plausível, parâmetros obrigatórios presentes (`folderPath`/`fileName` no HTTP já retornam `400` se faltarem). Entrada inválida deve **falhar rápido e alto**, com mensagem clara — nunca gerar silver pela metade em silêncio.

**Resultado esperado:** execuções visíveis e filtráveis no Monitor, falha diagnosticável pela mensagem, alerta disparando em erro e entrada inválida barrada na porta.

### Código

O padrão “falhar rápido” já existe na versão HTTP — parâmetro faltando é `400` imediato, sem processar nada:

```python
if not folder_path or not file_name:
    return func.HttpResponse(
        json.dumps({"error": "folderPath e fileName são obrigatórios"}),
        status_code=400, mimetype="application/json",
    )
```

Estenda o mesmo princípio: arquivo vazio, formato inesperado e coluna obrigatória ausente devem virar erro explícito e logado, não Parquet vazio na silver.

### Erros comuns

- **Corrigir sem republicar:** o trigger segue na versão antiga e o “conserto” nunca entra em produção.
- **Alerta sem dono:** notificação para caixa que ninguém lê é o mesmo que não alertar. Defina quem recebe e o que faz ao receber.
- **Retry cego em erro de dados:** repetir execução com o mesmo arquivo quebrado só quebra de novo. Retry é para falha transitória (rede, serviço); dado errado se corrige na origem ou na regra.
- **Apagar a bronze depois de processar:** sem o bruto, não há reprocessamento quando a regra de limpeza muda. Bronze é evidência — retenção se decide por política, não por faxina.

### Exercício — solução comentada

**Cenário típico:** “o pipeline falhou de madrugada e ninguém viu; de manhã a silver estava desatualizada. O que faltou?”

<details>
<summary>Ver solução comentada (solução própria)</summary>

Faltou observabilidade completa: alerta de falha com destinatário real e, idealmente, uma conferência de frescor (“a silver de hoje existe?”) além do alerta de erro — porque pipeline que nem dispara não gera falha para alertar. Monitor mostra o passado; alerta avisa o presente; checagem de frescor pega o silêncio. Os três juntos fecham o ciclo.

</details>

### Checklist

- [ ] Execuções inspecionadas no Monitor, com filtro por status
- [ ] Log de atividade com erro lido e causa classificada
- [ ] Ciclo corrigir → Debug → publicar → reexecutar dominado
- [ ] Alerta de falha configurado, com destinatário definido
- [ ] Validação de entrada barrando formato/parâmetro inválido

---

## O pipeline completo, em uma página

```text
1. Log JSON Lines cai em bronze/ano/mes/dia/          (Aula 02)
2. Trigger de evento acorda o Data Factory            (Aula 05)
3. ADF chama a Function via POST process-ecommerce-logs (Aula 05)
4. Function limpa: sem user_id fora, device, price, timestamp (Aula 03)
5. Parquet gravado em silver/ano/mes/dia/             (Aula 03)
6. Pipeline publicado; trigger só vê versão publicada (Aula 06)
7. Synapse SQL serverless consulta o Parquet          (Aula 07)
8. Monitor + alerta acompanham cada execução          (Aula 08)
```

Base de tudo: Resource Group + Storage Account + contêineres `bronze`/`silver`, **todos na mesma região** (Aula 01), orquestrados pelo ADF com linked service testado e datasets definidos (Aula 04).

## Glossário rápido

| Termo | Significado |
|---|---|
| **Resource Group** | Pasta lógica que agrupa os recursos de um projeto na Azure |
| **Storage Account** | Conta de armazenamento; guarda contêineres e blobs |
| **Blob / contêiner** | Arquivo / “pasta” de primeiro nível dentro da Storage Account |
| **Data Lake Storage Gen2** | Storage com namespace hierárquico (pastas reais) para data lake |
| **Medalhão (bronze/silver/gold)** | Camadas: bruto → tratado → pronto para BI |
| **JSON Lines** | Um JSON completo por linha do arquivo |
| **Partição por data** | Organizar arquivos em pastas `ano/mes/dia` |
| **Serverless** | Executar código sem gerenciar servidor; paga pelo uso |
| **Azure Function** | Pedaço de código serverless disparado por um trigger |
| **Blob Trigger** | Dispara a função quando um blob novo aparece no caminho observado |
| **HTTP Trigger** | Expõe a função como endpoint HTTP chamável sob demanda |
| **Cold start** | Lentidão da primeira chamada após período ocioso |
| **Parquet** | Formato colunar comprimido, padrão da camada silver |
| **Data Factory (ADF)** | Orquestrador visual de pipelines da Azure |
| **Linked service** | Conexão configurada do ADF com um serviço |
| **Dataset** | Endereço + formato do dado dentro de uma conexão |
| **Atividade** | Um passo do pipeline (Copy, Wait, Azure Function…) |
| **Trigger (ADF)** | O que dispara o pipeline: horário, evento ou manual |
| **Debug × Publish** | Testar o rascunho × promover a versão para produção |
| **App setting** | Variável de ambiente da Function App; onde vive o segredo |
| **Connection string** | Texto de conexão com chave embutida — nunca vai para o código |
| **Synapse SQL serverless** | Consulta SQL direto nos arquivos do lake, sem servidor dedicado |
| **OPENROWSET / BULK** | Lê arquivo (ex.: Parquet) como se fosse tabela no T-SQL |
| **Monitor** | Histórico de execuções do pipeline e das atividades |

## Modelo para as próximas aulas

```markdown
## Aula XX · Nome da aula

### Objetivo
O que você vai conseguir fazer ao final.

### Antes de começar
Pré-requisitos e estado esperado do ambiente.

### Passo a passo
Ações numeradas, na ordem de execução.

### Código
Comandos prontos para copiar e adaptar (sem segredos).

### Resultado esperado
Como confirmar que deu certo.

### Erros comuns
Sintoma → causa → onde conferir.

### Exercício — solução comentada
<details><summary>Ver solução comentada (solução própria)</summary>
Princípio da solução, sem transcrever o curso.
</details>

### Checklist
- [ ] Item executado e conferido
```
