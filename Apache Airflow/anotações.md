# Apache Airflow: orquestração de pipelines com o projeto Vende+ (Alura)

> **Objetivo destas anotações:** ser um guia prático de consulta. Quem ler deve conseguir entender os conceitos do Airflow e executar os passos mesmo sem ter assistido às aulas, usando como exemplo real o projeto **Vende+** que já está nesta pasta (`vende-mais-airflow/`).
>
> **Fonte destas anotações:** o código e a documentação do próprio projeto (`dags/`, `helpers/`, `scripts/gerar_dados.py`, `docker-compose.yaml`, `docs/contexto/` e `docs/specs/`), conferidos com o curso oficial da Alura.

## Como usar este documento

Para cada tema, siga sempre esta ordem:

1. **Objetivo** — o que você vai conseguir fazer ao final.
2. **Antes de começar** — o que precisa estar pronto.
3. **Passo a passo** — ações na ordem em que devem ser executadas.
4. **Código** — comandos prontos para copiar e adaptar, tirados do projeto real.
5. **Resultado esperado** — como confirmar que deu certo.
6. **Erros comuns** — o que verificar quando algo não funcionar.
7. **Checklist** — marque somente depois de executar, não apenas de assistir.

> **Regra de ouro:** conceito sem prática vira só leitura. Ao terminar cada tema, execute pelo menos um exemplo com suas próprias mãos e anote o resultado. Neste projeto, "executar" significa subir o ambiente, gerar dados de teste e disparar as DAGs na interface.

## Progresso do estudo

| Tema | Assunto | Status |
|---|---|---|
| 01 | O que o Airflow orquestra: DAG, task, operador e sensor | Anotado |
| 02 | Subindo o ambiente com Docker Compose | Anotado |
| 03 | Anatomia de uma DAG com TaskFlow API | Anotado |
| 04 | Agendamento: cron, `start_date`, `catchup` e data lógica (`ds`) | Anotado |
| 05 | Pipeline de vendas: sensor, validação, transformação e carga | Anotado |
| 06 | Pipeline de cotação USD-BRL: API, JSON bruto e histórico de 7 dias | Anotado |
| 07 | Falhas: retries, callbacks e alerta por e-mail | Anotado |
| 08 | Organização do projeto, boas práticas e limites do que foi construído | Anotado |

> **Curso oficial (conferido na Alura):** 6 aulas — 1. Por que orquestrar tarefas?; 2. Preparando o ambiente; 3. Sua primeira DAG; 4. Construindo pipeline de cotação USD-BRL; 5. Tornando DAGs robustas; 6. Boas práticas de desenvolvimento. Este guia segue organizado por tema a partir do projeto.

## O projeto: Vende+ Data Platform

- **Empresa fictícia:** Vende+, com um time de Dados que atende Operações Comerciais e a área Financeira.
- **Problema 1 (vendas):** todo dia de manhã alguém abria o CSV de pedidos no Excel, fazia pivot por categoria, calculava total vendido e ticket médio e salvava o resumo numa pasta compartilhada — uns 40 minutos manuais, que atrasavam quando a pessoa faltava. O pedido (e-mail da Mariana Ferreira, Gerente de Operações Comerciais, em `docs/contexto/email_vendas.md`) foi automatizar para o resumo estar pronto até as 8h, com aviso se o arquivo não chegar ou vier corrompido.
- **Problema 2 (cotação):** a área Financeira consultava manualmente a cotação do dólar toda manhã para ajustar preços de importados e custo de compras em dólar. A história DATA-127 (`docs/contexto/historia_cotacao.md`) pediu busca automática diária, JSON bruto guardado para auditoria e um CSV consolidado com os últimos 7 dias.
- **Solução:** dois pipelines orquestrados pelo Apache Airflow, descritos antes em especificação (`docs/specs/SPEC_vendas.md` e `SPEC_cotacao.md`) e depois implementados em `dags/`.

### Os dois pipelines em uma frase

| Pipeline | Entrada | Saída | Quando roda (no código) |
|---|---|---|---|
| `pipeline_vendas` | `vendas_<data>.csv` com os pedidos do dia | `resumo_categoria_<data>.csv` (categoria, total de pedidos, valor total, ticket médio) | Todo dia às 7h (`schedule="0 7 * * *"`) |
| `pipeline_cotacao` | API pública de câmbio (AwesomeAPI, USD-BRL) | `cotacao_<data>.json` bruto + `historico_7dias.csv` consolidado | Manual (`schedule=None`) |

### Estrutura da pasta do projeto

```
vende-mais-airflow/
├── docker-compose.yaml     # Ambiente Airflow local (todos os serviços)
├── dags/                   # As DAGs: só orquestração, sem regra de negócio pesada
│   ├── pipeline_vendas.py
│   └── pipeline_cotacao.py
├── helpers/                # Funções de negócio (Python puro, testável fora do Airflow)
│   ├── vendas.py           #   validação, agrupamento por categoria, carga
│   ├── cotacao.py          #   chamada HTTP, JSON bruto, consolidação
│   └── callbacks.py        #   alerta de falha por e-mail
├── configs/settings.py     # Configurações por ambiente (dev/prod) — ver Tema 08
├── scripts/gerar_dados.py  # Gera CSVs fictícios de vendas para teste
├── data/                   # Arquivos de entrada, intermediários e saída
└── docs/
    ├── contexto/           # E-mail e história que originaram os pipelines
    └── specs/              # Especificações validadas antes de codar
```

A separação mais importante do projeto: **a DAG orquestra, o helper processa**. A DAG decide *o quê, quando e em que ordem*; as funções em `helpers/` fazem o trabalho com pandas/requests e não dependem do Airflow (com exceção do callback). Isso permite testar a regra de negócio com Python comum, sem subir o Airflow inteiro.

### Fora do escopo deste projeto

- Deploy em produção (o ambiente é Docker Compose local, de desenvolvimento).
- Processamento distribuído (Spark etc.) — pandas resolve o volume fictício.
- Outros operadores além do `FileSensor` e das tasks Python do TaskFlow.
- Alertas de variação cambial, histórico maior que 7 dias e outras moedas (ficaram para histórias futuras, segundo a spec).

---

## Tema 01 · O que o Airflow orquestra: DAG, task, operador e sensor

### Objetivo

Entender para que serve o Apache Airflow e reconhecer as peças básicas — DAG, task, operador, sensor, scheduler, worker e banco de metadados — enxergando cada uma no projeto Vende+.

### Antes de começar

- Saber ler Python básico (funções, decoradores e imports).
- Ter a pasta `vende-mais-airflow/` aberta no editor para acompanhar os arquivos citados.

### Conceito central: orquestrar não é processar

O Airflow **não** é a ferramenta que transforma os dados. Ele é o **maestro**: decide quando cada etapa roda, em que ordem, o que acontece se uma falhar e registra tudo (histórico, logs, status). Quem transforma é o seu código Python (aqui, pandas e requests dentro dos `helpers/`).

Analogia: o Airflow é a **receita com relógio e fiscal** — ele não cozinha, mas garante que o forno ligue às 7h, que o bolo só saia depois de assar e que alguém seja avisado se queimar.

Sem orquestrador, os dois pipelines da Vende+ seriam scripts soltos rodados na mão ou num cron do sistema operacional — sem histórico visual, sem retry padronizado, sem alerta e sem enxergar onde travou.

### Passo a passo

#### Passo 1 — Entender o que é uma DAG

**DAG** (*Directed Acyclic Graph*, grafo direcionado sem ciclos) é o pipeline desenhado como um mapa de etapas com setas de dependência: "isto roda depois daquilo", e nunca em círculo (uma etapa não pode depender, direta ou indiretamente, dela mesma).

No projeto há duas DAGs, uma por arquivo em `dags/`:

- `pipeline_vendas`: `aguardar_arquivo_vendas >> extrair_vendas >> transformar_vendas >> carregar_resumo`
- `pipeline_cotacao`: `buscar_e_salvar_cotacao >> consolidar`

O operador `>>` significa "vem antes de": a etapa da esquerda precisa terminar com sucesso para a da direita começar.

#### Passo 2 — Entender o que é uma task

**Task** é cada etapa executável da DAG — um nó do grafo. Cada execução da DAG (um *DAG run*) cria uma **instância** de cada task, com status próprio: `queued`, `running`, `success`, `failed`, `up_for_retry` etc. É esse status por etapa que permite ver, na interface, exatamente onde o pipeline parou.

#### Passo 3 — Entender operador × TaskFlow

**Operador** é a classe pronta que sabe executar um tipo de trabalho (rodar SQL, chamar uma API, esperar um arquivo...). Neste projeto aparece um operador clássico:

- `FileSensor` — espera um arquivo existir (Tema 05).

As demais tasks usam a **TaskFlow API**: você escreve uma função Python comum, decora com `@task` e o Airflow a transforma em task. Por baixo, continua sendo um operador Python — o TaskFlow é uma forma mais enxuta de escrever.

#### Passo 4 — Entender o que é um sensor

**Sensor** é um operador especial cuja única função é **esperar uma condição** ser verdadeira, verificando de tempos em tempos (*poke*). O `FileSensor` do pipeline de vendas verifica a cada 60 segundos se o CSV do dia chegou, por até 3 horas. Se o arquivo nunca chegar, a task falha por *timeout* — e é essa falha que dispara o alerta (Tema 07), cumprindo o pedido "se não chegar até as 8h, alguém precisa ser avisado".

#### Passo 5 — Reconhecer os serviços que fazem o Airflow funcionar

O Airflow não é um programa só; no `docker-compose.yaml` do projeto ele sobe como vários serviços (detalhes no Tema 02):

| Serviço | Papel |
|---|---|
| **Scheduler** | O relógio: decide quando cada DAG deve rodar e cria os DAG runs |
| **DAG processor** | Lê os arquivos em `dags/` e interpreta as DAGs |
| **API server** | Serve a interface web (porta 8080) |
| **Worker (Celery)** | Executa as tasks de verdade |
| **Triggerer** | Cuida de tasks que esperam de forma assíncrona (sensores deferíveis) |
| **PostgreSQL** | Banco de **metadados**: guarda DAGs, runs, status, Variables e Connections |
| **Redis** | Fila (*broker*) entre o scheduler e os workers (executor Celery) |

**Executor** é a estratégia de *onde* as tasks rodam. Aqui é o `CeleryExecutor`: o scheduler coloca as tasks numa fila (Redis) e os workers pegam e executam. Para estudo local existem executores mais simples, mas o projeto já nasceu com a arquitetura distribuída completa.

**Resultado esperado:** ao abrir `dags/pipeline_vendas.py`, você consegue apontar onde está a DAG, quais são as 4 tasks, qual delas é sensor e quais são TaskFlow.

### Código

O esqueleto mínimo de uma DAG TaskFlow, no formato usado no projeto:

```python
from datetime import datetime

from airflow.decorators import dag, task


@dag(
    dag_id="pipeline_cotacao",          # nome único da DAG
    start_date=datetime(2025, 1, 14),   # a partir de quando ela existe
    schedule=None,                      # None = só roda manualmente
    catchup=False,                      # não cria execuções do passado
    tags=["cotacao", "financeiro"],     # etiquetas para organizar a interface
)
def pipeline_cotacao():

    @task()
    def buscar_e_salvar_cotacao():
        ...

    @task()
    def consolidar():
        ...

    buscar_e_salvar_cotacao() >> consolidar()   # dependência entre as tasks


pipeline_cotacao()   # chamar a função registra a DAG no Airflow
```

### Resultado esperado

Você sabe explicar, com suas palavras: DAG é o mapa, task é a etapa, operador é a classe que executa, sensor é a etapa que espera, scheduler é o relógio e worker é quem trabalha.

### Erros comuns

- **Achar que o Airflow processa os dados:** ele orquestra; quem processa é o seu código. Pipeline lento quase sempre é código lento, não Airflow lento.
- **Criar dependência circular** (`a >> b >> a`): o Airflow recusa a DAG, porque um grafo com ciclo nunca terminaria.
- **Esquecer de chamar a função da DAG** no fim do arquivo (`pipeline_cotacao()`): sem a chamada, a DAG não é registrada e não aparece na interface.
- **Colocar regra de negócio pesada dentro do arquivo da DAG:** o DAG processor relê esses arquivos o tempo todo; código pesado na importação deixa tudo lento e pode quebrar a leitura das DAGs. Por isso o projeto separa `dags/` de `helpers/`.

### Checklist

- [ ] Sei explicar a diferença entre DAG, task, operador e sensor
- [ ] Identifiquei as 2 DAGs e as tasks de cada uma nos arquivos de `dags/`
- [ ] Sei o papel de scheduler, worker, PostgreSQL e Redis no ambiente
- [ ] Entendi por que a regra de negócio fica em `helpers/` e não na DAG

---

## Tema 02 · Subindo o ambiente com Docker Compose

### Objetivo

Subir o Airflow completo do projeto na sua máquina, acessar a interface, gerar dados de teste e deixar as configurações (Variables e Connection) prontas para as DAGs rodarem.

### Antes de começar

- Docker e Docker Compose instalados e rodando.
- Recursos livres: o próprio Compose do projeto verifica cerca de **4 GB de memória, 2 CPUs e 10 GB de disco**.
- Python 3 na máquina para rodar `scripts/gerar_dados.py`.
- Estar na pasta `Apache Airflow/vende-mais-airflow/`.

### Conceito central: cada serviço em um contêiner, pastas compartilhadas por volume

O `docker-compose.yaml` usa a imagem `apache/airflow:3.2.1` (padrão declarado) e sobe os serviços do Tema 01. As pastas do projeto entram nos contêineres por **volumes**:

| Pasta no seu computador | Dentro do contêiner | Para quê |
|---|---|---|
| `dags/` | `/opt/airflow/dags` | O DAG processor lê as DAGs daqui |
| `helpers/` | `/opt/airflow/helpers` | Código importado pelas DAGs |
| `data/` | `/opt/airflow/data` | CSVs de entrada, JSONs e saídas |
| `logs/` | `/opt/airflow/logs` | Logs das tasks |
| `config/` | `/opt/airflow/config` | `airflow.cfg` |
| `plugins/` | `/opt/airflow/plugins` | Plugins (vazia no projeto) |

Consequência prática: **o caminho que o código enxerga é o de dentro do contêiner** (`/opt/airflow/data/...`), não o do seu Windows/Linux. Quase todo erro de "arquivo não encontrado" neste projeto nasce de confundir os dois lados do volume.

### Passo a passo

#### Passo 1 — Criar as pastas que o Compose espera

```bash
mkdir -p logs config plugins data
```

#### Passo 2 — Criar o arquivo `.env` local

O Compose exige um `.env` na raiz do projeto. Ele guarda configuração **da sua máquina** e **nunca deve ser versionado** (nem colado em anotação):

```bash
# AIRFLOW_UID = seu usuário Linux, para os arquivos gerados não ficarem como root
echo "AIRFLOW_UID=$(id -u)" > .env
echo "PYTHONPATH=/opt/airflow" >> .env
```

Além disso, o `.env` precisa de uma **chave Fernet válida** (`FERNET_KEY`, usada para criptografar segredos guardados no banco de metadados) e das credenciais locais de administração que o `airflow-init` vai criar. Gere a sua chave e guarde só no `.env`:

```bash
python3 -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

> **Segurança:** não exponha a porta 8080 à internet com esse ambiente. É um ambiente de estudo local, com valores padrão de desenvolvimento.

#### Passo 3 — Validar e inicializar

```bash
docker compose config --quiet   # valida o YAML sem subir nada
docker compose up airflow-init  # cria tabelas no PostgreSQL e o usuário admin
```

O `airflow-init` roda uma vez e termina; ele também confere memória, CPU e disco disponíveis.

#### Passo 4 — Subir os serviços e conferir

```bash
docker compose up -d
docker compose ps
```

**Resultado esperado:** os serviços `postgres`, `redis`, `airflow-apiserver`, `airflow-scheduler`, `airflow-dag-processor`, `airflow-worker` e `airflow-triggerer` aparecem como `running`/`healthy`. A interface abre em `http://localhost:8080` com as credenciais que você configurou na inicialização.

> As DAGs nascem **pausadas** (`DAGS_ARE_PAUSED_AT_CREATION=true` no Compose). É proposital: nada roda sozinho antes de você revisar e ativar na interface.

#### Passo 5 — Garantir que os imports de `helpers` funcionem

As DAGs fazem `import helpers.vendas` e `from helpers.callbacks import notificar_falha`. Para isso funcionar dentro do contêiner são necessárias duas coisas, já previstas no projeto:

1. O volume `helpers:/opt/airflow/helpers` no `docker-compose.yaml`.
2. `PYTHONPATH=/opt/airflow` no ambiente dos serviços (via `.env`).

Sem isso, as DAGs quebram na importação com `ModuleNotFoundError: No module named 'helpers'` e nem aparecem na interface — o erro fica registrado como *import error* (Passo 7).

#### Passo 6 — Criar as Variables e a Connection que as DAGs esperam

As DAGs não têm caminhos fixos no código de vendas: elas leem **Variables** do Airflow (configuração guardada no banco de metadados, editável na interface em *Admin → Variables*). Crie:

| Variable | Valor (caminho dentro do contêiner) |
|---|---|
| `vendas_dir_input` | `/opt/airflow/data` |
| `vendas_dir_temp` | `/opt/airflow/data/temp` |
| `vendas_dir_output` | `/opt/airflow/data/output` |
| `email_alertas` | Um endereço de teste que você controle |

E a **Connection** de filesystem usada pelo `FileSensor` (*Admin → Connections*):

| Campo | Valor |
|---|---|
| Connection Id | `fs_default` |
| Connection Type | File (path) |
| Path | `/` |

O caminho base `/` faz sentido porque o sensor já recebe o caminho absoluto completo (`/opt/airflow/data/vendas_<data>.csv`).

#### Passo 7 — Gerar dados de teste e conferir erros de importação

```bash
python3 scripts/gerar_dados.py
docker compose exec airflow-scheduler airflow dags list-import-errors
```

O gerador cria 3 arquivos em `data/` — hoje e os dois dias anteriores — cada um com 80 linhas de vendas fictícias (5 categorias, produtos e preços sorteados com semente fixa por data, então o mesmo dia sempre gera o mesmo arquivo).

**Resultado esperado:** `list-import-errors` não lista nada e as duas DAGs (`pipeline_vendas` e `pipeline_cotacao`) aparecem na interface, pausadas.

#### Passo 8 — Parar o ambiente sem perder o banco

```bash
docker compose down
```

Isso para os contêineres preservando o volume do PostgreSQL (histórico, Variables e Connections continuam lá na próxima subida).

### Código

Resumo dos comandos do ambiente:

```bash
cd "Apache Airflow/vende-mais-airflow"
mkdir -p logs config plugins data
echo "AIRFLOW_UID=$(id -u)" > .env      # + PYTHONPATH e FERNET_KEY, sem versionar
docker compose config --quiet
docker compose up airflow-init
docker compose up -d
docker compose ps
python3 scripts/gerar_dados.py
docker compose exec airflow-scheduler airflow dags list-import-errors
# interface: http://localhost:8080
docker compose down                     # para preservando o volume do banco
```

### Resultado esperado

Interface acessível, duas DAGs visíveis e pausadas, nenhum erro de importação, Variables e Connection criadas e 3 CSVs de teste em `data/`.

### Erros comuns

- **`ModuleNotFoundError: No module named 'helpers'`:** falta o volume de `helpers/` ou o `PYTHONPATH=/opt/airflow`. Confira os dois e reinicie os serviços.
- **DAG não aparece na interface:** quase sempre é erro de importação. Rode `airflow dags list-import-errors` em vez de chutar.
- **Arquivo gerado como `root` na sua pasta:** `AIRFLOW_UID` não corresponde ao seu usuário. Ajuste no `.env` e recrie os contêineres.
- **Porta 8080 ocupada:** outro serviço já usa a porta; pare-o ou troque o mapeamento no Compose.
- **Subir tudo sem rodar o `airflow-init`:** o banco de metadados fica sem tabelas/usuário e os serviços falham ao conectar.
- **Versionar o `.env`:** ele contém a chave Fernet e credenciais locais. Mantenha fora do Git.

> **Conferido no curso:** ele usa esta mesma arquitetura completa — Airflow 3 via Docker Compose oficial, `CeleryExecutor`, PostgreSQL como banco de metadados e Redis como broker, com os serviços `api-server`, `scheduler`, `dag-processor`, `worker`, `triggerer` e `flower`. O Compose do projeto declara `apache/airflow:3.2.1`; imports/providers precisam ser compatíveis com a imagem instalada.

### Checklist

- [ ] Ambiente sobe com `docker compose up -d` e todos os serviços ficam saudáveis
- [ ] Consigo entrar na interface em `http://localhost:8080`
- [ ] Variables `vendas_dir_input`, `vendas_dir_temp`, `vendas_dir_output` e `email_alertas` criadas
- [ ] Connection `fs_default` criada com caminho base `/`
- [ ] `gerar_dados.py` executado e CSVs visíveis em `data/`
- [ ] Nenhum erro em `list-import-errors`

---

## Tema 03 · Anatomia de uma DAG com TaskFlow API

### Objetivo

Ler e escrever uma DAG TaskFlow entendendo cada peça: decoradores `@dag` e `@task`, `default_args`, dependências com `>>`, passagem de dados entre tasks (XCom) e leitura de configuração com `Variable.get`.

### Antes de começar

- Ambiente do Tema 02 de pé (ou pelo menos os arquivos abertos para leitura).
- `dags/pipeline_vendas.py` e `dags/pipeline_cotacao.py` abertos lado a lado.

### Conceito central: a DAG é uma função, as tasks são funções dentro dela

Na TaskFlow API, você declara a DAG decorando uma função com `@dag(...)` e declara cada task decorando funções internas com `@task`. Chamar uma task dentro do corpo da DAG **não executa** a função na hora — registra a task no grafo e devolve uma referência para ligar dependências e passar resultados adiante.

### Passo a passo

#### Passo 1 — Ler o cabeçalho da DAG

```python
@dag(
    dag_id="pipeline_vendas",
    start_date=datetime(2025, 1, 14),
    schedule="0 7 * * *",
    catchup=False,
    tags=["vendas"],
    default_args=ARGS_PADRAO,
)
def pipeline_vendas():
    ...
```

| Parâmetro | Significado |
|---|---|
| `dag_id` | Nome único da DAG; é como ela aparece na interface e nos logs |
| `start_date` | A partir de quando a DAG passa a existir para o scheduler |
| `schedule` | Quando ela roda sozinha (cron, Tema 04) ou `None` para manual |
| `catchup` | Se o Airflow deve criar execuções atrasadas desde o `start_date` |
| `tags` | Etiquetas para filtrar/organizar na interface |
| `default_args` | Configurações herdadas por todas as tasks (retries, callback...) |

#### Passo 2 — Entender o `default_args` compartilhado

As duas DAGs usam o mesmo bloco:

```python
ARGS_PADRAO = {
    "retries": 1,                                   # tenta de novo 1 vez se falhar
    "retry_delay": timedelta(minutes=1),            # espera 1 minuto entre tentativas
    "on_failure_callback": notificar_falha,         # avisa por e-mail na falha (Tema 07)
}
```

Definir uma vez e passar em `default_args` evita repetir a configuração task a task — e garante que **toda** task nova já nasça com retry e alerta.

#### Passo 3 — Ler uma task TaskFlow

```python
@task
def extrair_vendas(**context):
    ds = context["ds"]
    dir_input = Variable.get("vendas_dir_input")
    caminho = f"{dir_input}/vendas_{ds}.csv"
    resultado = vendas_helper.extrair_vendas(caminho)
    print(f"Arquivo lido: {resultado['caminho']} — {resultado['linhas']} linhas")
    return resultado
```

Pontos de leitura:

- `**context` recebe o **contexto da execução**: informações que o Airflow injeta, como `ds` (data lógica, Tema 04). Só declare se for usar — as tasks da cotação não declaram, porque não precisam.
- `Variable.get("vendas_dir_input")` lê a configuração do banco de metadados **na hora em que a task roda**, não na leitura do arquivo. Trocar a Variable na interface muda o comportamento sem tocar no código.
- A task em si é fina: monta o caminho, chama o helper e registra log com `print` (que vai para o log da task na interface).
- O `return resultado` entrega um dicionário pequeno (`caminho` e `linhas`) para a próxima etapa — é o XCom do Passo 5.

#### Passo 4 — Ligar as dependências com `>>`

```python
t_aguardar = FileSensor(...)
t_extrair = extrair_vendas()
t_transformar = transformar_vendas()
t_carregar = carregar_resumo(t_extrair)

t_aguardar >> t_extrair >> t_transformar >> t_carregar
```

Chamar `extrair_vendas()` dentro da DAG cria a task e devolve uma referência (`t_extrair`). A linha com `>>` desenha a ordem: sensor → extrair → transformar → carregar. Sem essa linha, as tasks rodariam em paralelo, sem garantia de ordem — e a transformação tentaria ler um arquivo que talvez nem chegou.

Repare que `carregar_resumo(t_extrair)` recebe a referência da extração como argumento: além de criar dependência, isso passa o **retorno** da extração para dentro da carga.

#### Passo 5 — Entender o XCom (passagem de dados entre tasks)

**XCom** (*cross-communication*) é o mecanismo de passar valores pequenos entre tasks. No TaskFlow, ele é implícito: o que uma task retorna pode ser recebido como argumento por outra.

```python
@task
def carregar_resumo(metadados, **context):
    ...
    print(f"Total de linhas processadas: {metadados['linhas']}")
```

Regra prática que o projeto segue: **XCom carrega metadados, não dados**. O DataFrame de vendas não viaja entre tasks; viajam o caminho do arquivo e a contagem de linhas. Os dados em si ficam em arquivos (`data/`, `data/temp/`, `data/output/`), e cada task relê o que precisa. XCom é guardado no banco de metadados — enfiar um DataFrame inteiro nele incha o banco e quebra a execução.

> Detalhe de leitura: na implementação atual, `transformar_vendas` não recebe o retorno da extração — ela remonta os caminhos a partir de `ds` e das Variables. E `carregar_resumo` recebe os metadados, mas usa só a contagem para log; os caminhos ela também remonta. A spec previa passar caminhos via XCom entre todas as etapas; o código simplificou recalculando os caminhos, que são determinísticos a partir da data. Funciona, mas vale notar a diferença ao comparar spec × código (Tema 08).

#### Passo 6 — Comparar com a DAG de cotação

A `pipeline_cotacao` mostra a forma mínima:

```python
@task()
def buscar_e_salvar_cotacao():
    cotacao = cotacao_helper.buscar_cotacao(URL_API)
    cotacao_helper.salvar_json_bruto(cotacao, PASTA_RAW)

@task()
def consolidar():
    cotacao_helper.consolidar_historico(PASTA_RAW, CAMINHO_CONSOLIDADO)

buscar_e_salvar_cotacao() >> consolidar()
```

Diferenças para a de vendas: sem sensor, sem `**context`, caminhos como constantes no topo do arquivo (`PASTA_RAW`, `CAMINHO_CONSOLIDADO`) em vez de Variables, e `schedule=None`. As duas formas convivem no mesmo projeto — constantes são simples, Variables permitem mudar sem deploy. Para estudo, repare no contraste e pense em qual você usaria num projeto novo.

### Código

Esqueleto comentado reunindo as peças do tema:

```python
from datetime import datetime, timedelta

from airflow.decorators import dag, task
from airflow.models import Variable

ARGS_PADRAO = {
    "retries": 1,
    "retry_delay": timedelta(minutes=1),
    "on_failure_callback": notificar_falha,   # importado de helpers.callbacks
}


@dag(
    dag_id="minha_dag",
    start_date=datetime(2025, 1, 14),
    schedule="0 7 * * *",
    catchup=False,
    tags=["exemplo"],
    default_args=ARGS_PADRAO,
)
def minha_dag():

    @task
    def primeira(**context):
        ds = context["ds"]                          # data lógica da execução
        pasta = Variable.get("vendas_dir_input")    # configuração em tempo de execução
        return {"caminho": f"{pasta}/vendas_{ds}.csv", "linhas": 80}

    @task
    def segunda(metadados):                          # recebe o retorno da primeira (XCom)
        print(f"Processando {metadados['caminho']}")

    segunda(primeira())                              # dependência + passagem de valor


minha_dag()
```

### Resultado esperado

Você consegue abrir qualquer uma das duas DAGs e explicar cada linha: onde a DAG é declarada, o que cada task faz, como a ordem é definida e o que viaja entre as tasks.

### Erros comuns

- **Chamar a função da task esperando execução imediata:** dentro do corpo da DAG, chamar a task só a registra no grafo. A execução acontece depois, no worker, quando o DAG run roda.
- **Passar DataFrame ou arquivo inteiro via XCom:** XCom é para metadados pequenos (caminhos, contagens, datas). Dados grandes vão para arquivo/banco e a próxima task lê de lá.
- **Ler `Variable.get` fora da task** (no topo do arquivo): isso roda toda vez que o DAG processor relê o arquivo, batendo no banco sem necessidade e podendo quebrar a leitura da DAG. Leia dentro da task.
- **Esquecer o `>>`:** sem dependência explícita (ou passagem de argumento), as tasks são independentes e podem rodar em qualquer ordem/paralelo.
- **Nome de task repetido na mesma DAG:** cada task precisa de um `task_id` único; no TaskFlow, o nome da função vira o `task_id`.

> **Conferido no curso:** o foco é TaskFlow (`@dag`/`@task`) com funções Python auxiliares; operadores clássicos (Bash/Python/SQL) não são mostrados em código, e outros sensors (`S3KeySensor`, `HttpSensor`, `SqlSensor`, `HivePartitionSensor`, `ExternalTaskSensor`, `FilesystemSensor`) aparecem só como lista de próximos passos. *Trigger rules* não são cobertas. O XCom é implícito no TaskFlow (o retorno vira argumento da próxima task), com a orientação de não passar DataFrame/objeto grande — prefira o caminho do arquivo; limite numérico não é citado.

### Checklist

- [ ] Sei explicar `@dag`, `@task` e `default_args` com exemplos do projeto
- [ ] Entendi que chamar a task registra no grafo, não executa
- [ ] Sei ligar dependências com `>>` e com passagem de argumento
- [ ] Sei o que é XCom e por que só metadados viajam por ele aqui
- [ ] Sei onde `Variable.get` deve ser chamado (dentro da task)

---

## Tema 04 · Agendamento: cron, `start_date`, `catchup` e data lógica (`ds`)

### Objetivo

Ler uma expressão cron, entender como `start_date`, `schedule` e `catchup` interagem e — o conceito que mais confunde quem começa — diferenciar a **data lógica** da execução (`ds`) do relógio da máquina.

### Antes de começar

- Tema 03 lido (anatomia da DAG).
- Saber que o scheduler é quem cria os DAG runs conforme o agendamento.

### Conceito central: cada execução pertence a uma data lógica

Quando uma DAG diária roda, aquela execução representa **um dia de dados**. Essa data é a **data lógica** (antigamente chamada de *execution date*), disponível no contexto como `ds` no formato `AAAA-MM-DD`.

O pipeline de vendas usa o `ds` para montar o nome do arquivo: `vendas_{ds}.csv`. Isso amarra a execução ao dado certo: se você reprocessar manualmente a execução de ontem, ela procura o arquivo de ontem — não o de hoje. É o que torna o pipeline **reprocessável** sem gambiarra.

Não confunda:

| Conceito | O que é |
|---|---|
| `ds` / data lógica | O dia de dados que aquela execução representa |
| Horário real da execução | Quando o worker de fato rodou a task (pode ser depois, num retry ou reprocessamento) |
| `datetime.now()` no código | O relógio da máquina no momento da execução — **não** é a data lógica |

### Passo a passo

#### Passo 1 — Ler a expressão cron do pipeline de vendas

```python
schedule="0 7 * * *"
```

Cron tem 5 campos: **minuto, hora, dia do mês, mês, dia da semana**. `*` significa "todos".

| Campo | Valor | Leitura |
|---|---|---|
| Minuto | `0` | No minuto zero |
| Hora | `7` | Às 7h |
| Dia do mês | `*` | Todo dia |
| Mês | `*` | Todo mês |
| Dia da semana | `*` | Qualquer dia da semana |

Resultado: **todo dia às 7h00**, no fuso horário configurado no Airflow.

Outros exemplos para treinar a leitura:

| Cron | Significado |
|---|---|
| `0 5 * * *` | Todo dia às 5h (era o horário da spec de vendas) |
| `0 9 * * *` | Todo dia às 9h (era o horário da spec de cotação) |
| `30 6 * * 1-5` | 6h30, de segunda a sexta |
| `*/15 * * * *` | A cada 15 minutos |
| `0 0 1 * *` | Meia-noite do dia 1º de cada mês |

#### Passo 2 — Entender `schedule=None` (execução manual)

A DAG de cotação usa `schedule=None`: o scheduler nunca a dispara sozinho. Ela só roda quando alguém clica em *Trigger DAG* na interface (ou via CLI). É útil para pipelines em construção, sob demanda ou enquanto o agendamento não foi decidido.

> Divergência spec × código: a spec da cotação previa `0 9 * * *` (diário às 9h) e a de vendas `0 5 * * *` (diário às 5h, para o sensor esperar o arquivo entre 5h e 8h). No código, vendas ficou `0 7 * * *` e cotação ficou manual. Ao estudar, trate o **código como verdade do comportamento** e a spec como registro da intenção original (Tema 08).

#### Passo 3 — Entender `start_date` e `catchup`

```python
start_date=datetime(2025, 1, 14),
catchup=False,
```

- `start_date` é a data a partir da qual a DAG existe para o scheduler.
- Com `catchup=True` (padrão do Airflow), ao ativar uma DAG com `start_date` no passado, o scheduler criaria **todas as execuções atrasadas** desde então — para uma DAG diária com início em janeiro, seriam centenas de runs de uma vez.
- Com `catchup=False`, como nas duas DAGs do projeto, só a execução mais recente é criada. É a escolha certa para pipelines que processam "o arquivo de hoje", sem necessidade de reconstruir o passado.

Regra prática: ligue `catchup` só quando cada execução passada realmente precisa ser processada (backfill planejado) — e mesmo assim, com cuidado com volume e com a fonte de dados.

#### Passo 4 — Ver o `ds` trabalhando no pipeline de vendas

O nome do arquivo é montado com o `ds` em três lugares coerentes entre si:

```python
# No sensor, com template Jinja:
filepath="{{ var.value.vendas_dir_input }}/vendas_{{ ds }}.csv"

# Nas tasks, a partir do contexto:
ds = context["ds"]
caminho = f"{dir_input}/vendas_{ds}.csv"
```

O `{{ ds }}` e o `{{ var.value... }}` são **templates Jinja**: o Airflow substitui pelos valores da execução antes de rodar a task. É assim que um operador clássico (como o `FileSensor`) recebe valores dinâmicos sem você escrever Python dentro dele.

Consequência para o seu teste: ao disparar a DAG manualmente, confira qual é o `ds` daquele run e garanta que existe um `vendas_<ds>.csv` correspondente em `data/`. Se o `ds` for hoje e o gerador criou o arquivo de hoje, o sensor encontra na primeira verificação. Se você disparar um run com data lógica antiga sem o arquivo daquela data, o sensor vai esperar até o timeout — comportamento correto, só não é o que você queria no teste.

#### Passo 5 — Reconhecer onde o projeto usa o relógio em vez do `ds`

Na cotação, os helpers usam `datetime.now()`:

```python
data_str = datetime.now().strftime("%Y-%m-%d")          # nome do JSON bruto
hoje = datetime.now().date()                            # janela de 7 dias do consolidado
```

Isso significa: a cotação sempre grava e consolida em relação a **hoje no relógio**, ignorando a data lógica do run. Para execução manual no mesmo dia, funciona. Mas reprocessar um run antigo **não** reconstrói o passado — ele sobrescreve o JSON de hoje e recalcula a janela a partir de hoje. Compare com vendas, onde o `ds` torna cada execução fiel ao seu dia. Essa diferença é uma das lições mais valiosas do projeto.

#### Passo 6 — Ativar e disparar na interface

1. Na lista de DAGs, ative o interruptor da `pipeline_vendas` (ela nasce pausada).
2. Para testar sem esperar as 7h, use *Trigger DAG* e observe o `ds` do run criado.
3. Na `pipeline_cotacao`, o disparo é sempre manual, já que `schedule=None`.

**Resultado esperado:** você sabe prever qual arquivo cada run vai procurar antes de disparar, só olhando o `ds`.

### Código

```python
# Vendas: diária às 7h, sem recuperar o passado
@dag(
    dag_id="pipeline_vendas",
    start_date=datetime(2025, 1, 14),
    schedule="0 7 * * *",
    catchup=False,
    tags=["vendas"],
    default_args=ARGS_PADRAO,
)

# Cotação: somente manual
@dag(
    dag_id="pipeline_cotacao",
    start_date=datetime(2025, 1, 14),
    schedule=None,
    catchup=False,
    tags=["cotacao", "financeiro"],
    default_args=ARGS_PADRAO,
)
```

### Resultado esperado

Você lê qualquer cron simples, sabe o efeito de `catchup=False`, diferencia `ds` de `datetime.now()` e entende por que o nome do arquivo de vendas é montado com a data lógica.

### Erros comuns

- **Confundir data lógica com "hoje":** num reprocessamento, o `ds` é a data do run, não a de hoje. Arquivo procurado é o do `ds`.
- **Ativar DAG antiga com `catchup=True` sem perceber:** o scheduler dispara todas as execuções atrasadas de uma vez e pode sobrecarregar fonte e workers.
- **Achar que `schedule=None` é erro:** é uma escolha válida — a DAG só roda manualmente.
- **Esquecer o fuso horário:** o cron é interpretado no fuso configurado no Airflow. "7h" no código pode não ser 7h no seu relógio se o ambiente estiver em UTC. Confira a configuração do ambiente antes de estranhar o horário do run.
- **Usar `datetime.now()` para nomear saída de pipeline diário:** quebra o reprocessamento fiel ao dia, como acontece na cotação. Prefira o `ds`.

> **Conferido no curso:** os agendamentos mostrados são `@daily` (meia-noite), cron `0 7 * * *`, `schedule=None` para execução manual e `catchup=False`. Configuração de fuso horário, `@hourly` e timetables personalizados não são cobertos — o projeto usa só cron e `None`.

### Checklist

- [ ] Leio `0 7 * * *` e outros crons simples sem consultar tabela
- [ ] Sei a diferença entre `schedule` cron e `schedule=None`
- [ ] Sei o que `catchup=False` evita
- [ ] Diferencio `ds`, horário real de execução e `datetime.now()`
- [ ] Sei prever o nome do arquivo que um run de vendas vai procurar

---

## Tema 05 · Pipeline de vendas: sensor, validação, transformação e carga

### Objetivo

Acompanhar o pipeline de vendas de ponta a ponta: esperar o CSV chegar, validar a estrutura, agrupar por categoria com pandas e entregar o resumo final — sabendo testar cada etapa e interpretar cada falha.

### Antes de começar

- Ambiente de pé, Variables e Connection criadas (Tema 02).
- Dados de teste gerados com `python3 scripts/gerar_dados.py`.
- Temas 03 e 04 lidos (TaskFlow, `ds`, cron).

### Conceito central: ETL em quatro atos

O pipeline é um **ETL** clássico (extrair, transformar, carregar) com um ato zero de espera:

```
[FileSensor: aguardar arquivo] → [Extrair: ler e validar] → [Transformar: agrupar] → [Carregar: entregar]
```

Cada ato é uma task separada para que a falha de um não esconda onde o problema está — e para que o retry repita só a etapa que falhou, não o pipeline inteiro.

### Passo a passo

#### Passo 1 — Ato zero: o `FileSensor` espera o arquivo

```python
t_aguardar = FileSensor(
    task_id="aguardar_arquivo_vendas",
    fs_conn_id="fs_default",
    filepath="{{ var.value.vendas_dir_input }}/vendas_{{ ds }}.csv",
    timeout=3 * 3600,      # espera no máximo 3 horas
    poke_interval=60,      # verifica a cada 60 segundos
)
```

- `fs_conn_id` aponta para a Connection de filesystem criada no Tema 02.
- `filepath` usa templates Jinja: a Variable do diretório + a data lógica do run.
- `poke_interval=60`: a cada minuto o sensor verifica se o arquivo apareceu. Se já existir na primeira verificação, ele passa imediatamente — arquivo que chega cedo não atrasa o pipeline.
- `timeout=3 * 3600`: se em 3 horas o arquivo não aparecer, a task **falha** (e o callback avisa, Tema 07). Sensor sem timeout esperaria para sempre, escondendo o problema.

Isso responde diretamente ao pedido do e-mail de contexto: o arquivo chega entre 5h e 7h30, sem horário fixo — então o pipeline espera por ele em vez de tentar ler num horário chutado.

#### Passo 2 — Extrair: ler o CSV e validar a estrutura

A task chama `helpers.vendas.extrair_vendas(caminho)`, que faz três verificações, nesta ordem:

```python
COLUNAS_ESPERADAS = ["data", "pedido_id", "produto", "categoria", "quantidade", "valor_unitario"]

def extrair_vendas(caminho_arquivo):
    if not os.path.exists(caminho_arquivo):
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_arquivo}")

    df = pd.read_csv(caminho_arquivo)

    if df.empty:
        raise ValueError(f"Arquivo vazio: {caminho_arquivo}")

    colunas_faltando = set(COLUNAS_ESPERADAS) - set(df.columns)
    if colunas_faltando:
        raise ValueError(f"Colunas faltando no arquivo: {colunas_faltando}")

    return {"caminho": caminho_arquivo, "linhas": len(df)}
```

Lições deste trecho:

- **Validar cedo e falhar alto:** arquivo vazio ou sem coluna obrigatória derruba a task com mensagem específica, em vez de gerar um resumo errado em silêncio. Era exatamente o medo do time comercial: arquivo corrompido passando despercebido.
- A validação é de **estrutura** (existência, linhas, colunas). Tipos e domínios (quantidade negativa, valor em texto) não são validados nesta versão — limitação conhecida e registrada.
- O retorno é só metadado (caminho + contagem), conforme a regra do XCom do Tema 03.

O CSV de entrada esperado tem este formato:

```csv
data,pedido_id,produto,categoria,quantidade,valor_unitario
2026-11-08,P001,Caderno,Papelaria,2,10.00
2026-11-08,P002,Caneta,Papelaria,1,5.00
```

#### Passo 3 — Transformar: agrupar por categoria

`helpers.vendas.transformar_vendas(entrada, saida)` lê o CSV de novo e calcula o resumo:

```python
df["valor_total"] = df["quantidade"] * df["valor_unitario"]

resumo = (
    df.groupby("categoria")
    .agg(
        total_pedidos=("pedido_id", "count"),
        valor_total_brl=("valor_total", "sum"),
    )
    .reset_index()
)

resumo["ticket_medio_brl"] = (resumo["valor_total_brl"] / resumo["total_pedidos"]).round(2)
resumo["valor_total_brl"] = resumo["valor_total_brl"].round(2)
```

- `valor_total` por linha = quantidade × valor unitário.
- `groupby("categoria")` com agregações nomeadas: `total_pedidos` conta linhas de `pedido_id` e `valor_total_brl` soma os valores.
- `ticket_medio_brl` = valor total ÷ total de pedidos, arredondado em 2 casas.
- O resultado vai para a pasta temporária (`vendas_dir_temp`) como `resumo_categoria_<ds>.csv`, criando a pasta se não existir (`mkdir(parents=True, exist_ok=True)`).

> **Cuidado semântico:** `total_pedidos` usa `count`, não contagem de pedidos distintos (`nunique`). Se um mesmo pedido tiver várias linhas (vários produtos), ele conta várias vezes — e o "ticket médio" vira ticket médio **por linha**, não por pedido. Com os dados fictícios do gerador (um `pedido_id` por linha), os dois coincidem; com dados reais, a diferença importa. A spec deixou a validação de duplicidade fora do escopo desta versão.

Saída ilustrativa para o exemplo de entrada acima:

```csv
categoria,total_pedidos,valor_total_brl,ticket_medio_brl
Papelaria,2,25.0,12.5
```

#### Passo 4 — Carregar: entregar o resumo final

```python
def carregar_resumo(caminho_transformado, caminho_final):
    Path(caminho_final).parent.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(caminho_transformado)
    df.to_csv(caminho_final, index=False)
    return caminho_final
```

A carga lê o CSV intermediário e grava o mesmo conteúdo em `vendas_dir_output/resumo_categoria_<ds>.csv`. Repare: apesar de a docstring falar em "mover", o código **copia** — o intermediário continua existindo na pasta temp. Isso é até útil para depurar (dá para comparar temp × output), mas não confunda com movimentação de verdade.

Reprocessar o mesmo dia **sobrescreve** a saída daquela data — comportamento previsto na spec e seguro porque o nome do arquivo carrega o `ds`: reprocessar ontem não apaga o resumo de hoje.

#### Passo 5 — Rodar o teste completo

1. Gere os dados: `python3 scripts/gerar_dados.py` (cria `data/vendas_<hoje>.csv` e dos 2 dias anteriores, 80 linhas cada).
2. Confira que `vendas_dir_input` aponta para `/opt/airflow/data` — é lá que o gerador grava e é o que o volume monta no contêiner.
3. Na interface, ative a `pipeline_vendas` e dispare um run manual.
4. Acompanhe as 4 tasks ficando verdes em ordem: sensor → extrair → transformar → carregar.
5. Confira o resultado em `data/output/resumo_categoria_<ds>.csv` e os logs de cada task (arquivo lido, linhas, caminho do resumo).

**Resultado esperado:** resumo com uma linha por categoria (Eletrônicos, Casa e Decoração, Vestuário, Esporte e Lazer, Beleza), valores somando o total do CSV de entrada.

#### Passo 6 — Testar as falhas de propósito

Aprende-se mais quebrando com intenção do que só vendo o caminho feliz:

| Teste | Como fazer | Comportamento esperado |
|---|---|---|
| Arquivo ausente | Dispare um run com `ds` sem CSV correspondente | Sensor aguarda verificando a cada 60s até o timeout de 3h |
| Coluna faltando | Renomeie uma coluna do CSV de teste | `extrair_vendas` falha com "Colunas faltando no arquivo: {...}" |
| Arquivo vazio | Deixe só o cabeçalho | `extrair_vendas` falha com "Arquivo vazio" |
| Reprocessamento | Dispare o mesmo `ds` de novo | Saída daquela data é sobrescrita, sem duplicar linhas |

Para o teste do sensor não prender você por 3 horas, observe alguns pokes no log e limpe/cancele o run — o ponto é ver o comportamento de espera, não esperar o timeout inteiro.

### Código

A DAG completa, como está no projeto:

```python
"""DAG de processamento diário de vendas da Vende+."""

from datetime import datetime, timedelta

import helpers.vendas as vendas_helper
from airflow.decorators import dag, task
from airflow.models import Variable
from airflow.sensors.filesystem import FileSensor

from helpers.callbacks import notificar_falha


ARGS_PADRAO = {
    "retries": 1,
    "retry_delay": timedelta(minutes=1),
    "on_failure_callback": notificar_falha,
}


@dag(
    dag_id="pipeline_vendas",
    start_date=datetime(2025, 1, 14),
    schedule="0 7 * * *",
    catchup=False,
    tags=["vendas"],
    default_args=ARGS_PADRAO,
)
def pipeline_vendas():
    @task
    def extrair_vendas(**context):
        ds = context["ds"]
        dir_input = Variable.get("vendas_dir_input")
        caminho = f"{dir_input}/vendas_{ds}.csv"
        resultado = vendas_helper.extrair_vendas(caminho)
        print(f"Arquivo lido: {resultado['caminho']} — {resultado['linhas']} linhas")
        return resultado

    @task
    def transformar_vendas(**context):
        ds = context["ds"]
        dir_input = Variable.get("vendas_dir_input")
        dir_temp = Variable.get("vendas_dir_temp")
        caminho_entrada = f"{dir_input}/vendas_{ds}.csv"
        caminho_saida = f"{dir_temp}/resumo_categoria_{ds}.csv"
        vendas_helper.transformar_vendas(caminho_entrada, caminho_saida)
        print(f"Resumo intermediário salvo em: {caminho_saida}")

    @task
    def carregar_resumo(metadados, **context):
        ds = context["ds"]
        dir_temp = Variable.get("vendas_dir_temp")
        dir_output = Variable.get("vendas_dir_output")
        caminho_transformado = f"{dir_temp}/resumo_categoria_{ds}.csv"
        caminho_final = f"{dir_output}/resumo_categoria_{ds}.csv"
        vendas_helper.carregar_resumo(caminho_transformado, caminho_final)
        print(f"Resumo final disponível em: {caminho_final}")
        print(f"Total de linhas processadas: {metadados['linhas']}")

    t_aguardar = FileSensor(
        task_id="aguardar_arquivo_vendas",
        fs_conn_id="fs_default",
        filepath="{{ var.value.vendas_dir_input }}/vendas_{{ ds }}.csv",
        timeout=3 * 3600,
        poke_interval=60,
    )

    t_extrair = extrair_vendas()
    t_transformar = transformar_vendas()
    t_carregar = carregar_resumo(t_extrair)

    t_aguardar >> t_extrair >> t_transformar >> t_carregar


pipeline_vendas()
```

### Resultado esperado

Run completo verde, resumo por categoria em `data/output/`, e você sabendo explicar o papel de cada uma das 4 tasks e o que acontece em cada cenário de falha da tabela do Passo 6.

### Erros comuns

- **Sensor esperando para sempre (na prática, até o timeout):** nome do arquivo não bate com o `ds` do run, ou `vendas_dir_input` aponta para outra pasta. Confira o caminho exato no log do sensor — ele mostra o que está procurando.
- **Confundir caminho do host com caminho do contêiner:** a Variable guarda `/opt/airflow/data/...`; no seu computador, o mesmo arquivo está em `vende-mais-airflow/data/...`. São o mesmo arquivo via volume, com nomes diferentes de cada lado.
- **Gerador gravou em `data/`, mas a Variable aponta para `data/input/`:** a spec fala em `data/input/`, porém `gerar_dados.py` grava direto em `data/` e o valor proposto para `vendas_dir_input` é `/opt/airflow/data`. Alinhe os dois lados antes de culpar o sensor.
- **"Colunas faltando" com CSV aparentemente certo:** separador diferente de vírgula, cabeçalho com espaços/acentos ou encoding quebrado fazem o pandas ler colunas com nomes diferentes dos esperados.
- **Achar que ticket médio está errado:** lembre que `total_pedidos` conta linhas. Com pedido de vários itens, o ticket é por linha.

### Checklist

- [ ] Expliquei o papel do `FileSensor`, do `poke_interval` e do `timeout`
- [ ] Rodei o pipeline completo com dados gerados e conferi o resumo
- [ ] Testei pelo menos uma falha (coluna faltando ou arquivo vazio) e li a mensagem
- [ ] Sei a diferença entre pasta temp e output, e que a carga copia (não move)
- [ ] Entendi a ressalva do `count` × pedidos distintos no ticket médio

---

## Tema 06 · Pipeline de cotação USD-BRL: API, JSON bruto e histórico de 7 dias

### Objetivo

Acompanhar o pipeline de cotação: buscar o câmbio numa API pública, guardar a resposta bruta para auditoria e consolidar os últimos 7 dias num CSV para a área Financeira.

### Antes de começar

- Ambiente de pé (Tema 02) e conexão com a internet a partir do contêiner (a API é externa).
- Temas 03 e 04 lidos — em especial a diferença entre `ds` e relógio, que aqui aparece na prática.

### Conceito central: guardar o bruto antes de transformar

O pipeline tem duas tasks:

```
[buscar_e_salvar_cotacao] → [consolidar]
```

A primeira busca e salva o JSON **do jeito que a API respondeu** (camada *raw*). A segunda lê os JSONs recentes e monta o CSV consolidado. Guardar o bruto é o que permite auditar ("o que a API disse naquele dia?") e reprocessar a consolidação sem chamar a API de novo — se a regra do consolidado mudar, os JSONs antigos continuam lá.

### Passo a passo

#### Passo 1 — Buscar a cotação com timeout e validação

```python
URL_API = "https://economia.awesomeapi.com.br/last/USD-BRL"

def buscar_cotacao(url):
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    dados = response.json()

    if "USDBRL" not in dados:
        raise ValueError("Resposta da API não contém o campo USDBRL")

    cotacao = dados["USDBRL"]
    campos_obrigatorios = ["bid", "ask", "high", "low", "create_date"]

    for campo in campos_obrigatorios:
        if campo not in cotacao:
            raise ValueError(f"Campo obrigatório ausente na resposta: {campo}")

    return cotacao
```

Lições deste trecho:

- **`timeout=30` sempre:** chamada HTTP sem timeout pode travar a task indefinidamente. Com timeout, a falha aparece, o retry tenta de novo e, persistindo, o alerta dispara.
- **`raise_for_status()`:** transforma erro HTTP (404, 500...) em exceção, em vez de seguir com uma resposta de erro como se fosse dado.
- **Validar o contrato da resposta:** conferir a chave `USDBRL` e os campos obrigatórios antes de salvar. Se a API mudar o formato, a task falha com mensagem clara em vez de gravar lixo silenciosamente.
- A API não exige autenticação no plano básico, conforme a spec — por isso não há chave no código. Se um dia houver, ela deve ir para Connection/Variable ou variável de ambiente, **nunca** escrita no código versionado.

Resposta típica da API (o JSON que fica salvo no raw):

```json
{
  "code": "USD",
  "codein": "BRL",
  "name": "Dólar Americano/Real Brasileiro",
  "high": "5.0943",
  "low": "5.0321",
  "varBid": "-0.0196",
  "pctChange": "-0.38799",
  "bid": "5.0321",
  "ask": "5.0421",
  "timestamp": "1780089054",
  "create_date": "2026-05-29 18:10:54"
}
```

Repare que os números vêm como **texto** (`"5.0321"`) — a conversão para `float` acontece na consolidação.

#### Passo 2 — Salvar o JSON bruto com a data no nome

```python
PASTA_RAW = "/opt/airflow/data/cotacao/raw"

def salvar_json_bruto(cotacao, pasta_destino):
    Path(pasta_destino).mkdir(parents=True, exist_ok=True)
    data_str = datetime.now().strftime("%Y-%m-%d")
    caminho = Path(pasta_destino) / f"cotacao_{data_str}.json"
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(cotacao, f, ensure_ascii=False, indent=2)
    return str(caminho)
```

- Um arquivo por dia: `data/cotacao/raw/cotacao_<data>.json`.
- Rodar de novo no mesmo dia **sobrescreve** o JSON daquele dia com a cotação mais recente — comportamento previsto na spec (reprocessamento no mesmo dia).
- A data do nome vem do **relógio** (`datetime.now()`), não do `ds`. Consequências discutidas no Tema 04: reprocessar run antigo não reconstrói o passado.

#### Passo 3 — Consolidar os últimos 7 dias

```python
CAMINHO_CONSOLIDADO = "/opt/airflow/data/cotacao/consolidated/historico_7dias.csv"

def consolidar_historico(pasta_raw, caminho_consolidado):
    hoje = datetime.now().date()
    datas_validas = {
        (hoje - timedelta(days=i)).strftime("%Y-%m-%d") for i in range(7)
    }

    registros = []
    for arquivo in sorted(Path(pasta_raw).glob("cotacao_*.json")):
        data_arquivo = arquivo.stem.replace("cotacao_", "")
        if data_arquivo not in datas_validas:
            continue
        with open(arquivo, "r", encoding="utf-8") as f:
            dados = json.load(f)
        registros.append({
            "data": data_arquivo,
            "abertura": float(dados.get("bid", 0)),
            "maxima": float(dados.get("high", 0)),
            "minima": float(dados.get("low", 0)),
            "fechamento": float(dados.get("ask", 0)),
        })

    df = pd.DataFrame(registros).sort_values("data")
    Path(caminho_consolidado).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(caminho_consolidado, index=False)
    return caminho_consolidado
```

Como ler este código:

1. Monta o conjunto das **7 datas válidas**: hoje e os 6 dias anteriores, pelo relógio.
2. Varre a pasta raw pegando só os JSONs cuja data (extraída do nome do arquivo) está na janela. Arquivos mais antigos continuam na pasta — só saem do consolidado.
3. Converte os campos de texto para `float` e monta uma linha por dia.
4. Ordena por data e sobrescreve `historico_7dias.csv`.

Saída típica:

```csv
data,abertura,maxima,minima,fechamento
2026-05-24,5.0203,5.0275,5.0139,5.0233
2026-05-25,5.0203,5.0275,5.0139,5.0233
2026-05-30,5.0321,5.0943,5.0321,5.0421
```

> **Cuidado semântico importante:** o código chama `bid` de "abertura" e `ask` de "fechamento", mas `bid`/`ask` são os preços de **compra e venda** no momento da consulta — não são abertura e fechamento do dia. Ou seja, o CSV **não é uma série OHLC** (abertura/máxima/mínima/fechamento) de verdade; `maxima`/`minima` (`high`/`low`) são do dia, mas "abertura"/"fechamento" são fotografia do instante da coleta. Quem consumir o arquivo precisa saber disso antes de calcular variação diária em cima dele.

Outras observações de leitura:

- **Janela de 7 dias ≠ 7 registros:** se faltarem coletas (fim de semana sem rodar, API fora do ar), o consolidado terá menos linhas — como no exemplo acima, com 3 linhas. A spec aceita consolidar com os dias disponíveis, sem falhar.
- **Primeira execução:** sem histórico, o consolidado nasce só com o dia atual.
- Se a pasta raw estiver vazia ou sem nenhum arquivo na janela, `registros` fica vazio e o `sort_values("data")` pode falhar por não existir a coluna — caso de borda não tratado nesta versão.

#### Passo 4 — Rodar manualmente e conferir

1. Na interface, ative a `pipeline_cotacao` e dispare com *Trigger DAG* (não há agendamento).
2. Confira o JSON criado em `data/cotacao/raw/cotacao_<hoje>.json`.
3. Confira o `data/cotacao/consolidated/historico_7dias.csv` com a linha de hoje.
4. Dispare de novo no mesmo dia e observe: o JSON e o consolidado são sobrescritos, sem duplicar a linha do dia.

**Resultado esperado:** as duas tasks verdes, JSON bruto salvo e consolidado atualizado com os dias disponíveis na janela.

### Código

A DAG completa, como está no projeto:

```python
"""DAG de cotação USD-BRL — busca diária via AwesomeAPI e consolida histórico de 7 dias."""

from datetime import datetime, timedelta

from airflow.decorators import dag, task

import helpers.cotacao as cotacao_helper
from helpers.callbacks import notificar_falha

URL_API = "https://economia.awesomeapi.com.br/last/USD-BRL"
PASTA_RAW = "/opt/airflow/data/cotacao/raw"
CAMINHO_CONSOLIDADO = "/opt/airflow/data/cotacao/consolidated/historico_7dias.csv"


ARGS_PADRAO = {
    "retries": 1,
    "retry_delay": timedelta(minutes=1),
    "on_failure_callback": notificar_falha,
}


@dag(
    dag_id="pipeline_cotacao",
    description="Busca cotação USD-BRL e consolida histórico dos últimos 7 dias",
    start_date=datetime(2025, 1, 14),
    schedule=None,
    catchup=False,
    default_args=ARGS_PADRAO,
    tags=["cotacao", "financeiro"],
)
def pipeline_cotacao():

    @task()
    def buscar_e_salvar_cotacao():
        """Busca cotação na API e salva o JSON bruto na pasta raw."""
        cotacao = cotacao_helper.buscar_cotacao(URL_API)
        cotacao_helper.salvar_json_bruto(cotacao, PASTA_RAW)

    @task()
    def consolidar():
        """Lê os JSONs dos últimos 7 dias e gera o CSV consolidado."""
        cotacao_helper.consolidar_historico(PASTA_RAW, CAMINHO_CONSOLIDADO)

    buscar_e_salvar_cotacao() >> consolidar()


pipeline_cotacao()
```

> Divergência spec × código: a spec desenhava **três** tasks (buscar, salvar, consolidar) com passagem via XCom e agendamento diário às 9h. A implementação juntou buscar+salvar numa task só — razoável, porque são dois passos inseparáveis e o JSON intermediário não precisava viajar via XCom — e deixou o disparo manual.

### Resultado esperado

Você sabe explicar por que o JSON bruto é guardado, como a janela de 7 dias é montada, por que o consolidado pode ter menos de 7 linhas e qual é a ressalva semântica de `bid`/`ask` virando "abertura"/"fechamento".

### Erros comuns

- **API fora do ar ou sem internet no contêiner:** a task falha no `requests.get` (timeout ou erro de conexão), tenta o retry após 1 minuto e, persistindo, dispara o callback de falha.
- **Esperar agendamento automático:** `schedule=None` — se ninguém disparar, não há coleta nova e o consolidado envelhece. Para virar diário de verdade, seria trocar para o cron da spec (`0 9 * * *`).
- **Interpretar "abertura/fechamento" ao pé da letra:** são `bid`/`ask` do instante da coleta. Não use para cálculo de variação abertura→fechamento sem entender essa limitação.
- **Estranhar menos de 7 linhas:** a janela é de datas, não de registros. Dias sem coleta simplesmente não aparecem.
- **Reprocessar run antigo esperando reconstruir o passado:** como as datas vêm do relógio, o reprocessamento sobrescreve o dia de hoje.

### Checklist

- [ ] Disparei a DAG manualmente e conferi JSON bruto e consolidado
- [ ] Sei por que guardar o dado bruto antes de transformar
- [ ] Entendi timeout, `raise_for_status` e validação de campos na chamada HTTP
- [ ] Sei explicar a janela de 7 dias e por que pode haver menos linhas
- [ ] Sei a ressalva semântica de `bid`/`ask` no consolidado

---

## Tema 07 · Falhas: retries, callbacks e alerta por e-mail

### Objetivo

Entender como o projeto trata falhas em três camadas — validação que falha alto, retry automático e callback que avisa por e-mail — e saber onde olhar quando algo quebra.

### Antes de começar

- Temas 03 e 05 lidos (`default_args`, cenários de falha do pipeline de vendas).
- Variable `email_alertas` criada (Tema 02), mesmo que seja só para observar o comportamento.

### Conceito central: falhar é normal; falhar em silêncio é o problema

Pipeline em produção **vai** falhar: arquivo que não chega, API fora do ar, CSV corrompido. O desenho do projeto trata isso em camadas:

1. **Detectar:** validações levantam exceção com mensagem específica (arquivo vazio, coluna faltando, campo da API ausente) e o sensor falha por timeout.
2. **Tentar de novo:** `retries=1` com `retry_delay` de 1 minuto cobre falhas transitórias (rede piscou, disco ocupado).
3. **Avisar:** esgotadas as tentativas, o `on_failure_callback` envia e-mail com DAG, task, data e erro.

### Passo a passo

#### Passo 1 — Configurar retry para todas as tasks de uma vez

```python
ARGS_PADRAO = {
    "retries": 1,
    "retry_delay": timedelta(minutes=1),
    "on_failure_callback": notificar_falha,
}
```

Passado em `default_args`, vale para todas as tasks das duas DAGs — inclusive o `FileSensor`. Na interface, uma task que falhou e vai tentar de novo aparece como `up_for_retry`; só depois de esgotar as tentativas ela vira `failed` de vez e o callback é chamado.

> Divergência spec × código: as specs previam 3 tentativas com 5 minutos de intervalo. O código ficou com 1 retry após 1 minuto. Para falha transitória de rede, mais tentativas com espera maior costumam fazer sentido; para arquivo corrompido, retry nenhum resolve — o erro é determinístico e vai falhar igual. Pense nisso ao ajustar: retry é remédio para instabilidade, não para dado errado.

#### Passo 2 — Ler o callback de falha

```python
"""Callbacks reutilizáveis para as DAGs da Vende+."""

import logging

from airflow.models import Variable
from airflow.utils.email import send_email

log = logging.getLogger(__name__)


def notificar_falha(context):
    """Envia e-mail de alerta via Connection SMTP ao detectar falha em uma task."""
    dag_id = context["dag"].dag_id
    task_id = context["task_instance"].task_id
    exec_date = context.get("logical_date") or context.get("data_interval_start")
    exception = context.get("exception")

    destinatario = Variable.get("email_alertas")

    assunto = f"[Airflow] Falha em {dag_id}.{task_id}"
    corpo = f"""
    <h3>Falha detectada no pipeline da Vende+</h3>
    <ul>
      <li><b>DAG:</b> {dag_id}</li>
      <li><b>Task:</b> {task_id}</li>
      <li><b>Data de execução:</b> {exec_date}</li>
      <li><b>Erro:</b> {exception}</li>
    </ul>
    """
    try:
        send_email(to=destinatario, subject=assunto, html_content=corpo)
    except Exception as e:
        # Loga sem relançar para não mascarar o erro original da task
        log.error("Falha ao enviar e-mail de alerta: %s", e)
```

Pontos de leitura:

- O **callback** é uma função que o Airflow chama sozinho quando o evento acontece (aqui, falha definitiva da task). Ela recebe o `context`, de onde saem DAG, task, data lógica e a exceção.
- O destinatário vem da Variable `email_alertas` — trocar quem recebe alerta é mudar configuração na interface, sem deploy.
- O `try/except` em volta do `send_email` é deliberado: se o e-mail falhar, registra no log **sem relançar**, para o erro do alerta não mascarar o erro original da task. Alerta que quebra o pipeline é pior que alerta nenhum.
- O e-mail carrega o essencial para triagem: qual DAG, qual task, qual data, qual erro. A spec pedia também link para os logs — a implementação atual não inclui; fica como melhoria óbvia.

#### Passo 3 — Entender a dependência do SMTP

`send_email` usa a configuração de SMTP do Airflow. No Compose do projeto há host e porta de SMTP declarados, mas **isso não comprova envio funcionando**: falta autenticação válida do remetente no ambiente. Trate o alerta como "configurado no código, a confirmar no ambiente" até você ver um e-mail chegar de verdade num teste de falha.

Regras de segurança aqui:

- Credencial de SMTP vai em variável de ambiente/Connection, nunca no código nem nestas anotações.
- Use um endereço de teste que você controle na Variable `email_alertas` enquanto estuda.

#### Passo 4 — Saber onde olhar quando quebra

Ordem de investigação na interface:

1. **Grade/grafo do DAG run:** qual task ficou vermelha e qual foi a primeira a falhar (as seguintes podem ter sido puladas por dependência).
2. **Log da task:** a exceção completa e os `print` do caminho — arquivo procurado, linhas lidas, destino. Os logs do projeto foram escritos pensando nisso.
3. **Estado `up_for_retry`:** se ainda vai tentar de novo, espere o `retry_delay` antes de concluir que falhou de vez.
4. **Import errors:** se a DAG nem aparece, o problema é na leitura do arquivo (import, sintaxe), não na execução — `airflow dags list-import-errors`.

#### Passo 5 — Provocar uma falha e observar as três camadas

1. Quebre um CSV de teste (renomeie uma coluna) e dispare a `pipeline_vendas`.
2. Observe: `extrair_vendas` falha com a mensagem de colunas faltando, entra em `up_for_retry`, tenta de novo após 1 minuto, falha igual (erro determinístico) e só então o callback roda.
3. Confira o log do callback: se o SMTP não estiver funcional, você verá o registro de falha de envio — sem que isso apague o erro original.
4. Restaure o CSV e reprocesse o mesmo `ds`: o pipeline deve passar e sobrescrever a saída daquela data.

**Resultado esperado:** você viu o ciclo completo detectar → retry → callback e sabe distinguir erro transitório de erro determinístico.

### Código

A configuração de falhas, reunida:

```python
# Nas duas DAGs (dags/pipeline_vendas.py e dags/pipeline_cotacao.py):
ARGS_PADRAO = {
    "retries": 1,                                # 1 nova tentativa
    "retry_delay": timedelta(minutes=1),         # após 1 minuto
    "on_failure_callback": notificar_falha,      # e-mail ao falhar de vez
}

# Em helpers/callbacks.py: notificar_falha(context) monta assunto/corpo
# a partir do contexto e envia com send_email para Variable "email_alertas",
# sem relançar exceção se o próprio envio falhar.
```

### Resultado esperado

Você explica as três camadas de tratamento de falha, lê o callback linha a linha e sabe investigar uma quebra pela interface e pelos logs.

### Erros comuns

- **Achar que retry resolve dado errado:** arquivo corrompido falha igual em toda tentativa. Retry é para instabilidade transitória.
- **Callback que levanta exceção:** mascara o erro original e ainda pode derrubar o registro da falha. Por isso o `try/except` com log.
- **Confiar que o e-mail saiu só porque o código existe:** sem SMTP autenticado no ambiente, `send_email` falha — e o único sinal é o log do callback. Teste provocando uma falha.
- **Variable `email_alertas` inexistente:** o callback quebra ao ler o destinatário. Crie a Variable antes de precisar dela (Tema 02).
- **Investigar pela última task vermelha:** comece pela **primeira** que falhou; as demais geralmente só foram puladas por dependência.

> **Conferido no curso:** `on_failure_callback` em `default_args` (lista de funções), `retries=3`, `retry_delay` de 5 minutos, `email_on_failure=True` e `email_on_retry=False`, com SMTP configurado no `airflow.cfg`/variáveis de ambiente e `EmailOperator` citado como alternativa; Slack, Teams, Telegram e PagerDuty são apenas mencionados como outros canais. Callbacks de sucesso/retry/SLA não são detalhados.

### Checklist

- [ ] Sei explicar detectar → retry → callback com exemplos do projeto
- [ ] Provoquei uma falha e observei `up_for_retry` e a falha definitiva
- [ ] Sei onde ficam os logs e como achar a primeira task que falhou
- [ ] Entendi por que o callback não relança exceção
- [ ] Sei que o envio de e-mail depende de SMTP funcional no ambiente

---

## Tema 08 · Organização do projeto, boas práticas e limites do que foi construído

### Objetivo

Fechar o estudo enxergando o projeto como um todo: como o trabalho foi organizado (contexto → spec → código), quais boas práticas já estão aplicadas, onde spec e código divergem e quais são os limites honestos desta versão.

### Antes de começar

- Temas 01 a 07 lidos.
- `docs/contexto/` e `docs/specs/` abertos para comparar com `dags/` e `helpers/`.

### Conceito central: pipeline bom nasce antes do código

O fluxo de trabalho registrado no projeto é:

1. **Contexto** chega (e-mail da área, história de sprint) → `docs/contexto/`
2. **Especificação** é escrita a partir do contexto e revisada → `docs/specs/`
3. **Implementação** segue a spec validada → `dags/` + `helpers/`
4. **Revisão** confere padrões e comportamento

Isso é uma boa prática que vale mais que qualquer operador: quando a Mariana pediu "resumo até as 8h e aviso se não chegar", a spec traduziu para sensor com timeout de 3h, validação de estrutura e notificação — decisões tomadas **antes** de codar, com os casos de borda escritos (arquivo chega cedo, reprocessamento sobrescreve, categoria nova aparece normalmente).

### Passo a passo

#### Passo 1 — Revisar as boas práticas já aplicadas

| Prática | Onde aparece no projeto |
|---|---|
| Orquestração separada do processamento | `dags/` fina, regra de negócio em `helpers/` |
| Validação de entrada com falha explícita | Colunas/vazio no CSV; campos obrigatórios na API |
| Dado bruto preservado | JSON da cotação em `data/cotacao/raw/` |
| Saída nomeada pela data lógica | `resumo_categoria_<ds>.csv`, reprocessável sem apagar outros dias |
| Configuração fora do código | Variables de diretório e de e-mail; Connection `fs_default` |
| Retry + alerta padronizados | `default_args` igual nas duas DAGs |
| Logs que contam a história | Arquivo lido, linhas, caminho de saída em cada task |
| Timeout em espera e em HTTP | Sensor 3h; `requests.get(timeout=30)` |
| XCom só com metadados | Caminho e contagem, nunca o DataFrame |
| Spec antes do código | `docs/contexto/` → `docs/specs/` → implementação |

#### Passo 2 — Comparar spec × código (e aprender com as divergências)

| Item | Spec | Código atual |
|---|---|---|
| Horário de vendas | Diário às 5h (`0 5 * * *`), sensor esperando até 8h | Diário às 7h (`0 7 * * *`), sensor com timeout de 3h a partir do início |
| Horário de cotação | Diário às 9h (`0 9 * * *`) | Manual (`schedule=None`) |
| Tasks da cotação | 3 (buscar, salvar, consolidar) via XCom | 2 (buscar+salvar juntas, consolidar) |
| Retries | 3 tentativas, 5 min de intervalo | 1 retry, 1 min de intervalo |
| Pasta de entrada de vendas | `data/input/` | Gerador grava em `data/`; Variable proposta `/opt/airflow/data` |
| Passagem entre tasks de vendas | Caminhos via XCom em todas as etapas | Caminhos recalculados de `ds` + Variables; XCom leva metadados à carga |
| Conteúdo do alerta | DAG, task, erro **e link para logs** | DAG, task, data e erro (sem link) |

Nenhuma divergência é necessariamente erro — juntar buscar+salvar, por exemplo, simplificou sem perder nada. O problema seria **não saber** que divergem. Ao retomar o projeto, a decisão é: ou ajusta o código para a spec (agendar a cotação às 9h é o item mais óbvio), ou atualiza a spec para registrar a decisão nova. Documento desatualizado vira armadilha para quem chega depois.

#### Passo 3 — Reconhecer código que existe mas não é usado

`configs/settings.py` define configurações por ambiente (`dev`/`prod`, via variável `ENV`), mas **nenhuma DAG importa esse módulo** — vendas usa Variables do Airflow e cotação usa constantes no arquivo. É um terceiro mecanismo de configuração convivendo sem uso. Num projeto real, o passo certo é escolher um padrão (Variables/Connections do Airflow costumam ser o caminho) e remover ou adotar o outro, para ninguém editar o arquivo errado achando que mudou o comportamento.

#### Passo 4 — Listar os limites honestos desta versão

- **Sem validação de tipos/domínios no CSV:** quantidade negativa ou valor em texto passam pela extração e só quebram (ou distorcem) na transformação. A spec registrou quantidade/valor negativo como "registrado como está", por regra do time comercial.
- **`total_pedidos` conta linhas**, não pedidos distintos — ticket médio é por linha se houver pedido com vários itens.
- **Cotação presa ao relógio:** sem `ds`, não há reprocessamento fiel ao passado nem coleta retroativa.
- **`bid`/`ask` nomeados como abertura/fechamento:** o consolidado não é OHLC de verdade (Tema 06).
- **Consolidação sem nenhum JSON na janela** pode falhar ao ordenar coluna inexistente.
- **Alerta por e-mail não confirmado ponta a ponta:** depende de SMTP autenticado no ambiente.
- **Ambiente local de estudo:** Compose com valores padrão de desenvolvimento; não é implantação de produção, e não há evidência de teste de recuperação completo.
- **Compatibilidade de versão a confirmar:** a imagem declara Airflow 3.2.1; imports e providers precisam bater com o que está instalado no seu ambiente.

Registrar limites assim, por escrito, é parte do trabalho de engenharia de dados: quem consome o resumo de vendas ou o histórico de cotação decide melhor sabendo exatamente o que aqueles arquivos garantem — e o que não garantem.

#### Passo 5 — Próximos passos naturais (exercício de estudo)

Sem inventar escopo novo, os passos que o próprio projeto sugere:

1. Agendar a cotação conforme a spec (`0 9 * * *`) e observar o comportamento por alguns dias.
2. Trocar `datetime.now()` da cotação pelo `ds`, para reprocessamento fiel.
3. Decidir o destino de `configs/settings.py`: adotar ou remover.
4. Incluir o link dos logs no e-mail de alerta, como a spec pedia.
5. Testar o envio de e-mail ponta a ponta com SMTP de teste.
6. Atualizar as specs onde a decisão final foi diferente do desenho original.

### Código

O mapa final do projeto, para consulta rápida:

```text
pipeline_vendas   (0 7 * * *, catchup=False)
  aguardar_arquivo_vendas  FileSensor, poke 60s, timeout 3h
  extrair_vendas           valida existência, linhas e colunas → XCom {caminho, linhas}
  transformar_vendas       groupby categoria → data/temp/resumo_categoria_<ds>.csv
  carregar_resumo          copia para data/output/resumo_categoria_<ds>.csv

pipeline_cotacao  (schedule=None, catchup=False)
  buscar_e_salvar_cotacao  GET AwesomeAPI (timeout 30s) → data/cotacao/raw/cotacao_<hoje>.json
  consolidar               últimos 7 dias → data/cotacao/consolidated/historico_7dias.csv

Ambas: retries=1, retry_delay=1min, on_failure_callback=notificar_falha
```

### Resultado esperado

Você consegue apresentar o projeto inteiro — problema, desenho, implementação, divergências e limites — sem precisar abrir o código, e sabe quais seriam os próximos passos.

### Erros comuns

- **Tratar a spec como verdade do comportamento:** quem roda é o código. Spec é intenção registrada; divergência se resolve atualizando um dos dois, não ignorando.
- **Deixar mecanismo de configuração morto no projeto:** `settings.py` sem uso confunde quem mantém. Um padrão só, documentado.
- **Esconder limitação conhecida:** `count` × pedidos distintos e `bid`/`ask` como abertura/fechamento precisam estar escritos onde o consumidor lê.
- **Chamar ambiente local de produção:** Compose de estudo, com credenciais padrão, não sustenta essa afirmação.

> **Conferido no curso:** pools não são cobertos; sensores deferíveis aparecem só pelo serviço `triggerer` e pelo parâmetro `deferrable`, sem prática dedicada; testes são de tasks/funções auxiliares isoladas antes de montar a DAG, com estrutura `dags/`, `plugins/`, `include/`, `tests/` e `utils/`; deploy separa dev/prod e cita ambientes gerenciados (Amazon MWAA, Cloud Composer) versus Docker/Kubernetes, sem pipeline prático de CI/CD.

### Checklist

- [ ] Sei contar o fluxo contexto → spec → código com os arquivos do projeto
- [ ] Listeis as divergências spec × código e sei qual lado manda no comportamento
- [ ] Sei que `configs/settings.py` hoje não é usado pelas DAGs
- [ ] Sei os limites honestos dos dois pipelines
- [ ] Tenho próximos passos claros se for retomar o projeto

---

## Glossário rápido

| Termo | Significado |
|---|---|
| **Airflow** | Orquestrador de pipelines: agenda, ordena, monitora e alerta |
| **DAG** | Grafo direcionado sem ciclos; o mapa do pipeline |
| **DAG run** | Uma execução da DAG, referente a uma data lógica |
| **Task** | Cada etapa executável da DAG |
| **Task instance** | A execução de uma task num DAG run, com status próprio |
| **Operador** | Classe pronta que executa um tipo de trabalho |
| **Sensor** | Operador que espera uma condição (ex.: arquivo existir) |
| **Poke** | Cada verificação periódica feita pelo sensor |
| **TaskFlow API** | Forma de escrever DAGs/tasks com decoradores `@dag` e `@task` |
| **Scheduler** | Serviço que decide quando cada DAG roda |
| **Worker** | Serviço que executa as tasks |
| **Executor** | Estratégia de onde as tasks rodam (aqui, CeleryExecutor) |
| **Banco de metadados** | PostgreSQL com DAGs, runs, status, Variables e Connections |
| **Broker** | Fila entre scheduler e workers (aqui, Redis) |
| **`ds`** | Data lógica da execução, no formato `AAAA-MM-DD` |
| **Cron** | Expressão de agendamento: minuto, hora, dia, mês, dia da semana |
| **`catchup`** | Criar ou não as execuções atrasadas desde o `start_date` |
| **XCom** | Passagem de valores pequenos (metadados) entre tasks |
| **Variable** | Configuração guardada no Airflow, lida com `Variable.get` |
| **Connection** | Credencial/endereço de sistema externo guardado no Airflow |
| **Template Jinja** | `{{ ds }}`, `{{ var.value... }}`: valores substituídos na execução |
| **Retry** | Nova tentativa automática após falha, com espera configurável |
| **Callback** | Função chamada pelo Airflow num evento (ex.: falha da task) |
| **ETL** | Extrair, transformar e carregar dados |
| **Raw** | Dado bruto, do jeito que chegou da fonte, guardado para auditoria |
| **Idempotência** | Rodar de novo produz o mesmo resultado, sem duplicar (ex.: sobrescrever a saída do dia) |

---

## Modelo para os próximos temas

Copie esta estrutura a cada novo tema. É assim que vamos manter o padrão:

```markdown
## Tema XX · Nome do tema

### Objetivo
O que consigo fazer ao final, em uma ou duas frases.

### Antes de começar
- O que precisa estar pronto (ambiente, arquivo, configuração).

### Passo a passo
1. Ação concreta, na ordem de execução.
2. Próxima ação, com o nome exato do botão/menu/comando.

### Código
Comandos prontos para copiar, com comentário do que cada um faz.

### Resultado esperado
Como confirmar que funcionou (o que aparece na tela/arquivo).

### Erros comuns
- Erro provável: causa e como resolver.

### Checklist
- [ ] Item executado e conferido
```
