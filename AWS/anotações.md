# Engenharia de Dados: Pipeline de Dados Básico na AWS — Data Lake da AluMart (Alura)

> **Objetivo destas anotações:** ser um guia prático de consulta. Quem ler deve conseguir entender os conceitos e executar os passos mesmo sem ter assistido às aulas.
>
> **Fontes destas anotações:** as anotações originais do curso, o `README.md` do projeto, `dados_projeto.md`, o código das três Lambdas (`lambda_extract/`, `lambda_transform_silver/`, `lambda_transform_gold/`), o `template.yaml` do AWS SAM e os SQLs de `Querys/`. A modelagem detalhada da Gold está em [`lambda_transform_gold/gold_model.md`](lambda_transform_gold/gold_model.md) — aqui ela é resumida e referenciada, não duplicada.
>
> **Segurança:** nenhum valor real de credencial, conta ou rede aparece neste documento. Onde o curso usou valores concretos, aqui entram placeholders como `<seu-bucket>`, `<sua-conta>`, `subnet-<id>` e `sg-<id>` — substitua pelos do seu ambiente e nunca versione os valores reais.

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

> **Curso oficial:** “Engenharia de Dados: Pipeline de Dados Básico na AWS”, em 6 aulas — 01 Setup e Arquitetura; 02 Ingestão para camada bronze; 03 Transformação para Silver; 04 Construindo a Camada Gold; 05 Orquestração do Pipeline com Step Function; 06 Monitoramento e Consolidação do Pipeline. Este guia segue organizado por **tema**, na ordem anotada. A empresa fictícia oficial é **AluMart** (recursos em minúsculas, `alumart`); “Lumarte” era erro da transcrição automática.

## Progresso do curso

| Tema | Assunto | Status |
|---|---|---|
| 01 | O problema de negócio, a arquitetura e os custos | Anotado |
| 02 | Estruturando o Data Lake no S3 (Bronze, Silver, Gold) | Anotado |
| 03 | Criando a Lambda de ingestão (Extract) pelo console | Anotado |
| 04 | Secrets Manager e VPC Endpoints (S3 e Secrets Manager) | Anotado |
| 05 | Entendendo o código da Lambda de extração e o template SAM | Anotado |
| 06 | Deploy da Lambda com AWS SAM | Anotado |
| 07 | Glue Crawler da Bronze e primeiras consultas no Athena | Anotado |
| 08 | Análise exploratória e governança: qualidade de dados na Bronze | Anotado |
| 09 | Criando a Lambda da Silver (qualidade + Parquet) | Anotado |
| 10 | Modelando a Gold (esquema estrela) | Anotado |
| 11 | Respondendo às perguntas de negócio: views e Jupyter Notebook | Anotado |
| 12 | Orquestração com Step Functions e agendamento no EventBridge | Anotado |
| 13 | Monitoramento com CloudWatch | Anotado |
| 14 | Explicação do projeto e desprovisionamento | Anotado |

## O projeto do curso

- **Empresa fictícia:** AluMart (“Lumarte” nas primeiras anotações era erro de transcrição), e-commerce com múltiplos canais de entrada.
- **Sistema atual:** ERP genérico, com banco de dados de origem **PostgreSQL** (simulado no Amazon RDS).
- **Problema:** os dados operacionais estão presos no ERP e nos relatórios manuais — não dá para enxergar faturamento, canal de venda nem ticket médio com confiança e rapidez.
- **Meta:** construir um pipeline analítico completo na AWS: extrair as tabelas do ERP, preservar os dados brutos, aplicar regras de qualidade e entregar um modelo dimensional (fatos e dimensões) pronto para BI e consultas ad hoc.
- **Fonte dos dados:** cinco tabelas do ERP legado no RDS PostgreSQL (detalhe na tabela abaixo).
- **Escopo:** as três camadas do modelo medalhão — Bronze, Silver e Gold — mais catalogação (Glue), consulta (Athena), orquestração (Step Functions + EventBridge) e monitoramento (CloudWatch/SNS).

### As cinco tabelas do ERP legado

| Tabela | Descrição | Chave primária | Problemas intencionais | Saída na Silver |
|---|---|---|---|---|
| `erp_hp_clie` | Clientes | `cod_clie` | E-mails nulos, datas em formatos variados | `clientes` |
| `erp_it_prod` | Produtos | `cod_prod` | Categorias com caixa inconsistente, sem acentos | `produtos` |
| `erp_ov_cabe` | Cabeçalho de pedidos | `nr_ov` | Status variados (`PAGO`/`Pago`/`pago`), canais inconsistentes | `pedidos` |
| `erp_ov_item` | Itens do pedido | `nr_ov` + `nr_seq` | Quantidades negativas, `product_id` nulo | `itens_pedido` |
| `erp_fn_pgto` | Pagamentos | `nr_ov` + `nr_parcela` | Formas de pagamento inconsistentes | `pagamentos` |

Os problemas são **intencionais**: foram plantados nos dados para a camada Silver ter o que corrigir. Os scripts de criação e carga dessas tabelas estão em `Querys/create_database.sql` e `Querys/inserts_database.sql`.

### Arquitetura medalhão, em uma frase por camada

| Camada | O que contém | Formato neste projeto |
|---|---|---|
| **Bronze** | Dados brutos, fiéis à origem, sem filtragem nem modificação | CSV no S3 (`bronze/<tabela>/<tabela>_<timestamp>.csv`) |
| **Silver** | Dados limpos, deduplicados, com tipos convertidos, domínios padronizados e nomes de negócio | Parquet (Snappy) no S3, catalogado no Glue |
| **Gold** | Modelo dimensional (esquema estrela) pronto para relatórios e BI | Parquet no S3, catalogado no Glue, consultado via Athena |

---

## Tema 01 · O problema de negócio, a arquitetura e os custos

### Objetivo

Entender por que o pipeline existe, quais serviços da AWS entram em cada etapa e quanto isso pode custar — antes de criar qualquer recurso.

### Antes de começar

- Conta AWS ativa e acesso ao console.
- Noção de que **este projeto gera custo real**: a referência anotada no curso é de **8 a 15 dólares**. Verifique sua elegibilidade ao Free Tier (12 meses gratuitos, depende de a conta ser nova ou não utilizada).

### As dores da AluMart

- **Faturamento:** não é possível visualizar o faturamento real sem esperar **três dias** (problema de disponibilidade).
- **Canal de venda:** dificuldade de avaliar qual canal funciona melhor, por causa dos dados desorganizados.
- **Marketing e ticket médio:** impossibilidade de avaliar o desempenho do ticket médio em campanhas como a Black Friday.
- **Qualidade de dados:** relatórios com erros (ex.: valores negativos de venda).
- **Automação:** processos manuais de extração de planilhas.
- **Banco de dados de origem:** PostgreSQL.

### Passo a passo — a estratégia de solução

1. **Configuração de ambiente:** provisionar o ambiente na AWS e configurar o Amazon RDS para simular o banco de dados da AluMart.
2. **Ingestão:** construir uma função AWS Lambda para buscar os dados no PostgreSQL e armazená-los no Amazon S3 (Data Lake).
3. **Governança e qualidade de dados:** aplicar governança na camada Silver e um processo de qualidade (semântica, consistência de tipos).
   > **Confirmado no curso:** a governança fica na transição **Bronze → Silver** — a Lambda da Silver consome a Bronze aplicando transformações, governança e qualidade; no diagrama, IAM e Glue Data Catalog ficam entre o S3 Bronze e a Lambda da Silver. Não é antes da Raw/Bronze.
4. **Camada analítica:** trabalhar na camada Gold, transformando os dados em modelo OLAP (fatos e dimensões) para consumo por ferramentas de visualização.
5. **Orquestração, monitoramento e consumo:** orquestrar com AWS Step Functions, monitorar com Amazon CloudWatch e consumir via ferramentas de visualização ou consultas ad hoc (ex.: IDE SQL/Athena).

> **Nota de formato:** a estratégia inicial falava em armazenar a ingestão em **Parquet**, mas a Lambda de extração implementada grava **CSV** na Bronze; a conversão para Parquet acontece na Silver (Temas 05 e 09). Guarde isso para não procurar Parquet na Bronze.

### A arquitetura geral

![Arquitetura AWS do projeto](arquiteturaAWS.png)

Tudo roda dentro de **uma conta AWS**, em **uma única região** (Ohio, `us-east-2`):

| Componente | Serviço | Papel |
|---|---|---|
| Base de dados de origem | Amazon RDS (PostgreSQL) | Simulação do ERP da AluMart |
| Extração | AWS Lambda (Extract) | Script Python que extrai do RDS para o S3 |
| Camada Bronze | Amazon S3 | Dados brutos |
| Camada Silver | AWS Lambda | Transformações, governança e qualidade (dados tratados) |
| Camada Gold | AWS Lambda (Gold) | Transforma a Silver em modelo OLAP (fatos e dimensões) |
| Consulta | AWS Athena | Lê o Data Lake e permite consultas SQL |
| Orquestração | AWS Step Functions | Orquestra as funções Lambda |
| Governança e observabilidade | CloudWatch + Amazon SNS | Acompanhamento, logging e notificação de falhas (ex.: e-mail via SNS) |

### Código

Neste tema não há código. O "código" aqui é a decisão: nenhum recurso é criado antes de saber quem paga a conta.

### Resultado esperado

Você consegue desenhar o fluxo de cabeça: **RDS → Lambda Extract → S3 Bronze → Lambda Silver → S3 Silver → Lambda Gold → S3 Gold → Athena/BI**, com Step Functions orquestrando e CloudWatch/SNS observando.

### Erros comuns

- **Deixar recurso rodando:** RDS ligado e agendamentos ativos continuam cobrando depois da aula. Desative recursos após os testes, desligue as bases de dados, não deixe nada executando automaticamente e exclua os serviços provisionados ao final.
- **Assumir que é tudo Free Tier:** a elegibilidade depende da conta. Confira antes, não depois da fatura.
- **Trocar o nome da empresa no meio:** o oficial é AluMart (“Lumarte” era transcrição errada). Em nomes de bucket, segredo e tags, use um padrão só — nome divergente vira erro de "recurso não encontrado" depois.

### Checklist

- [ ] Sei listar as cinco dores de negócio que o pipeline resolve.
- [ ] Sei dizer qual serviço faz cada etapa do fluxo.
- [ ] Verifiquei minha elegibilidade ao Free Tier e sei a faixa de custo esperada (US$ 8–15).
- [ ] Tenho um plano de desligamento/exclusão dos recursos ao final dos estudos.

---

## Tema 02 · Estruturando o Data Lake no S3 (Bronze, Silver, Gold)

### Objetivo

Criar o bucket do Data Lake no Amazon S3 com as configurações de segurança do curso e organizar as pastas das três camadas do modelo medalhão.

### Antes de começar

- Acesso ao console AWS na região **Ohio (`us-east-2`)** — a mesma região de todo o projeto.
- Um nome de bucket único em mente (ex.: padrão `alumart-datalake-<seu-nome>-<sua-conta>-us-east-2-an`).

### Conceito central: Data Lake na AWS

Na AWS, um Data Lake é uma estrutura de **object store** no serviço S3: uma organização de pastas e camadas que separa a **maturidade** dos dados. O bucket é o agrupador principal que organiza os diretórios; as "pastas" são prefixos das chaves dos objetos.

### Passo a passo

1. No console da AWS, pesquise **"S3"** na barra de busca e clique no ícone verde com um cubo.
2. Dentro do S3, clique em **"Criar bucket"** (botão verde no canto superior direito).
3. Configure o bucket:
   - **Propósito:** manter como propósito geral.
   - **Bucket name:** escolher **"Account Regional Namespace"** e definir um prefixo único (no curso, algo como `AluMart-Datalink-SeuNome`).
   - **Propriedade do objeto:** manter **ACL desabilitado** (recomendado pela AWS para cenários comuns).
   - **Bloqueio de acesso público:** sempre manter **"Bloquear todo o acesso público"** habilitado, para segurança dos dados da empresa. Exceções são extremamente raras.
   - **Versionamento:** útil para evitar exclusão acidental ou sobrescrita, mantendo versões anteriores. Importante ter uma **política de ciclo de vida** para limpar versões antigas e evitar que o bucket fique muito pesado (e caro).
   - **Tags:** usadas para rastrear custos. Exemplo do curso: chave `projeto`, valor `Data Lake AluMart`.
   - **Criptografia padrão:** sempre deve haver criptografia. Manter a criptografia padrão do Amazon S3 (mais simples e comum); KMS é mais avançado e caro, para requisitos específicos.
   - **Bloqueio de objetos:** deixar desativado.
4. Clique no botão laranja na parte inferior para **"Criar bucket"**.
5. Abra o bucket criado e crie as pastas das camadas:
   - **`bronze/`** — dados brutos, exatamente como saem da base de dados, sem modificações.
   - **`silver/`** — qualidade e governança de dados.
   - **`gold/`** — análise: dados enriquecidos, modelagem de negócio, combinações e agrupamentos.

### Código

Estrutura esperada no bucket (os prefixos que as Lambdas vão usar):

```text
s3://<seu-bucket>/
├── bronze/    # CSV bruto por tabela: bronze/<tabela>/<tabela>_<timestamp>.csv
├── silver/    # Parquet tratado + silver/data_quality_log/
├── gold/      # Parquet do esquema estrela
└── athena-results/   # criado no Tema 07, para os resultados do Athena
```

### Resultado esperado

Bucket criado na `us-east-2`, com acesso público bloqueado, criptografia padrão ativa, tag de projeto e as três pastas `bronze/`, `silver/` e `gold/` visíveis.

### Erros comuns

- **Nome de bucket já existe:** nomes de bucket são únicos; ajuste o prefixo em vez de insistir.
- **Criar na região errada:** se o bucket nascer fora da `us-east-2`, Lambda, endpoints e Athena do projeto não vão se encontrar. Confira a região no topo do console antes de criar.
- **Liberar acesso público "para facilitar":** nunca neste projeto. O acesso das Lambdas é por IAM, não por bucket público.
- **Versionamento sem ciclo de vida:** versões antigas acumulam e cobram. Se habilitar, planeje a limpeza.

### Checklist

- [ ] Bucket criado na `us-east-2` com nome único e tag `projeto`.
- [ ] "Bloquear todo o acesso público" habilitado e ACL desabilitado.
- [ ] Criptografia padrão do S3 ativa; bloqueio de objetos desativado.
- [ ] Pastas `bronze/`, `silver/` e `gold/` criadas.
- [ ] Anotei o nome exato do bucket — ele vira o parâmetro `S3Bucket` no deploy (Tema 06).

---

## Tema 03 · Criando a Lambda de ingestão (Extract) pelo console

### Objetivo

Criar pelo console a função Lambda que extrai os dados do RDS (PostgreSQL) para a camada Bronze no S3, e entender o painel, o handler e o ciclo deploy/teste.

### Antes de começar

- Bucket do Data Lake criado (Tema 02).
- RDS PostgreSQL provisionado simulando o ERP, com as tabelas de `Querys/create_database.sql` e a carga de `Querys/inserts_database.sql`.
- VPC e sub-redes do projeto identificadas (a Lambda precisa estar na VPC para falar com o RDS).

### Conceitos centrais

- **Princípio da Bronze:** manter os dados **fiéis à origem** — sem filtragens, sem modificações de estrutura ou características. Limpeza é trabalho da Silver.
- **Por que Lambda:** volume pequeno de dados e simplicidade na conexão e extração. É **serverless**: executa código sem gerenciar infraestrutura. Alternativas para volumes maiores: **AWS Glue** e **Amazon EMR** (com CDC, autoescalonamento e computação distribuída). Outro uso comum de Lambda: consumo de APIs.
- **Limites que importam:** tempo de execução máximo de **15 minutos**, além de CPU, memória e armazenamento. Funções devem ser **específicas** — uma responsabilidade por função.

### Passo a passo — criar a função

1. No console, pesquise **"Lambda"** e clique em **"Criar função"**.
2. Escolha **"Criar uma função do zero"**.
3. Configurações básicas:
   - **Nome da função:** `lambdaExtractBronze` (no deploy via SAM, Tema 06, o nome final é `lambda_extract_bronze`).
   - **Runtime:** Python (nas anotações do console, a versão mais recente da época; o `template.yaml` do projeto fixa **python3.12** — ver o aviso nos Erros comuns).
   - **Arquitetura:** `x86_64`.
   - **Permissões:** manter a role padrão (a AWS cria uma role IAM automaticamente). Em ambientes corporativos, usa-se uma role pré-configurada.
   - **URL da função:** opcional; expõe a função como endpoint HTTPS. Não é necessária aqui.
   - **VPC:** habilitar para conectar ao Amazon RDS; selecionar a VPC e as sub-redes do projeto.
   - **Grupo de segurança:** usar o default ou criar um específico (ex.: liberando a porta do PostgreSQL).
   - **Tags:** chave `projeto`, valor `data-lake-lumart`.
4. Finalize em **"Criar função"**.

### Passo a passo — reconhecer o painel

- **Overview:** visualiza os serviços que invocam a função e os serviços invocados por ela.
- **Gatilhos (Triggers):** configuram eventos para invocar a Lambda (ex.: evento "put" em um bucket S3).
- **Destinos:** configuram serviços que a Lambda pode invocar ao terminar (ex.: Amazon SNS, SQS, outra Lambda, EventBridge, S3).

### Passo a passo — a IDE online e o handler

- O arquivo principal é **`lambda_function.py`**.
- O **handler** é a função principal, equivalente ao `main` do código. Padrão: `lambda_function.lambda_handler` (no projeto final, `lambda_function.handler`).
- Parâmetros do handler:
  - **`event`:** informações passadas para alterar o comportamento da função.
  - **`context`:** contexto de execução do código.

### Código — exemplo mínimo do console

```python
import json

def lambda_handler(event, context):
    # Orquestração das chamadas
    hello_world()
    soma = soma_exemplo()
    print(soma)
    print(event)  # Exibe o JSON passado no evento de teste
    return {
        'statusCode': 200,
        'body': json.dumps('Hello from Lambda!')
    }

def hello_world():
    print("Hello World")

def soma_exemplo():
    a = 1
    b = 2
    c = a + b
    return c
```

### Passo a passo — publicar e testar

1. **Deploy:** salva e envia as alterações para o ambiente da Lambda. Sem deploy, o teste roda o código antigo.
2. **Test:** crie um evento de teste (ex.: "teste de exemplo") com o JSON:

   ```json
   {
     "nome": "oscar"
   }
   ```

3. Invoque para executar a função e confira:
   - **Resposta:** o retorno programado no handler (ex.: `statusCode: 200`, `body: "Hello from Lambda!"`).
   - **Logs:** a ordem de execução e a saída dos `print` (ex.: `"Hello World"`, `"3"`, `{'nome': 'oscar'}`).

### Resultado esperado

Função criada na VPC do projeto, respondendo ao evento de teste com `statusCode: 200` e logs visíveis na ordem esperada.

### Erros comuns

- **Esquecer o Deploy antes do Test:** o console testa a última versão publicada, não o que está no editor.
- **Lambda fora da VPC:** sem VPC/sub-redes corretas, a função não alcança o RDS e a conexão estoura por timeout.
- **Divergência de runtime (confirmada no curso):** no console a Lambda de ingestão foi criada com **Python 3.14** (a mais recente disponível na gravação), mas o `template.yaml` do SAM fixa `python3.12` (timeout 300, memória 512) e a layer de pandas/pyarrow é compatível com `python3.12`. Mantenha o runtime do template para não quebrar a layer; atualizar o template exige layer compatível.
- **Estourar os 15 minutos:** extração que não cabe em 15 min não é caso de Lambda — é sinal de migrar para Glue/EMR.

### Checklist

- [ ] Função criada do zero, na VPC do projeto, com tag de projeto.
- [ ] Sei onde ficam Overview, Gatilhos e Destinos no painel.
- [ ] Entendi `event` × `context` e o papel do handler.
- [ ] Fiz Deploy e Test com evento JSON, conferindo resposta e logs.

---

## Tema 04 · Secrets Manager e VPC Endpoints (S3 e Secrets Manager)

### Objetivo

Guardar as credenciais do banco no AWS Secrets Manager (nada de senha no código) e criar os VPC Endpoints que permitem à Lambda — dentro da VPC — falar de forma privada com o S3 e com o Secrets Manager.

### Antes de começar

- Lambda de extração criada e associada à VPC (Tema 03).
- Usuário e senha do RDS em mãos (para cadastrar no segredo, não para colar em código ou anotação).
- VPC, sub-redes e tabela de rotas do projeto identificados.

### Conceitos centrais

- **Fluxo que estamos destravando:** RDS (fonte) → Lambda (extratora) → S3 (Data Lake), com Bronze = brutos, Silver = processados, Gold = modelados para consumo analítico.
- **AWS Secrets Manager:** centraliza o gerenciamento de credenciais (usuário, senha, endpoint do banco). Benefícios: evita credenciais no código, aumenta a segurança e facilita o compartilhamento e a **rotação** de credenciais.
- **VPC Endpoint:** mecanismo para permitir a comunicação **privada** entre a Lambda (na VPC) e os serviços AWS (S3 e Secrets Manager), sem depender de saída para a internet.
- **Controle de acesso ao segredo:** é feito por permissões — dá para permitir listar segredos sem necessariamente recuperar o valor.

### Passo a passo — criar o segredo

1. Pesquise **"Secrets Manager"** na barra de busca da AWS.
2. No menu lateral, clique em **"Segredos"** e depois em **"Armazenar novo segredo"**.
3. Selecione **"Credencial do tipo Amazon RDS"**.
4. Insira o usuário e a senha do banco (valores do seu ambiente — nunca anote a senha em arquivo versionado).
5. Selecione a base de dados do projeto (ex.: a instância do pipeline AluMart).
6. **Nome do segredo:** seguir o padrão `AMBIENTE/APLICACAO/RECURSO`. Exemplo do curso: `DEV/AluMart/Database` (ou `dev/alumart/database1` para evitar duplicidade). No deploy final (Tema 06), o nome usado é `dev/alumart/database`.
7. **Tags:** adicione para rastreamento. Exemplo: chave `projeto`, valor `datalake-alumart`.
8. **Rotação:** existe a opção de habilitar a rotação de segredos — **não foi habilitada nesta aula**.
9. Para conferir, na seção **"Valor do segredo"**, clique em **"Recuperar valor do segredo"** e veja os detalhes: `username`, `password`, `engine`, `host`, `port`, `database`. São exatamente as chaves que o código da Lambda espera (Tema 05).

### Código — recuperar o segredo em Python (exemplo do curso)

```python
import boto3
from botocore.exceptions import ClientError

def get_secret():
    secret_name = "dev/alumart/database"  # nome do segredo no seu ambiente
    region_name = "us-east-2"

    session = boto3.session.Session()
    client = session.client(
        service_name='secretsmanager',
        region_name=region_name
    )

    try:
        get_secret_value_response = client.get_secret_value(
            SecretId=secret_name
        )
    except ClientError as e:
        raise e
    return get_secret_value_response['SecretString']
```

### Passo a passo — VPC Endpoint para o S3 (Gateway)

1. Pesquise **"VPC"** na barra de busca.
2. No menu lateral, vá em **"PrivateLink" → "Endpoints"** e clique em **"Criar endpoint"**.
3. **Nome:** `vpc-endpoint-datalake-alumart`.
4. **Tipo:** "Serviço da AWS".
5. **Serviço:** `com.amazonaws.us-east-2.s3`.
6. **Tipo de endpoint:** **"Gateway"** (o S3 usa endpoint do tipo Gateway, associado à tabela de rotas).
7. **Rede:** selecionar a VPC do projeto e a tabela de rotas padrão.
8. **Política:** "Acesso total".
9. **Tags:** chave `projeto`, valor `datalake-alumart`.
10. Clique em **"Criar endpoint"**.

### Passo a passo — VPC Endpoint para o Secrets Manager (Interface)

1. Clique em **"Criar endpoint"** novamente.
2. **Nome:** `vpc-endpoint-secretmanager-alumart`.
3. **Tipo:** "Serviço da AWS".
4. **Serviço:** `com.amazonaws.us-east-2.secretsmanager`.
5. **Tipo de endpoint:** **"Interface"**.
6. **VPC:** selecionar a VPC do projeto.
7. **Configurações adicionais:** manter **Private DNS habilitado** e IPv4.
8. **Sub-redes:** selecionar as três sub-redes.
9. **Grupo de segurança:** selecionar o grupo de segurança padrão.
10. **Política:** "Acesso total".
11. **Tags:** chave `projeto`, valor `datalake-alumart`.
12. Clique em **"Criar endpoint"**.

### Resultado esperado

Os dois endpoints aparecem na lista de Endpoints. O status do Secrets Manager pode ficar **"pendente" por alguns minutos** — isso é normal. Com isso, o ambiente está preparado para a Lambda se conectar ao S3 e ao Secrets Manager de dentro da VPC.

### Erros comuns

- **Senha no código ou na anotação:** o segredo existe justamente para isso não acontecer. Se uma senha real for parar em arquivo versionado, troque-a no banco — apagar do arquivo não apaga do histórico.
- **Endpoint do S3 como Interface (ou vice-versa):** S3 = **Gateway** (tabela de rotas); Secrets Manager = **Interface** (sub-redes + grupo de segurança + Private DNS). Trocar os tipos é o erro clássico aqui.
- **Private DNS desabilitado no endpoint Interface:** sem ele, o nome público do serviço não resolve para o endpoint privado e a chamada falha.
- **Nome do segredo divergente:** o código lê o nome da variável de ambiente `SECRET_NAME` (Tema 05). Se o nome criado no console for diferente do parâmetro do deploy, a Lambda não encontra o segredo.
- **Testar antes de o endpoint sair do "pendente":** aguarde o status ficar disponível.

### Checklist

- [ ] Segredo do tipo RDS criado com nome no padrão `ambiente/aplicacao/recurso` e tag de projeto.
- [ ] Conferi as chaves do segredo (`host`, `port`, `database`, `username`, `password`) sem copiar valores para arquivo.
- [ ] Endpoint Gateway do S3 criado e associado à tabela de rotas.
- [ ] Endpoint Interface do Secrets Manager criado, com Private DNS e as três sub-redes.
- [ ] Os dois endpoints estão com status disponível.

---

## Tema 05 · Entendendo o código da Lambda de extração e o template SAM

### Objetivo

Ler e entender `lambda_extract/lambda_function.py` de ponta a ponta — bibliotecas, segredo, conexão, extração, escrita no S3 e handler — e o `template.yaml` que descreve essa infraestrutura.

### Antes de começar

- Segredo criado e endpoints disponíveis (Tema 04).
- Código do projeto em mãos: `lambda_extract/lambda_function.py` e `lambda_extract/requirements.txt`.

### Passo a passo — as bibliotecas

- **`json`:** trabalhar com dados JSON em Python (o segredo volta como string JSON).
- **`logging`:** gerenciamento eficiente de logs (substitui o `print`).
- **`psycopg2`:** conexão com o PostgreSQL (Amazon RDS).
- **`boto3`:** SDK oficial da AWS para Python, para interagir com as APIs da AWS.

```python
import json
import logging
import psycopg2
import boto3
```

**Dependências e empacotamento:** bibliotecas padrão do Python e o `boto3` já vêm instalados no runtime da Lambda. Dependências externas como o `psycopg2` precisam entrar no pacote de deploy — o **AWS SAM** facilita esse empacotamento, garantindo compatibilidade com o ambiente Linux da Lambda. As versões são fixadas no `requirements.txt` para evitar problemas de compatibilidade (no repositório: `psycopg2-binary==2.9.9`).
> **Confirmado no curso:** na aula, o `requirements.txt` fixa `psycopg2-binary==2.9.10`; o `requirements.txt` deste repositório fixa `2.9.9` — divergência registrada, sem impacto esperado entre os patches.

### Passo a passo — variáveis de ambiente e clientes AWS

- **`logger`:** instância configurada para gerenciar logs.
- **Variáveis de ambiente:** `SECRET_NAME` e `S3_BUCKET` são definidas fora do código, permitindo alterações sem novo deploy.
- **Clientes boto3:** `s3_client` e `secrets_client` são criados uma vez, fora do handler, para interagir com S3 e Secrets Manager.

```python
SECRET_NAME = os.environ['SECRET_NAME']
S3_BUCKET = os.environ['S3_BUCKET']

s3_client = boto3.client('s3')
secrets_client = boto3.client('secretsmanager')
```

### Passo a passo — recuperando o segredo do banco

- **`get_db_secret()`:** busca as credenciais no Secrets Manager.
- **Cache em memória:** a variável global `_db_secret` guarda o segredo e evita chamadas repetidas ao Secrets Manager durante a vida do contêiner da Lambda.
- **Processamento do JSON:** o valor retornado é uma string JSON, convertida para dicionário Python com `json.loads()`.
- **Permissão necessária:** a Lambda precisa da política `secretsmanager:GetSecretValue` para ler o segredo (declarada no template, abaixo).

```python
_db_secret = None

def get_db_secret():
    global _db_secret
    if _db_secret is None:
        response = secrets_client.get_secret_value(SecretId=SECRET_NAME)
        _db_secret = json.loads(response['SecretString'])
    return _db_secret
```

### Passo a passo — conexão e extração

- **`TABLES`:** lista das tabelas a extrair — no código: `erp_hp_clie`, `erp_it_prod`, `erp_ov_cabe`, `erp_ov_item`, `erp_fn_pgto`. (Idealmente, passada como parâmetro do evento.)
- **`get_connection()`:** estabelece a conexão com o PostgreSQL no RDS usando as credenciais de `get_db_secret()`.
- **`extract_table(cursor, table_name)`:** executa um `SELECT *` na tabela e retorna colunas e linhas. Ou seja: **cada execução lê a tabela inteira** — não há CDC nem extração incremental nesta etapa, e tudo é carregado em memória (`fetchall`).

```python
def get_connection():
    secret = get_db_secret()
    return psycopg2.connect(
        host=secret['host'],
        port=secret['port'],
        dbname=secret['database'],
        user=secret['username'],
        password=secret['password'],
        connect_timeout=10
    )

def extract_table(cursor, table_name):
    cursor.execute(f'SELECT * FROM {table_name}')
    columns = [desc[0] for desc in cursor.description]
    rows = cursor.fetchall()
    return columns, rows
```

### Passo a passo — gravação no S3

- **`write_csv_to_s3(columns, rows, table_name, timestamp)`:** formata os dados como CSV e envia para o S3.
- **`io.StringIO`:** buffer em memória para a escrita do CSV, sem tocar disco.
- **Chave do S3:** `bronze/<nome_tabela>/<nome_tabela>_<timestamp>.csv` — o timestamp no nome preserva cada execução como um arquivo novo.
- **`s3_client.put_object`:** método do boto3 que envia o objeto para o bucket.

```python
def write_csv_to_s3(columns, rows, table_name, timestamp):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(columns)
    writer.writerows(rows)
    s3_key = f"bronze/{table_name}/{table_name}_{timestamp}.csv"

    s3_client.put_object(
        Bucket=S3_BUCKET,
        Key=s3_key,
        Body=output.getvalue(),
        ContentType='text/csv'
    )
    return s3_key
```

### Passo a passo — o handler orquestra tudo

O `handler(event, context)` é o entrypoint da Lambda. O fluxo:

1. Gera um timestamp.
2. Abre a conexão com o banco de dados.
3. Itera sobre as tabelas de `TABLES`.
4. Para cada tabela, extrai os dados e escreve no S3.
5. Registra o volume de linhas e o caminho do S3 de cada tabela.
6. Retorna status de sucesso (200) com os detalhes da execução (contagens e chaves S3).

O **tratamento de erros** usa `try/except/finally` para gerenciar exceções e garantir o fechamento da conexão.

### Passo a passo — o template do AWS SAM

O `template.yaml` descreve a infraestrutura serverless a implantar. As partes que importam:

- **`Globals`:** configurações padrão das funções — no projeto: `Timeout: 300`, `MemorySize: 512`, `Runtime: python3.12`.
- **`Parameters`:** variáveis configuráveis no deploy — `SecretName` (padrão `dev/alumart/database`), `S3Bucket`, `SubnetIds` e `LambdaSecurityGroupId`.
- **`Resources`:** declara as funções e a layer:
  - **`LambdaExtract`** (`lambda_extract_bronze`): `CodeUri: lambda_extract/`, `Handler: lambda_function.handler`, variáveis `SECRET_NAME`/`S3_BUCKET`, `VpcConfig` com sub-redes e grupo de segurança, e políticas `S3CrudPolicy` (bucket) + `AWSSecretsManagerGetSecretValuePolicy` (segredo).
  - **`PandasPyarrowLayer`** (`alumart-pandas-pyarrow`): layer com pandas e pyarrow para as Lambdas Silver/Gold, compatível com `python3.12`, a partir de `layers/pandas_pyarrow/`.
  - **`LambdaTransformSilver`** (`lambda_transform_silver`): usa a layer, variáveis `S3_BUCKET` e `GLUE_DATABASE=silver`, políticas de S3 e de Glue (ler/criar/atualizar tabelas e partições).
  - **`LambdaTransformGold`** (`lambda_transform_gold`): idem, com `MemorySize: 1024` e `GLUE_DATABASE=gold`.

> **Atenção às políticas:** o template usa `S3CrudPolicy` ampla para o bucket inteiro e ações de Glue com `Resource: "*"`. Funciona para estudo, mas **não é política de privilégio mínimo** por prefixo/recurso — em ambiente corporativo, restrinja.

### Resultado esperado

Você consegue apontar, no código, onde cada responsabilidade mora: segredo com cache, conexão, `SELECT *` por tabela, CSV com timestamp na Bronze e retorno com contagens — e, no template, onde cada permissão e variável é declarada.

### Erros comuns

- **Variável de ambiente ausente:** `os.environ['SECRET_NAME']` sem a variável definida derruba a função na inicialização (`KeyError`). Confira o template/deploy antes de culpar o código.
- **Sem permissão no segredo:** falta de `secretsmanager:GetSecretValue` aparece como erro de acesso negado na primeira chamada.
- **Achar que a Bronze é incremental:** não é. Cada execução relê a tabela inteira e grava um CSV novo — reexecutar gera arquivos duplicados em conteúdo (isso volta no Tema 08).
- **Volume grande em memória:** `fetchall` + CSV em `StringIO` não escala para tabelas grandes. Para o volume do curso, ok; para produção, repense.

### Checklist

- [ ] Sei explicar o papel de `json`, `logging`, `psycopg2` e `boto3` neste código.
- [ ] Entendi o cache `_db_secret` e por que ele existe.
- [ ] Sei o formato exato da chave S3 gravada na Bronze.
- [ ] Sei onde o `template.yaml` declara parâmetros, variáveis, VPC e políticas.
- [ ] Sei que a extração é full (`SELECT *`), sem CDC.

---

## Tema 06 · Deploy da Lambda com AWS SAM

### Objetivo

Empacotar e implantar as funções com o AWS SAM CLI (`sam build` + `sam deploy --guided`) e verificar a implantação no console.

### Antes de começar

- AWS CLI e AWS SAM CLI instalados e autenticados na conta/região do projeto (`us-east-2`); Docker disponível se for usar build em contêiner.
- Bucket (Tema 02), segredo e endpoints (Tema 04) prontos.
- Em mãos: nome do segredo, nome do bucket, IDs das sub-redes privadas e do grupo de segurança da Lambda.

### Passo a passo

1. Na pasta `AWS/` do projeto, gere o pacote das funções:

   ```bash
   sam build
   ```

   (O `README.md` do projeto recomenda `sam validate` antes e `sam build --use-container` para garantir compatibilidade das dependências com o ambiente Linux da Lambda.)

2. Inicie o deploy guiado (interativo):

   ```bash
   sam deploy --guided
   ```

3. Responda ao assistente interativo. Valores usados no curso (adapte aos seus):
   - **Nome do stack:** `datalake-alumart-dev`.
   - **Região:** `us-east-2`.
   - **Nome do segredo:** `dev/alumart/database`.
   - **Bucket S3:** `<seu-bucket>`.
   - **Subnet IDs:** lista separada por vírgulas — `subnet-<id>,subnet-<id>,subnet-<id>`.
   - **Security Group ID:** `sg-<id>`.
   - Confirmação de mudanças, criação de role e habilitação de **Disable rollback**.
   - **Salvar as respostas em `samconfig.toml`** para os próximos deploys não perguntarem tudo de novo.

4. O `samconfig.toml` é gerado automaticamente com as configurações definidas, por exemplo:

   ```toml
   version = 0.1

   [default.deploy.parameters]
   stack_name = "datalake-alumart-dev"
   # ... outras configurações
   parameter_overrides = "SecretName=\"dev/alumart/database\" S3Bucket=\"<seu-bucket>\""
   ```

5. **Verificação da implantação:** após o deploy, abra a função de extração (`lambda_extract_bronze`) no console da AWS Lambda e confirme:
   - Código e bibliotecas carregados.
   - Variáveis de ambiente corretas (bucket S3 e nome do segredo).
   - VPC Endpoints de S3 e Secrets Manager presentes (Tema 04).

6. Para invocar manualmente após o deploy (exemplo do `README.md` do projeto):

   ```bash
   aws lambda invoke --function-name lambda_extract_bronze \
     --cli-binary-format raw-in-base64-out --payload '{}' extract-result.json
   ```

### Resultado esperado

Stack `datalake-alumart-dev` implantada, funções visíveis no console com código, variáveis e VPC corretos, e uma invocação de teste gravando os cinco CSVs em `bronze/<tabela>/` no bucket.

### Erros comuns

- **Parâmetro com valor de outro ambiente:** bucket, sub-redes ou grupo de segurança copiados do exemplo do curso não existem na sua conta. Use sempre os IDs do seu ambiente.
- **`samconfig.toml` versionado com valores reais:** ele guarda os parâmetros do deploy. Confira o conteúdo antes de commitar; valores de conta/rede não precisam ir para o repositório.
- **Deploy sem confirmar mudanças:** no modo guiado, leia o changeset antes de confirmar — é ele que mostra o que será criado/alterado (e cobrado).
- **Rollback desabilitado sem perceber:** com Disable rollback, uma falha no meio do deploy pode deixar recursos pela metade para limpar manualmente.

### Checklist

- [ ] `sam build` concluído sem erro (idealmente com `--use-container`).
- [ ] `sam deploy --guided` concluído com os parâmetros do meu ambiente.
- [ ] `samconfig.toml` gerado e revisado antes de versionar.
- [ ] Função conferida no console: código, variáveis de ambiente e VPC.
- [ ] Invocação de teste gravou os CSVs da Bronze no S3.

---

## Tema 07 · Glue Crawler da Bronze e primeiras consultas no Athena

### Objetivo

Catalogar os CSVs da Bronze no AWS Glue Data Catalog (database `bronze` + crawler) e consultar os dados com SQL no Athena — a base para as validações de qualidade do Tema 08 e para a Silver do Tema 09.

### Antes de começar

- CSVs da Bronze já gravados no S3 (Tema 06).
- Região `us-east-2` (Ohio) selecionada no console.

### Conceitos centrais

- **Para onde estamos indo (Silver):** melhorar a qualidade dos dados, converter para **Parquet** e trabalhar a **semântica** para facilitar o uso — resolver valores inconsistentes em dashboards e a dificuldade de entendimento dos dados por usuários de negócio. A Silver limpa, remove inconsistências e traduz nomes de objetos e colunas para um consumo mais amigável.
- **AWS Glue:** além de ETL com Spark (serverless), faz a **catalogação de dados** (equivalente a um Hive metastore): registro de tabelas e esquemas no Data Catalog.
- **Crawler:** examina o bucket S3, identifica arquivos e estrutura automaticamente e cria as tabelas no Data Catalog.
- **Athena:** consulta dados no S3 com SQL, usando o catálogo do Glue para saber onde estão as tabelas e quais são as colunas/tipos.

### Passo a passo — criar o database `bronze` no Glue

1. Acesse o **AWS Glue** e vá em **Data Catalog → Databases → Add database**.
2. **Nome do database:** `bronze`.
3. Objetivo: expor os dados do Data Lake para consumo no Athena.

### Passo a passo — ajustar o Lake Formation

Neste projeto **não se usa o Lake Formation** para controle de acesso, e sim permissões do **IAM**:

1. Acesse **AWS Lake Formation → Data Catalog Settings**.
2. Habilite:
   - *Use only IAM access control for new database*
   - *Use only IAM access control for new tables in new database*
3. Isso garante que o controle de acesso seja feito exclusivamente pelo IAM.

### Passo a passo — criar e rodar o crawler da Bronze

1. Em **Data Catalog → Crawlers → Create crawler**.
2. **Nome do crawler:** `alumart-bronze`.
3. **Fonte de dados:** caminho S3 `s3://<seu-bucket>/bronze/`.
4. **Permissões:** criar uma nova função IAM — `AWSGlueServiceRole-alumart-crawler`.
5. **Database de destino:** `bronze`.
6. **Agendamento:** **sob demanda (On demand)**, para controle manual e evitar custos desnecessários.
7. Clique em **Run crawler** e aguarde a conclusão (no curso: **43 segundos para as 5 tabelas**).

> **Nota do projeto:** o histórico do repositório registra catalogação manual após um bloqueio no crawler — ou seja, o crawler é o caminho do curso, mas não é requisito lógico da transformação: o que a Silver precisa é das tabelas bronze catalogadas (o schema do catálogo participa da conversão de tipos) e do database `silver` criado.

### Passo a passo — configurar o Athena e testar

1. Pesquise **Athena** na barra de busca.
2. Na configuração inicial, defina o local no S3 para salvar os resultados das consultas: `s3://<seu-bucket>/athena-results/`.
3. No menu lateral esquerdo do Athena, confira se o catálogo, o database `bronze` e as tabelas com colunas e tipos já estão visíveis.
4. Teste uma consulta: clique nos três pontos ao lado do nome da tabela e escolha **"View table"**, ou rode direto:

   ```sql
   SELECT * FROM "bronze"."erp_fn_pgto" LIMIT 10;
   ```

### Resultado esperado

Database `bronze` com as cinco tabelas catalogadas, Athena configurado com pasta de resultados e a consulta de teste exibindo as linhas de pagamentos.

**Próximos passos (Tema 08):** explorar os dados no Athena, realizar as validações de qualidade e implementar essas validações em SQL no processo de transformação.

### Erros comuns

- **Athena sem local de resultados:** sem a pasta `athena-results/` configurada, nenhuma consulta roda.
- **Permissão negada no catálogo:** se o Lake Formation estiver controlando o acesso, as consultas falham mesmo com IAM correto. Confira os dois ajustes de "Use only IAM access control".
- **Crawler agendado sem querer:** agendamento automático roda (e cobra) sem você pedir. Neste projeto, sob demanda.
- **Tabela catalogada com tipo errado:** o crawler infere tipos do CSV; datas podem virar `string` (Tema 08). Não é erro do crawler — é o dado bruto sendo bruto.

### Checklist

- [ ] Database `bronze` criado no Glue Data Catalog.
- [ ] Lake Formation configurado para controle só por IAM.
- [ ] Crawler `alumart-bronze` criado (sob demanda) e executado com sucesso.
- [ ] Athena configurado com `athena-results/` e consulta de teste retornando linhas.

---

## Tema 08 · Análise exploratória e governança: qualidade de dados na Bronze

### Objetivo

Inspecionar a Bronze no Athena, mapear os problemas de qualidade por categoria e definir as regras que a Silver vai implementar. Dados ruins são piores que a ausência de dados: geram **falsa confiança** e decisões prejudiciais. Governança aqui é garantir consistência, integridade e validade antes de qualquer dashboard.

### Antes de começar

- Bronze catalogada e consultável no Athena (Tema 07).
- As cinco tabelas e suas chaves em mente (tabela do início deste documento).

### Conceito central: as seis categorias de qualidade

| Categoria | O que verificar | Exemplo neste projeto |
|---|---|---|
| **Completude** | Campos obrigatórios não vazios/nulos | E-mail de cliente nulo |
| **Unicidade** | Sem duplicados; chaves primárias para deduplicação | Pedidos duplicados por reprocessamento |
| **Validade** | Valores dentro do domínio e do formato esperados | Quantidade negativa, status fora do domínio |
| **Integridade referencial** | Relações entre tabelas sem registros órfãos | Item de pedido de produto inexistente |
| **Consistência** | Dados relacionados coerentes entre si | Total da venda = soma dos itens |
| **Temporalidade** | Datas válidas e que fazem sentido no tempo | Venda futura indevida, data como `string` |

No Data Lake não há restrição de banco (FK, CHECK) barrando o dado ruim: há **validação** — e é isso que este tema faz, consulta a consulta.

### Passo a passo — inspecionar colunas e tipos

1. Analise as colunas das tabelas no Athena procurando tipos inadequados.
2. Exemplo encontrado: campo de data de pagamento como **`string`** em vez de **`date`**. Converter para `date` importa para particionamento e para o uso em ferramentas de visualização.
3. Mapeamento dos campos de data feito no curso:

   | Tabela | Campo | Tipo atual | Tipo correto |
   |---|---|---|---|
   | `erp_ov_cabe` | `dt_ov` | string | date |
   | `erp_fn_pgto` | `dt_pgto` | string | date |

   Campos de data como string são uma **criticidade média** que exige conversão na Silver.

### Passo a passo — checagens de duplicidade (unicidade)

Checagem simples, comparando total × distintos da chave:

```sql
SELECT COUNT(*) AS total,
       COUNT(DISTINCT nr_ov) AS distintos
FROM bronze.erp_ov_cabe;
-- Resultado no curso: total 2500, distintos 500 → fator de duplicação de 5x.
```

Para tabelas de **chave composta**, a unicidade combina os campos da chave:

```sql
SELECT COUNT(*) AS total,
       COUNT(DISTINCT id_pgto) AS distintos,
       COUNT(DISTINCT CONCAT(CAST(nr_ov AS VARCHAR), '-',
                             CAST(nr_parcela AS VARCHAR))) AS distintos_ov_parcela
FROM bronze.erp_fn_pgto;
```

Sumarizando as duplicidades de todas as tabelas de uma vez:

```sql
SELECT 'erp_hp_clie' AS tabela, COUNT(*) AS total, COUNT(DISTINCT cod_clie) AS unicos FROM bronze.erp_hp_clie
UNION ALL SELECT 'erp_it_prod', COUNT(*), COUNT(DISTINCT cod_prod) FROM bronze.erp_it_prod
-- ... e assim por diante para as outras tabelas
```

**Diagnóstico do curso:** duplicação sistêmica (fator de 5x) causada por **reprocessamento** — múltiplos arquivos com o mesmo conteúdo gerados na Bronze (evidência: 5 arquivos por prefixo em `bronze/*/`, todos com timestamp diferente e mesmo conteúdo). É a consequência direta da extração full do Tema 05: cada execução grava um CSV novo sem apagar o anterior. A correção é **deduplicar na Silver** pelas chaves primárias.

> **Custo do Athena:** cobrado pela quantidade de dados varridos (**US$ 5 por TB varrido**, referência do curso). Particionamento reduz custo e acelera consultas — mais um motivo para a Silver/Gold serem Parquet particionado, e não CSV solto.

### Passo a passo — consolidar checagens em uma consulta (produtos)

Várias checagens de qualidade em uma única execução:

```sql
SELECT COUNT(*) AS total,
       COUNT(DISTINCT cod_prod) AS distintos,
       SUM(CASE WHEN ds_prod IS NULL OR ds_prod = '' THEN 1 ELSE 0 END) AS nome_nulo,
       SUM(CASE WHEN vl_preco IS NULL THEN 1 ELSE 0 END) AS preco_nulo,
       SUM(CASE WHEN vl_custo IS NULL THEN 1 ELSE 0 END) AS custo_nulo,
       SUM(CASE WHEN qt_estq < 0 THEN 1 ELSE 0 END) AS estoque_negativo,
       SUM(CASE WHEN vl_preco < vl_custo THEN 1 ELSE 0 END) AS preco_menor_custo,
       SUM(CASE WHEN st_ativo NOT IN (0, 1) THEN 1 ELSE 0 END) AS st_invalido
FROM bronze.erp_it_prod;
```

### Passo a passo — usar um assistente de IA sem perder o controle

Assistentes de IA podem acelerar a análise de qualidade — desde que o prompt seja refinado, especificando o **database** e a **engine** (AWS Athena). Prompt refinado usado no curso:

```md
Você é um engenheiro de dados especialista, que deve realizar uma análise
exploratória nos dados do datalake alumart disponíveis no database bronze
no AWS ATHENA na conta AWS e deve identificar problemas de qualidade nos
dados. Sejam de campos com tipos indevidos ou problemas de:

Completude, Unicidade, Validade, Integridade referencial, Consistência,
Temporalidade.

Retorne um relatório trazendo as informações organizadas por criticidade e
a referência para que eu possa validar as informações do relatório.
```

O assistente executa múltiplas consultas no Athena e devolve o relatório por criticidade. **Valide cada achado com a consulta de referência** antes de transformar em regra — o relatório é hipótese, a consulta é a prova.

### Passo a passo — domínios, integridade e validade

**Padronizar domínios** (pagamento e status): variações de grafia como `Boleto`/`boleto` exigem normalização. Primeiro inspecione os valores distintos:

```sql
SELECT cd_pgto, COUNT(*) AS total
FROM bronze.erp_ov_cabe
GROUP BY cd_pgto
ORDER BY total DESC;
```

**Integridade referencial** — itens órfãos (produto que não existe no cadastro):

```sql
SELECT i.nr_ov, i.cod_prod, i.qt_item, i.vl_unit
FROM bronze.erp_ov_item i
WHERE NOT EXISTS (SELECT 1 FROM bronze.erp_it_prod p WHERE p.cod_prod = i.cod_prod)
LIMIT 50;
```

**Validade** — quantidades negativas ou nulas e valores unitários inconsistentes:

```sql
SELECT nr_ov, cod_prod, qt_item, vl_unit, vl_tot_item
FROM bronze.erp_ov_item
WHERE qt_item IS NULL OR qt_item <= 0
GROUP BY nr_ov, cod_prod, qt_item, vl_unit, vl_tot_item;
```

**Formato com expressão regular** — e-mails inválidos (o mesmo raciocínio vale para CPF/CNPJ):

```sql
SELECT cod_clie, nm_clie, ds_email
FROM bronze.erp_hp_clie
WHERE ds_email IS NOT NULL
  AND NOT REGEXP_LIKE(ds_email, '^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')
GROUP BY cod_clie, nm_clie, ds_email;
```

### Resultado esperado — recomendações e decisão

As recomendações consolidadas do tema:

1. Implementar **deduplicação** pelas chaves primárias.
2. **Normalizar domínios** (status, canal, forma de pagamento, categoria).
3. **Converter tipos** (datas `string` → `date`, numéricos).
4. **Investigar inconsistências com a área de negócio** antes de decidir sozinho.
5. **Decisão:** não passar registros inválidos para a camada Silver, garantindo 100% de consistência do que entra. O próximo passo é implementar essas regras em uma AWS Lambda (Tema 09).

### Erros comuns

- **Confundir duplicação com dado novo:** total muito maior que distintos na chave = reprocessamento até prova em contrário. Confira os arquivos no prefixo do S3 antes de culpar a origem.
- **Aceitar o relatório da IA sem validar:** exija a consulta de referência de cada achado e rode você mesmo.
- **Corrigir domínio sem olhar os distintos:** normalizar `Boleto`/`boleto` sem listar todos os valores esconde o `BOLETO ` com espaço e o `bol.` abreviado.
- **Varrer a Bronze inteira a toda hora:** Athena cobra por dado varrido. CSV sem partição é o formato mais caro de consultar — valide com critério e migre logo para Parquet particionado.

### Checklist

- [ ] Sei as seis categorias de qualidade e um exemplo de cada neste projeto.
- [ ] Rodei a checagem total × distintos e sei explicar o fator de duplicação.
- [ ] Mapeei os campos de data `string` que viram `date` na Silver.
- [ ] Inspecionei domínios (status/canal/pagamento) e itens órfãos.
- [ ] Validei e-mails com regex e sei as cinco recomendações finais.

---

## Tema 09 · Criando a Lambda da Silver (qualidade + Parquet)

### Objetivo

Implementar a Lambda que transforma Bronze → Silver garantindo qualidade: deduplicação, conversão de tipos e datas, padronização de domínios, validações de formato, flags, nomes de negócio e saída em Parquet catalogada no Glue. O desenvolvimento no curso foi assistido por IA ("Cloud Code", nas anotações).

### Antes de começar

- Regras de qualidade definidas no Tema 08.
- Tabelas bronze catalogadas no Glue (o schema do catálogo participa da conversão de tipos) e database `silver` criado.
- Layer pandas + pyarrow disponível (declarada no `template.yaml`, Tema 05).

### Conceitos centrais — persona e stack

- **Persona (para o assistente de IA):** engenheiro de dados especialista, responsável pela camada Silver, focado em código limpo, reutilizável e performático; deve usar a memória para contextualização do projeto e dos problemas de qualidade mapeados na Bronze.
- **Stack:** AWS via MCP, Python, Pandas, Parquet, AWS Lambda, Lambda Layers, AWS Athena.

### Conceitos centrais — princípios de código (config-first)

1. **Config-first, não script-first:** uma única Lambda Silver parametrizável. As diferenças entre tabelas são gerenciadas por um dicionário de configuração (`TABLE_CONFIG`), não por scripts separados. Novas regras entram como chaves no config da tabela. No código final, essa configuração é versionada em `lambda_transform_silver/table_config.json` e carregada por `config.py`.
2. **Remover linha é último recurso:**
   1. Nullificar o campo inválido e manter a linha.
   2. Marcar com flag booleana na própria linha.
   3. Remover a linha apenas se for estruturalmente inútil — e a remoção deve ser documentada no código.
3. **Validação cross-table não é responsabilidade de um único Lambda:** inconsistências que exigem JOIN entre tabelas viram uma coluna flag na Silver (ex.: `flag_sem_pgto: bool`). A resolução final ocorre na Gold.
4. **Falhas silenciosas são proibidas:** transformação que não pode ser aplicada resulta em `pd.NA` no campo, nunca em exceção — e a Lambda **loga a contagem** de valores não convertidos.
5. **Processamento incremental:** ler apenas os dados novos da Bronze. Para tabelas com campo de data relevante, particionar por `YEAR/MONTH`. No código, a Silver seleciona os arquivos cujo nome contém a **data UTC do dia anterior (D−1)** — ou seja, uma extração feita hoje só é consumida pela Silver de amanhã, e o evento não permite substituir a data de referência (sem backfill parametrizado).
6. **Caminho de saída:** `silver/{tabela}/{particionamento}/nome_tabela_{ts}.parquet` (ex.: `silver/clientes/.../clientes_{ts}.parquet`).

### Passo a passo — a estrutura do `TABLE_CONFIG`

Um dicionário por tabela define as regras de transformação e validação:

| Chave | Para que serve |
|---|---|
| `output_name` | Nome de negócio da tabela na Silver (ex.: `erp_hp_clie` → `clientes`) |
| `pk_cols` | Chaves primárias para deduplicação |
| `date_cols` | Colunas de data para conversão |
| `col_mappings` | Renomeação de colunas e normalização de domínio (ex.: `"cd_status": {"pago": "PAGO", "Pago": "PAGO"}`, com fallback para `.str.upper()`) |
| `drop_null_fk` | Colunas FK em que a linha é removida se nula/vazia |
| `validity_filters` | Filtros numéricos para remover linhas (ex.: `{"col": "qtd", "op": ">", "val": 0}`) |
| `format_validations` | Validações de formato que nullificam o campo (ex.: `{"col": "email", "type": "email"}`) |
| `cross_table_flags` | Checks entre tabelas que adicionam colunas flag |
| `computed_flags` | Flags calculadas dentro da própria tabela |
| `partition_col` | Coluna de particionamento da saída |
| `log_dedup` | Registro da deduplicação no log de qualidade |

A ordem de processamento das tabelas importa (verificações cross-table usam o cache do que já foi processado): no `table_config.json`, `processing_order` é clientes → produtos → pagamentos → pedidos → itens.

### Passo a passo — o fluxo de tratamento (ordem das regras)

Conforme o `README.md` do projeto e `transforms.py`:

1. Leitura e concatenação dos CSVs de D−1.
2. Conversão de tipos a partir do schema bronze do catálogo (`apply_schema_casts_from_bronze`).
3. Renomeações e normalização de domínios (`apply_col_mappings`) — **antes** de qualquer validação.
4. Deduplicação pelas chaves configuradas (`apply_dedup`).
5. Remoção de referências nulas (`apply_drop_null_fk`) e validação de formatos (`apply_format_validations` — e-mail, CPF/CNPJ; validar formato não comprova existência nem regularidade cadastral do documento).
6. Conversão de datas (`apply_date_conversions`; formatos aceitos no código: `%Y-%m-%d`, `%d/%m/%Y`, `%d-%m-%Y`, `%Y%m%d`).
7. Cálculo de flags, inclusive verificações entre tabelas (`apply_cross_table_flags`, `apply_computed_flags`).
8. Filtros de validade (`apply_validity_filters`) e escrita em **Parquet com compressão Snappy**.
9. Registro das tabelas e partições no Glue (`catalog.py`).

### Passo a passo — métricas obrigatórias do handler

O handler retorna um dicionário com métricas **por tabela** processada:

- `rows_bronze` — total lido;
- `rows_after_dedup` — após a deduplicação;
- `rows_removed_fk` — removidos por FK nula;
- `rows_removed_filter` — removidos pelos `validity_filters`;
- `fields_nullified` — campos nullificados pelas `format_validations`;
- `date_parse_failures` — valores de data que viraram `pd.NA`;
- `s3_key` — caminho do arquivo Silver gerado.

Cada tabela pode retornar status `ok`, `no_data` ou `error`.

> **Armadilha registrada no projeto:** o status HTTP 200 da Silver **não garante** o sucesso de todas as tabelas. Ler `body.tables` faz parte da validação — sempre.

### Passo a passo — log de qualidade de dados (obrigatório)

Toda linha removida ou campo nullificado é registrado em um arquivo de log no Data Lake:

- **Destino:** `silver/data_quality_log/{tabela}/{tabela}_{timestamp}.parquet`
- **Schema obrigatório:** `table_name`, `run_timestamp`, `source_s3_key`, `row_original` (JSON da linha original), `validation_step`, `field_name`, `field_value`, `action_taken` (`"row_removed"` ou `"field_nullified"`).
- **Regras:** o log **nunca** pode bloquear a escrita da Silver e deve ser consultável via Athena.

### Passo a passo — tratamento semântico e renomeações

A Silver usa **nomes de negócio**, não nomes técnicos do ERP:

- **Renomeação de tabelas:** controlada por `output_name` no config — `erp_hp_clie` → `clientes`, `erp_it_prod` → `produtos`, `erp_ov_cabe` → `pedidos`, `erp_ov_item` → `itens_pedido`, `erp_fn_pgto` → `pagamentos`.
- **Renomeação de colunas:** controlada por `col_mappings` (`{original: novo}`).
- **Regras semânticas obrigatórias:** `col_mappings` é aplicado **antes** de qualquer validação; `pk_cols` e `date_cols` usam os nomes **pós-mapeamento**; e o `row_original` do log de qualidade grava a linha já com os nomes Silver.

### Código — invocação manual da Silver

```bash
aws lambda invoke --function-name lambda_transform_silver \
  --cli-binary-format raw-in-base64-out --payload '{}' silver-result.json
```

(Lembre: ela depende da existência de arquivos da Bronze com a data de D−1 no nome.)

### Resultado esperado

Cinco tabelas Silver em Parquet (`clientes`, `produtos`, `pedidos`, `itens_pedido`, `pagamentos`), catalogadas no database `silver`, com métricas por tabela no retorno, log de qualidade gravado e nenhuma linha removida sem registro.

### Erros comuns

- **Rodar a Silver no mesmo dia da extração e achar que quebrou:** ela lê D−1 por desenho. `no_data` hoje pode ser só o calendário.
- **Confiar no HTTP 200:** confira `body.tables` tabela a tabela.
- **Remover linha como primeira opção:** a ordem é nullificar → flag → remover (documentado). Remoção silenciosa destrói a rastreabilidade.
- **Acúmulo de arquivos Silver:** a escrita adiciona arquivos com timestamp sem apagar os anteriores. Isso preserva execuções, mas ler o prefixo inteiro depois pode **repetir registros** entre cargas — a deduplicação da leitura seguinte precisa dar conta disso.
- **Catálogo bronze ausente ou incompatível:** o schema do Glue participa da conversão de tipos; sem ele, o processamento pode parar.
- **Data inválida na coluna de particionamento:** pode ficar fora dos grupos gravados — confira `date_parse_failures` nas métricas.

### Checklist

- [ ] Sei explicar config-first e onde mora o `table_config.json`.
- [ ] Sei a ordem nullificar → flag → remover e o porquê.
- [ ] Sei as métricas obrigatórias do handler e a armadilha do HTTP 200.
- [ ] Sei o destino e o schema do log de qualidade.
- [ ] Sei os cinco nomes de negócio da Silver e a regra de renomeação antes da validação.
- [ ] Invoquei a Silver e conferi `body.tables`, Parquets e catálogo.

---

## Tema 10 · Modelando a Gold (esquema estrela)

### Objetivo

Transformar a Silver em modelo dimensional — fato de vendas, fato de inventário e dimensões — partindo das perguntas de negócio, e entender como a Lambda Gold constrói cada tabela.

### Antes de começar

- Silver pronta e catalogada (Tema 09).
- Documento de modelagem detalhada em mãos: [`lambda_transform_gold/gold_model.md`](lambda_transform_gold/gold_model.md) (reconhecimento da Silver, star schema, linhagem, scripts CTAS para Athena e respostas às 7 perguntas). Este tema resume o raciocínio; o detalhe de colunas mora lá.

### Passo a passo — começar pelas perguntas de negócio

A modelagem nasce das perguntas, não das tabelas. As perguntas mapeadas no curso:

1. **Como evoluíram as receitas ao longo do tempo?** Precisa das datas dos pedidos, dos valores e de segmentação por períodos.
2. **Qual canal de venda está crescendo ou caindo?** Precisa do canal vinculado a cada venda e da evolução segmentada por canal.
3. **Quais produtos geram mais receita?** Precisa de quais produtos estão em quais pedidos, dos valores de venda e de agregações por produto.
4. **Quais clientes geram mais receita?** Precisa dos valores das vendas e de quem são os clientes envolvidos na maior parte dos pedidos.
5. **Existe sazonalidade?** Momentos em que ocorrem naturalmente compras maiores (férias, Black Friday). Serve para planejar campanhas em períodos baixos e preparar o estoque para picos de demanda.
6. **Quais meses e trimestres vendem mais?** Precisa das datas das vendas e de agrupamento por mês e trimestre.
7. (No `gold_model.md` há ainda a sétima: **fins de semana vendem mais que dias úteis?** — com detalhamento por dia da semana.)

### Passo a passo — a dimensão de tempo

Um script preenche os atributos derivados de cada data:

- se a data é **feriado**;
- se é **fim de semana**;
- a qual **dia da semana** pertence;
- a qual **trimestre** do ano pertence.

É essa dimensão que permite responder sazonalidade, mês/trimestre e fim de semana sem recalcular calendário em cada consulta.

### Passo a passo — métricas e granularidade do fato

O fato representa o **evento a ser medido**. A métrica central é a **receita líquida**, desdobrada em:

- receita por canal (canal crescendo ou caindo);
- receita por produto;
- receita por cliente;
- receita por data;
- receita por dia da semana.

A granularidade é o **nível do item de pedido**, considerando pedidos com `cd_status` igual a `pago` (domínio já padronizado na Silver).

### Passo a passo — planejar e construir as dimensões

Dimensões planejadas a partir da Silver:

- **Dimensão de data/tempo**, com campo para identificar fim de semana;
- **Dimensão de canal**;
- **Dimensão de produto**;
- **Dimensão de cliente**;
- dados de **nacionalidade**, quando pertinentes às análises.

Construção e consolidação:

- **Cliente:** dados de cliente e vendas por cliente a partir da tabela `clientes` como base da dimensão de cliente.
- **Produto:** a partir da tabela `produtos`.
- **Canal:** a partir da coluna de canal de venda da tabela `pedidos`, com `DISTINCT`.
- **Data:** a partir da tabela `pedidos`, gerando a data do evento (parte de data de `dt_pagto`, nas anotações originais).

### Passo a passo — chaves naturais × surrogate keys

- **Chaves naturais:** chaves primárias do sistema de origem, usadas para deduplicação (ex.: `cod_clie`, `cod_prod`).
- **Surrogate keys:** chaves artificiais criadas para o ambiente analítico (`customer_key`, `product_key`, `date_key`), otimizando JOINs e refletindo a visão de negócio.

### Passo a passo — métricas derivadas

Métricas derivadas são calculadas a partir dos dados granulares, já no fato:

- **Receita líquida:** `valor_total_item − desconto_item`.
- **Frete rateado:** `valor_frete × (valor_item / valor_total_pedido)` — o frete do pedido distribuído entre os itens proporcionalmente ao valor de cada um.

### O esquema estrela resultante

```text
                    dim_date
                        │
   dim_customers ── fact_sales ── dim_products
                        │
                   dim_channels

   fact_inventory  (fato separado, snapshots diários)
```

- **Fato Vendas** (`fact_sales`) cercado por cliente, data, produto, pagamento e canal — nas anotações originais: `DIM_Cliente`, `DIM_Data`, `DIM_Produto`, `DIM_Pagamento`, `DIM_Canal`.
- **Fato Inventário** (`fact_inventory`) separado, para analisar movimentos de produtos ao longo do tempo com **snapshots diários** (análise histórica de estoque).

No código final (`lambda_transform_gold/transforms.py`), as tabelas construídas são:

| Tabela Gold | Fontes Silver | Partição | Política de carga |
|---|---|---|---|
| `dim_date` | geração no builder | — | Substituição (full replace) |
| `dim_customers` | `clientes` | — | Substituição |
| `dim_products` | `produtos` | — | Substituição |
| `dim_channels` | `pedidos` | — | Substituição |
| `fact_sales` | `pedidos`, `itens_pedido`, `produtos` | `order_year_month` | Substituição |
| `fact_inventory` | `produtos` | `snapshot_year_month` | **Append** (mantém partições anteriores) |

Detalhes que importam:

- Cada invocação da Lambda Gold processa **uma única tabela** (o nome vai no payload) — repita a invocação para cada tabela necessária, após verificar as fontes.
- **Não há SCD tipo 2** neste projeto: dimensão é substituída, sem histórico de versões.
- A substituição pode **apagar objetos anteriores** do prefixo de destino; o append do inventário **não comprova idempotência** de reexecuções (rodar duas vezes pode duplicar o snapshot).

### Código — invocar a Gold, uma tabela por vez

```bash
aws lambda invoke --function-name lambda_transform_gold \
  --cli-binary-format raw-in-base64-out \
  --payload '{"table":"dim_customers"}' gold-result.json
```

A Gold retorna tabela, linhas gravadas, objetos e partições — confira esse retorno a cada invocação.

### Resultado esperado

Esquema estrela gravado em Parquet na Gold e catalogado no database `gold`, com `fact_sales` particionado por `order_year_month` e `fact_inventory` acumulando snapshots por `snapshot_year_month`.

### Erros comuns

- **Modelar a partir das tabelas, não das perguntas:** fato sem pergunta vira tabela que ninguém consulta. Comece sempre pelas perguntas de negócio.
- **Confundir chave natural com surrogate key:** a natural deduplica e rastreia a origem; a surrogate é a chave do JOIN analítico.
- **Invocar a Gold uma vez e esperar tudo pronto:** é uma tabela por invocação. Dimensões antes do fato, para o JOIN encontrar as chaves.
- **Reexecutar o inventário sem pensar:** append sem idempotência duplica snapshot. Confira as partições antes de rodar de novo.
- **Esperar histórico de dimensão (SCD2):** não existe aqui. Se o negócio precisar de "categoria do produto na época da venda", isso é evolução do modelo, não comportamento atual.

### Checklist

- [ ] Sei as perguntas de negócio e o que cada uma exige do modelo.
- [ ] Sei os atributos derivados da dimensão de tempo.
- [ ] Sei a granularidade do `fact_sales` e o filtro de status pago.
- [ ] Sei diferenciar chave natural de surrogate key.
- [ ] Sei calcular receita líquida e frete rateado.
- [ ] Sei as seis tabelas Gold, suas fontes, partições e políticas de carga.
- [ ] Consultei o `gold_model.md` para o detalhe de colunas e os CTAS.

---

## Tema 11 · Respondendo às perguntas de negócio: views e Jupyter Notebook

### Objetivo

Responder às perguntas do Tema 10 com views no Athena sobre o esquema estrela e com análise exploratória em Jupyter Notebook (PyAthena + gráficos).

### Antes de começar

- Gold catalogada no database `gold` (Tema 10).
- Athena configurado (Tema 07); para o notebook, Python com `pandas`, `plotly` e `pyathena`.

### Conceito central: views para perguntas de negócio

Views facilitam consultar dados agrupados **sem criar novas tabelas de fatos**: são consultas nomeadas sobre `fact_sales` + dimensões, com agrupamentos específicos por pergunta. Boa prática de nomenclatura: prefixar views com **`vw_`** (ex.: `vw_fact_product_performance`) para facilitar a identificação.

### Código — view de desempenho por produto

Une `fact_sales` com as dimensões de produto e data, agregando indicadores por produto (e canal, na descrição original):

```sql
CREATE OR REPLACE VIEW gold.vw_fact_product_performance AS
SELECT
    d.year,
    d.month,
    p.product_key,
    p.ds_prod,
    p.cd_categ,
    p.ds_categ,
    COUNT(DISTINCT s.nr_ov)      AS qt_pedidos,
    SUM(s.qt_item)               AS qt_itens_vendidos,
    SUM(s.vl_tot_item)           AS vl_receita_bruta,
    SUM(s.vl_desc_item)          AS vl_desconto_total,
    SUM(s.vl_receita_liquida)    AS vl_receita_liquida,
    SUM(s.vl_frete_rateado)      AS vl_frete_rateado,
    SUM(s.vl_receita_liquida)
        / NULLIF(COUNT(DISTINCT s.nr_ov), 0) AS ticket_medio_pedido,
    SUM(s.vl_receita_liquida)
        / NULLIF(COUNT(DISTINCT s.nr_ov), 0) AS ticket_medio_item,
    SUM(s.vl_receita_liquida)
        - SUM(p.vl_custo * s.qt_item) AS margem_bruta
FROM gold.fact_sales s
JOIN gold.dim_product p ON s.product_key = p.product_key
JOIN gold.dim_date d ON s.date_key = d.date_key
GROUP BY d.year, d.month,
    p.product_key, p.ds_prod,
    p.cd_categ, p.ds_categ;
```

> **Confirmado no curso:** o nome final oficial é `gold.vw_fact_product_performance` (a forma sem `vw_` aparece antes da padronização), a dimensão é `dim_product` no singular e `ticket_medio_item` é definido como `vl_receita_liquida ÷ qt_pedidos` — mesma fórmula documentada para `ticket_medio_pedido`, como no SQL acima.

### Código — view de desempenho por canal

Une fato, dimensão de canal e dimensão de data, agrupando por data e canal:

```sql
CREATE OR REPLACE VIEW gold.vw_fact_channel_performance AS
SELECT
    d.year,
    d.month,
    c.cd_canal,
    c.ds_canal,
    COUNT(DISTINCT s.nr_ov)          AS qt_pedidos,
    SUM(s.qt_item)                   AS qt_itens_vendidos,
    COUNT(DISTINCT s.customer_key)   AS qt_clientes_unicos,
    SUM(s.vl_tot_item)               AS vl_receita_bruta,
    SUM(s.vl_desc_item)              AS vl_desconto_total,
    SUM(s.vl_receita_liquida)        AS vl_receita_liquida,
    SUM(s.vl_frete_rateado)          AS vl_frete_rateado,
    SUM(s.vl_receita_liquida) / NULLIF(COUNT(DISTINCT s.nr_ov), 0) AS ticket_medio_pedido,
    SUM(s.vl_desc_item) / NULLIF(SUM(s.vl_tot_item), 0)  AS pct_desconto
FROM gold.fact_sales s
JOIN gold.dim_canal c ON s.cd_canal = c.cd_canal
JOIN gold.dim_date d ON s.date_key = d.date_key
GROUP BY d.year, d.month,
    c.cd_canal, c.ds_canal;
```

> **Confirmado no curso:** a dimensão de canal oficial é `gold.dim_canal` (português, singular), como nos builders e chaves da Gold. Se o seu ambiente catalogou outro nome, `SHOW TABLES IN gold;` resolve em segundos.

### Código — explorando as views no Athena

Desempenho por canal (resultado do curso: visão clara de canais como **Website** e **WhatsApp** com aumento de pedidos entre 2023 e 2024):

```sql
SELECT
    year                    AS ano,
    cd_canal,
    ds_canal,
    SUM(qt_pedidos)         AS pedidos,
    ROUND(SUM(vl_receita_liquida), 2) AS receita
FROM gold.vw_fact_channel_performance
GROUP BY year, cd_canal, ds_canal
ORDER BY ano, receita DESC;
```

Ranking de clientes por receita (resultado do curso: top 10 liderado por um cliente de MG com 12 pedidos e cerca de R$ 285 mil em receita):

```sql
SELECT
    c.nm_clie,
    c.tp_pessoa,
    c.cd_uf,
    COUNT(DISTINCT f.nr_ov)         AS pedidos,
    ROUND(SUM(f.vl_receita_liquida), 2) AS receita
FROM gold.fact_sales f
JOIN gold.dim_customers c ON f.customer_key = c.customer_key
GROUP BY c.nm_clie, c.tp_pessoa, c.cd_uf
ORDER BY receita DESC
LIMIT 10;
```

### Passo a passo — análise no Jupyter Notebook

Para análises mais aprofundadas, documentação e visualização, o curso usa Jupyter Notebook conectado ao Athena via **PyAthena**:

```python
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from pathlib import Path
import re
from pyathena import connect

conn = connect(
    s3_staging_dir="s3://<seu-bucket>/athena-results/",
    region_name="us-east-2",
)
```

**KPIs globais da empresa** — big numbers de abertura da análise:

```python
sql_kpi = """
SELECT
    COUNT(DISTINCT f.nr_ov)             AS total_pedidos,
    COUNT(DISTINCT f.customer_key)      AS total_clientes,
    COUNT(DISTINCT f.product_key)       AS total_produtos,
    ROUND(SUM(f.vl_receita_liquida), 2) AS receita_total,
    ROUND(AVG(f.vl_receita_liquida), 2) AS ticket_medio,
    ROUND(SUM(f.vl_receita_liquida)
        / COUNT(DISTINCT f.nr_ov), 2)   AS receita_por_pedido,
    MIN(d.full_date)                    AS primeira_venda,
    MAX(d.full_date)                    AS ultima_venda
FROM gold.fact_sales f
JOIN gold.dim_date d ON f.date_key = d.date_key
"""
```

Resultado anotado: cards com **receita total de R$ 4 milhões, 368 pedidos, 50 clientes únicos**, entre outros.

> **Cuidado com o "ticket médio" acima:** `AVG(vl_receita_liquida)` é a média por **linha do fato** (item de pedido), enquanto `receita_por_pedido` divide pelo número de pedidos. São métricas diferentes com nomes parecidos — confira qual a pergunta pede antes de apresentar o número.

**Evolução da receita e variação por canal:**

```python
sql_fat = """
SELECT
    d.year AS ano,
    d.month AS mes,
    ROUND(SUM(f.vl_receita_liquida), 2) AS receita
FROM gold.fact_sales f
JOIN gold.dim_date d ON f.date_key = d.date_key
GROUP BY d.year, d.month
ORDER BY ano, mes
"""
```

Resultado anotado: gráficos com picos e quedas de receita; **todos os canais aumentaram entre 2023 e 2024**, com **Mobile** apresentando a maior variação positiva.

**Performance por produto e clientes:** top 15 produtos por receita e quantidade vendida (no curso: **Galaxy S24 Ultra** liderando em receita e **Brastemp** em quantidade), além da tabela de top clientes.

### Resultado esperado

Views criadas e consultáveis no Athena respondendo canal, produto e cliente; notebook conectado via PyAthena exibindo KPIs globais, evolução mensal da receita e rankings de produtos/clientes.

### Erros comuns

- **Nome de tabela/view divergente do catálogo:** `dim_canal` × `dim_channels`, view sem `vw_`. Confira com `SHOW TABLES IN gold;` antes de depurar o SQL.
- **Divisão por zero no ticket médio:** sempre `NULLIF(COUNT(...), 0)` no denominador, como nas views acima.
- **Ticket médio por item × por pedido:** média da linha do fato não é ticket do pedido. Nomeie a métrica pelo denominador.
- **`s3_staging_dir` apontando para bucket de outro ambiente:** o PyAthena grava resultados ali; use o `athena-results/` do seu bucket.
- **View não é tabela:** view não materializa nada; cada consulta revarre o fato. Para consumo pesado e repetido, avalie materializar.

### Checklist

- [ ] Criei as views de produto e canal com prefixo `vw_`.
- [ ] Consultei desempenho por canal e ranking de clientes no Athena.
- [ ] Conectei o notebook via PyAthena no meu bucket/região.
- [ ] Rodei os KPIs globais e a evolução mensal da receita.
- [ ] Sei diferenciar ticket médio por item de receita por pedido.

---

## Tema 12 · Orquestração com Step Functions e agendamento no EventBridge

### Objetivo

Parar de executar cada etapa na mão: orquestrar as Lambdas com AWS Step Functions (dependências e fluxo visual) e agendar a execução com o Amazon EventBridge Scheduler.

### Antes de começar

- As três Lambdas implantadas e testadas isoladamente (Temas 06, 09 e 10).
- Clareza da ordem do pipeline: Extract (Bronze) → Silver → Gold (uma invocação por tabela), lembrando que a Silver lê arquivos de D−1.

### Conceito central: por que orquestrar

- **Problema sem orquestração:** execução manual de cada etapa no console (Lambda, Glue Crawler, Athena). Processo complexo, trabalhoso, propenso a erros e inviável para atualizações automáticas e frequentes.
- **Benefícios:** automação das etapas, dependências lógicas entre tarefas, fluxo lógico de execução, monitoramento de falhas e erros, observabilidade centralizada e visual.
- **Objetivos:** garantir **automação, execução estável e observabilidade** — pilares do ambiente de dados.
- **Opções na AWS:** AWS Step Functions, Apache Airflow (em EC2), entre outros. O curso usa Step Functions.

### Conceito central: AWS Step Functions

- Serviço para integrar praticamente todos os serviços do ecossistema AWS.
- Funciona como uma **máquina de estados** que define o fluxo lógico de execução.
- Capacidades: controle de execuções **síncronas e assíncronas**, fluxos de **decisão**, espera pela conclusão de um estado para iniciar o próximo, **interface visual** de acompanhamento passo a passo, monitoramento de tempos e geração de logs.
- **Custo:** nível gratuito generoso (cerca de **um milhão de transições de estado gratuitas** — verificar o Free Tier vigente).
- **Construção do fluxo:** pode ser definido por arquivo **JSON** ou pela **interface visual** (abordagem do curso, para facilitar o primeiro contato). Mesmo usando a interface visual, o JSON é gerado — o que permite **versionamento e CI/CD** do fluxo.

> **Desenho oficial confirmado no curso:** são duas máquinas Standard. **Ingestão:** Lambda de extração (Bronze) → StartCrawler da Bronze → Lambda da Silver (com payload de configurações de tabelas), chamando a Gold de forma síncrona. **Gold:** um único estado **Map** (INLINE) sobre a lista de tabelas — primeiro as dimensões (`dim_date`, `dim_customer`, `dim_product`, `dim_canal`, `dim_pagamento`), depois os fatos (`fact_sales`, `fact_inventory`) — invocando a Lambda da Gold por item, com paralelismo pelo Map e sem limite de concorrência explícito. Os estados Task têm **Retry** para exceções do Lambda (ServiceException, AwsLambdaException, SdkClientException, TooManyRequestsException) com `IntervalSeconds: 1`, `MaxAttempts: 3`, `BackoffRate: 2` e `JitterStrategy: FULL`; nenhum Catch foi mostrado. O `template.yaml` do projeto **não** declara as máquinas — não há orquestração completa versionada no repositório.

### Passo a passo — agendar com o EventBridge Scheduler

1. **Acessar o EventBridge Scheduler:** no console, busque por **"EventBridge"** e selecione **"Scheduler"**.
2. **Criar um agendamento:** clique em **"Create schedule"**.
3. **Nome e recorrência:** dê um nome (exemplo da aula: `"meia-noite"`) e escolha execução única ou recorrente. Para recorrente, defina a frequência com expressão **CRON** ou intervalo de tempo (ex.: `rate(24 hours)` para executar a cada 24 horas).
4. **Destino (Target):** especifique o serviço acionado — na aula, **Step Functions**, selecionando a máquina de estados de ingestão.
5. **Revisar e criar:** confira os detalhes e crie o agendamento. O EventBridge cria uma **função IAM** para poder invocar o serviço de destino.

### Código

Expressões de agendamento citadas:

```text
rate(24 hours)     # a cada 24 horas
cron(0 0 * * ? *)  # exemplo ilustrativo: todo dia à meia-noite (UTC)
```

> **Confirmado no curso:** o agendamento é via EventBridge Scheduler com expressão **`rate(24 hours)`** — não é cron de meia-noite; “meia-noite” é o nome do exemplo, com início à meia-noite do dia seguinte. O fuso escolhido não é nomeado na aula, então confira o fuso do seu Scheduler: ele interage com a leitura D−1 da Silver.

### Resultado esperado

Máquina de estados executando o pipeline na ordem certa, com acompanhamento visual, e agendamento recorrente disparando a máquina sem intervenção manual.

### Erros comuns

- **Agendar antes de testar manualmente:** orquestração amplifica erro — automatize só o que já funciona na mão, etapa por etapa.
- **Ignorar o D−1 da Silver no desenho do fluxo:** Extract e Silver no mesmo disparo não significam dado do dia na Silver; o calendário faz parte da arquitetura.
- **Esquecer de desligar o agendamento ao fim dos estudos:** schedule ativo continua executando (e cobrando) depois da aula. Desative/exclua junto com os demais recursos.
- **Fluxo só na interface visual, sem versionar:** baixe o JSON gerado e versione — sem isso, o pipeline não é reproduzível.

### Checklist

- [ ] Sei explicar o problema da execução manual e os três objetivos da orquestração.
- [ ] Sei o que é uma máquina de estados e o que o Step Functions controla.
- [ ] Criei (ou sei criar) o agendamento no EventBridge Scheduler apontando para a máquina de estados.
- [ ] Sei a diferença entre `rate(...)` e expressão CRON e o cuidado com fuso.
- [ ] Lembrei de desativar o agendamento ao encerrar os estudos.

---

## Tema 13 · Monitoramento com CloudWatch

### Objetivo

Usar o Amazon CloudWatch para enxergar o pipeline: logs das Lambdas, métricas de invocação/erro/duração, alarmes e um dashboard de acompanhamento.

### Antes de começar

- Pipeline executado pelo menos uma vez (para existirem logs e métricas).
- Acesso ao console na região `us-east-2`.

### Conceito central

O CloudWatch é o serviço da AWS para **gestão centralizada de logs, métricas e alarmes**. Integra eventos de log de serviços AWS e de fontes personalizadas. Funcionalidades principais anotadas:

- **Dashboards:** painéis personalizáveis para visualizar métricas e gráficos.
- **Alarmes:** observam métricas, aplicam regras e disparam alertas/ações (ex.: notificação por e-mail via **SNS**).
- **AI Operations:** recurso de IA para investigar problemas e antecipar análises.
- **GenAI observability:** identifica uso e observabilidade de IA generativa. (Nas anotações originais constava “GNI Observability”, erro da transcrição automática — não é nome de recurso.)
- **Log Management:** central para consultar e analisar logs.

### Passo a passo — explorar logs

1. Busque **"cloudwatch"** na barra de busca da AWS.
2. **Grupos de logs:** organizados por serviço (ex.: Lambda, DMS). Nem todos os serviços publicam logs automaticamente; alguns exigem habilitação.
3. Ao abrir um grupo de logs (ex.: o da Lambda de extração/Gold), veja as execuções e os detalhes dos logs gerados.
4. **Filtre** por serviço (`lambda`) e por nível de log (`INFO` ou `ERROR`).
5. Use os grupos de logs para **depurar** as funções: é aqui que aparecem os registros de contagem da extração, as métricas da Silver e os erros de permissão/conexão.

### Passo a passo — explorar métricas

1. No menu lateral, selecione **"All metrics"**.
2. As métricas são categorizadas por serviço (Events, Firehose, Glue, Lambda, RDS, Step Functions/States etc.) e por uso (Usage). Serviços AWS publicam métricas **automaticamente**.
3. Exemplo de análise: **erros (Errors)** e **invocações (Invocations)** de uma Lambda (ex.: a de extração da Bronze).
4. Ajuste a visualização: estatística **Sum** (soma) e janela de tempo (minuto, 5 minutos, dia, semana).
5. Compare métricas relacionadas (ex.: erros por invocação) para entender a taxa de falha, não só o número bruto.

### Passo a passo — construir um dashboard

1. **Criação:** nomeie o dashboard (exemplo do curso: **"Lambda Lake"**).
2. **Widgets:** adicione métricas como **Invocations, Errors e Duration** das funções Lambda.
3. **Filtragem e agregação:** filtrar por nome de função (`FunctionName = *` para todas) e aplicar agregação (soma) ou **split** (separação) por Function Name, gerando gráficos individuais por função.
4. **Edição:** personalize título, subtítulo e layout.
5. **Utilização:** facilita a visualização e a análise rápida das informações importantes do ambiente — é a tela que você abre quando alguém pergunta "o pipeline rodou?".

### Código

Neste tema não há código: a prática é no console. O equivalente em código seria consultar logs/métricas via boto3 (`logs` e `cloudwatch`), fora do escopo anotado.

### Resultado esperado

Você localiza o log de uma execução específica, filtra por `ERROR`, compara Invocations × Errors × Duration das três Lambdas e tem um dashboard "Lambda Lake" resumindo a saúde do pipeline.

### Erros comuns

- **Procurar log de serviço que não publica sozinho:** alguns serviços exigem habilitação de logs; ausência de log nem sempre é ausência de execução.
- **Olhar só o total de erros:** sem dividir pelas invocações, você não sabe se piorou ou se só rodou mais.
- **Janela de tempo errada:** métrica de ontem com janela de 5 minutos parece "zero". Ajuste período e estatística antes de concluir que nada rodou.
- **Alarme sem ação:** alarme que não notifica ninguém (ex.: via SNS) é só um gráfico vermelho. Configure o destino do alerta.

### Checklist

- [ ] Localizei os grupos de logs das Lambdas e filtrei por `ERROR`.
- [ ] Comparei Invocations, Errors e Duration em "All metrics".
- [ ] Montei (ou sei montar) o dashboard com split por função.
- [ ] Sei para que servem alarmes e como o SNS entra na notificação.

---

## Tema 14 · Explicação do projeto e desprovisionamento

### Objetivo

Saber apresentar o projeto — arquitetura, benefícios por público e demonstração — e encerrar o ambiente sem deixar custo para trás.

### Antes de começar

- Pipeline completo executado e resultados em mãos (views, notebook, dashboard).
- Lista dos recursos criados: bucket S3, RDS, segredo, endpoints, Lambdas, layer, crawler, databases do Glue, máquina de estados, agendamento, dashboard/alarmes.

### Passo a passo — apresentar a solução (arquitetura)

Apresente a arquitetura de forma clara, de preferência com o diagrama (`arquiteturaAWS.png`), descrevendo os componentes e suas funções:

- **Origem dos dados:** "Começamos extraindo dados de um banco de dados relacional, o Amazon RDS."
- **Extração e processamento:** "Utilizamos funções AWS Lambda para extrair esses dados e processá-los, transformando-os com a biblioteca pandas."
- **Armazenamento (Data Lake):** "Os dados processados foram armazenados em um Data Lake, usando o Amazon S3, em um formato eficiente como o Parquet."
- **Consumo e análise:** "Para que os usuários pudessem consultar e analisar esses dados, configuramos o Amazon Athena."
- **Gestão de metadados:** "Para organizar e catalogar nossos dados, usamos o AWS Glue Data Catalog."
- **Monitoramento:** "Implementamos monitoramento com Amazon CloudWatch e Amazon SNS para nos alertar sobre quaisquer problemas ou erros no pipeline."

### Passo a passo — benefícios por público

**Para um público de negócios:**

- "Esta solução é eficaz, tem um baixo custo operacional e funciona de forma autônoma."
- "Ela garante a confiança e a qualidade dos dados, entregando capacidade analítica ponta a ponta, inclusive para futuras aplicações de IA generativa."

**Para um público técnico:**

- "Escolhemos serviços como o AWS Lambda pela sua simplicidade e baixo custo, ideal para o volume de dados inicial que tínhamos."
- "Esta é uma primeira versão do ambiente, pensada para evoluir e escalar conforme a necessidade, seguindo o princípio **'pense grande, comece pequeno'** da AWS."
- "O ambiente contém tudo o que é necessário para um Data Lake de qualidade: armazenamento eficiente, formato de arquivo otimizado, processamento entre camadas, observabilidade e gestão de metadados."

### Passo a passo — demonstração e validação

- Mostre os dados e as análises usando o **Jupyter Notebook**, criando uma narrativa clara sobre os insights obtidos (Tema 11).
- Enfatize a qualidade: "Tudo o que fizemos foi testado e validado, garantindo um trabalho de alta qualidade." — sustentado pelas métricas da Silver, pelo log de qualidade e pelo dashboard do CloudWatch.

### Passo a passo — conclusão e desprovisionamento

- Fechamento: "Com este projeto, conseguimos construir um pipeline de dados completo e funcional."
- Se for relevante para a explicação, mencione que, após a validação, **todos os recursos foram desprovisionados para evitar custos desnecessários**: desativar o agendamento do EventBridge, excluir/desligar o RDS, remover as Lambdas/stack do SAM, o crawler e os databases, os endpoints e, por fim, esvaziar e excluir o bucket (incluindo versões, se o versionamento estiver ativo).

### Resultado esperado

Você apresenta o projeto em poucos minutos para público de negócio ou técnico, demonstra com dados reais do pipeline e deixa a conta sem recursos cobrando.

### Erros comuns

- **Apresentar serviço sem ligar ao problema:** cada componente precisa responder a uma dor do Tema 01; lista de serviços solta não convence ninguém.
- **Prometer produção:** é uma primeira versão educacional — extração full sem CDC, políticas amplas, sem SCD2. Diga o que evoluiria, em vez de esconder.
- **Desprovisionar pela metade:** agendamento ativo, RDS ligado ou bucket versionado continuam cobrando. Confira a fatura/console de custos dias depois.

### Checklist

- [ ] Sei apresentar a arquitetura componente a componente, com o diagrama.
- [ ] Sei os benefícios para público de negócio e para público técnico.
- [ ] Tenho a demonstração pronta (notebook/views/dashboard).
- [ ] Desprovissionei os recursos ou sei exatamente o que falta desligar.

---

## Glossário rápido

| Termo | Significado neste projeto |
|---|---|
| **Athena** | Serviço de consulta SQL sobre dados no S3, usando o catálogo do Glue; cobra por dado varrido |
| **Bronze / Silver / Gold** | Camadas do modelo medalhão: bruto fiel à origem / tratado com qualidade / modelo dimensional para consumo |
| **CDC** | Change Data Capture — captura incremental de mudanças; **não** existe na extração deste projeto |
| **Crawler (Glue)** | Robô que examina o S3, infere estrutura e cria tabelas no Data Catalog |
| **D−1** | Leitura dos arquivos do dia anterior; é assim que a Silver seleciona os CSVs da Bronze |
| **Data Catalog (Glue)** | Catálogo de databases, tabelas, schemas e partições (equivalente a um Hive metastore) |
| **Data Lake** | Estrutura de object store (S3) organizada em camadas de maturidade dos dados |
| **Esquema estrela** | Fato central cercado por dimensões, otimizado para consulta analítica |
| **EventBridge Scheduler** | Agendador que dispara alvos (ex.: Step Functions) por `rate(...)` ou CRON |
| **Fato / Dimensão** | Fato = evento medido com métricas; dimensão = contexto (quem, o quê, quando, onde) |
| **Frete rateado** | Frete do pedido distribuído entre os itens proporcionalmente ao valor de cada item |
| **Handler** | Função de entrada da Lambda, que recebe `event` e `context` |
| **IAM** | Controle de identidade e acesso da AWS; neste projeto, é quem governa o catálogo (sem Lake Formation) |
| **Lambda Layer** | Pacote compartilhado de dependências (aqui: pandas + pyarrow) anexado às funções |
| **OLAP × OLTP** | OLAP = análise (Gold, fatos/dimensões); OLTP = operação transacional (ERP/RDS) |
| **Parquet** | Formato colunar eficiente para análise; saída da Silver e da Gold (compressão Snappy) |
| **Particionamento** | Organização física por chave (ex.: `order_year_month`) para varrer menos dado e pagar menos no Athena |
| **Receita líquida** | `valor_total_item − desconto_item`, métrica central do fato de vendas |
| **SAM (AWS SAM)** | Framework para definir, empacotar e implantar aplicações serverless (`template.yaml`, `sam build/deploy`) |
| **Secrets Manager** | Cofre de credenciais da AWS; a Lambda lê usuário/senha do banco dele, nunca do código |
| **Snapshot (inventário)** | Fotografia diária do estoque; o `fact_inventory` acumula snapshots em append |
| **SNS** | Serviço de notificação (ex.: e-mail) usado nos alertas do pipeline |
| **Step Functions** | Orquestrador em máquina de estados que encadeia as etapas do pipeline |
| **Surrogate key** | Chave artificial do ambiente analítico (`customer_key` etc.), usada nos JOINs da Gold |
| **TABLE_CONFIG** | Configuração declarativa por tabela que dirige a Lambda Silver (config-first) |
| **VPC Endpoint** | Conexão privada da VPC com serviços AWS: Gateway para S3, Interface para Secrets Manager |
| **View (`vw_`)** | Consulta nomeada sobre fato + dimensões, sem materializar tabela nova |

## Modelo para os próximos temas

```md
## Tema XX · Nome do tema

### Objetivo
O que você vai conseguir fazer ao final.

### Antes de começar
Pré-requisitos e o que precisa estar pronto.

### Passo a passo
1. Ação na ordem de execução.
2. ...

### Código
Comandos prontos para copiar e adaptar (placeholders no lugar de valores reais).

### Resultado esperado
Como confirmar que deu certo.

### Erros comuns
O que verificar quando algo não funcionar.

### Checklist
- [ ] Item verificável executando, não só assistindo.
```
