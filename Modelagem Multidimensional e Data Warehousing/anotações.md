# Engenharia de Dados: MySQL para Modelagem Multidimensional e Data Warehousing (Alura)

> **Objetivo destas anotações:** ser um guia prático de consulta. Quem ler deve conseguir entender os conceitos e executar os passos mesmo sem ter assistido às aulas.

## Como usar este documento

Para cada aula/tema, siga sempre esta ordem:

1. **Objetivo** — o que você vai conseguir fazer ao final.
2. **Antes de começar** — o que precisa estar pronto.
3. **Passo a passo** — ações na ordem em que devem ser executadas.
4. **Código** — comandos prontos para copiar e adaptar.
5. **Resultado esperado** — como confirmar que deu certo.
6. **Erros comuns** — o que verificar quando algo não funcionar.
7. **Checklist** — marque somente depois de executar, não apenas de assistir.

> **Regra de ouro:** conceito sem prática vira só leitura. Ao terminar cada aula, execute pelo menos um exemplo com suas próprias mãos e anote o resultado.

> **Sobre as fontes deste documento:** o conteúdo veio das anotações originais do Felipe e dos arquivos `.sql` da pasta deste curso (`BaseDB/`, `Dimensoes do negocio/`, `ETL/`, `Carga do DW/` e `Consultas analíticas/`, arquivos "5573 - Vídeo X.Y"). Os comandos marcados como reais foram executados nesses arquivos; exemplos genéricos estão marcados como exemplo. Os títulos e lacunas foram conferidos no curso oficial da Alura em leitura somente leitura.

## Progresso do curso

Títulos oficiais das aulas, conferidos no curso. Performance é preparada na Aula 06 (eficiência das consultas) e tratada diretamente na Aula 07 (otimização e particionamento); governança aparece só na Aula 07 — por isso as duas seções finais deste documento fazem parte da Aula 07.

| Aula | Título oficial | Arquivos de referência | Status |
|---|---|---|---|
| 01 | Fundamentos de DW e Modelagem Multidimensional | — (só anotações) | Anotada |
| 02 | Estrutura Prática do DW do Suprema Bank | Vídeos 2.1 a 2.4 | Anotada |
| 03 | Processos de ETL e dimensões | Vídeos 3.3, 3.5 e 3.6 | Anotada |
| 04 | Carga de dimensões e fato | Vídeos 4.1 a 4.4 | Anotada |
| 05 | Consultas Analíticas no DW | Vídeos 5.2 a 5.4 | Anotada |
| 06 | Consultas Avançadas e KPIs | Vídeos 6.1 a 6.4 | Anotada |
| 07 | Análises Avançadas e Otimização (inclui performance e governança) | Vídeos 7.1 e 7.2 | Anotada |

## O projeto do curso

- **Empresa fictícia:** Suprema Bank.
- **Banco transacional (fonte, OLTP):** `suprema_bank_db`.
- **Data Warehouse (destino, OLAP):** `suprema_bank_dw`.
- **Tecnologia:** MySQL (a base fonte é um dump MySQL 8.0, arquivo `BaseDB/5573 - Vídeo 2.1 - Base Fonte.sql`).
- **Meta:** transformar os dados operacionais do banco (clientes, contas, agências, gerentes, transações) em um modelo multidimensional para análise: dimensões + tabelas de fato, carregadas via ETL com stored procedures, e depois consultadas com SQL analítico e KPIs.
- **Tabelas da base fonte** (conferidas no dump): `agencias`, `clientes`, `contas`, `gerentes`, `regionais`, `status_conta`, `tipos_conta` e `transacoes`.
- **Dimensões criadas no DW:** `dim_cliente`, `dim_agencia`, `dim_gerencia`, `dim_tipo_conta`, `dim_status_conta` e `dim_tempo`.
- **Fatos criados no DW:** `fato_transacoes`, `fato_engajamento_cliente` e `fato_performance_agencia`.
- **Matriz de requisitos:** arquivo `Dimensoes do negocio/Matriz Dimensão Indicador SupremaBank.xlsx`.

### O fluxo completo, em uma frase por etapa

| Etapa | O que acontece |
|---|---|
| **Modelar** | Definir indicadores, dimensões, hierarquias e granularidade (matriz dimensão-indicador) |
| **Criar a estrutura** | Criar dimensões e fatos no schema do DW, com surrogate keys e FKs |
| **ETL das dimensões** | Carregar dimensões tratando mudanças com SCD Tipo 1 e Tipo 2 |
| **Carga dos fatos** | Carregar os fatos fazendo lookup das surrogate keys válidas na data do evento |
| **Consultar** | Responder perguntas de negócio com SQL analítico, CTEs, KPIs e funções de janela |
| **Sustentar** | Performance (índices, EXPLAIN, particionamento) e governança (linhagem, qualidade, documentação) |

---

## Aula 01 · Fundamentos de DW e Modelagem Multidimensional

### Objetivo

Entender a diferença entre banco transacional (OLTP) e Data Warehouse (OLAP), e dominar os conceitos de fato, dimensão, hierarquia, granularidade, indicador x KPI e forma de consolidação das métricas.

### Antes de começar

- Nada para instalar: esta aula é conceitual.
- Guarde a pergunta-guia do curso: **indicadores = o que queremos analisar; dimensões = como queremos analisar.**

### Passo a passo

#### Passo 1 — Separar OLTP de OLAP na cabeça

- **Bancos de Dados Transacionais (OLTP)**: projetados para registrar eventos do negócio em tempo real, focando na eficiência de inserção e atualização, garantindo integridade e respondendo rapidamente a operações pontuais. São altamente normalizados e o maior inimigo é a latência da escrita. Possuem relatórios operacionais para auxiliar as operações diárias.
- **Data Warehouses (OLAP)**: nascem para ler grandes volumes de dados, cruzar informações, agregar, resumir e analisar para a tomada de decisão. As consultas são longas, complexas e exploratórias. São desnormalizados para performance na geração de relatórios, armazenam dados históricos e têm baixa taxa de atualização, mantendo o conteúdo "congelado" na maior parte do tempo. As otimizações são quase exclusivamente para leitura.

**Por que não misturar OLTP e OLAP:** misturar esses dois tipos de carga no mesmo banco pode causar locks e deadlocks por consultas longas, lentidão perceptível para o cliente final, dificuldade em manter o histórico e degradação progressiva da performance devido ao grande volume de dados do OLAP.

**Importância da separação:** garante que o sistema transacional, que controla o dia a dia da empresa, não seja comprometido pelas consultas analíticas, e que o DW possa focar em transformar dados operacionais em informações analíticas confiáveis para a tomada de decisão estratégica.

#### Passo 2 — Entender a modelagem multidimensional

É uma técnica criada especificamente para análise de dados em um DW, diferente da modelagem relacional tradicional. Ela é orientada a perguntas de negócio e se baseia em dois conceitos principais:

- **Indicadores (Fatos)**: o que queremos analisar (métricas, números, valores mensuráveis). Exemplos: total de transações, volume movimentado e ticket médio.
- **Dimensões**: como queremos analisar os indicadores (perspectivas). Exemplos: cliente, data, agência, canal, produto, período, faixa etária, região e tipo de conta. As dimensões são tabelas descritivas com atributos e hierarquias (como ano, mês, dia para a dimensão tempo).

**Tabela de fato:** representa os eventos de negócio e responde à pergunta "o que aconteceu?". Pense nela como o registro de uma ocorrência ou uma transação específica. No contexto do Suprema Bank, exemplos típicos de fatos são:

- Transações financeiras
- Pagamentos
- Inadimplências
- Créditos aprovados

Em resumo: a tabela de fato é onde os números e as ocorrências dos eventos de negócio são armazenados; é o coração da análise no DW, pois é através dela que você mede "o que aconteceu" sob diversas perspectivas (dimensões).

#### Passo 3 — Decidir a granularidade antes de qualquer tabela

Um ponto crucial sobre a tabela de fato é a sua **granularidade**: o nível mais básico de detalhamento dos dados armazenados. Quanto mais detalhado for o fato registrado (mais granular), maior o volume de dados, mas também maior o potencial analítico. Ela impacta o tamanho da tabela, os tipos de análise possíveis e a complexidade dos cálculos. Exemplos:

- **Transacional**: uma linha para cada transação individual.
- **Diária por cliente**: uma linha que representa a soma das transações de um cliente em um dia.
- **Mensal**: dados já agregados por mês.

A escolha da granularidade é uma decisão de projeto, baseada nas necessidades de análise do usuário de negócio. No projeto do curso isso aparece de forma concreta: `fato_transacoes` é transacional (uma linha por transação), enquanto `fato_engajamento_cliente` e `fato_performance_agencia` são mensais (o `id_tempo` representa o mês, ex.: 1º dia do mês) — ver Aula 02.

#### Passo 4 — Classificar as métricas pela forma de consolidação

As métricas presentes em uma tabela de fato são sempre numéricas e se comportam de maneiras diferentes quando consolidadas (agregadas) em níveis superiores das dimensões:

- **Aditivas**: podem ser somadas em qualquer dimensão, incluindo a dimensão tempo. Exemplos: quantidade de transações e valor da transação.
- **Semi-aditivas**: podem ser somadas em algumas dimensões (como por agência ou cliente), mas não na dimensão tempo. O saldo de conta é o exemplo clássico: o saldo do mês é o saldo do último dia, não a soma dos saldos diários. (Nas anotações originais, médias e máximos/mínimos também aparecem citados neste grupo.)
- **Não aditivas**: não podem ser somadas. Geralmente representam médias, taxas ou percentuais (como taxa de juros ou ticket médio).

> **Regra prática do DW:** armazenar apenas métricas simples e aditivas; as métricas não aditivas e derivadas são calculadas nas consultas ou nas ferramentas de Business Intelligence.

#### Passo 5 — Diferenciar indicador de KPI

- **Indicadores**: números que quantificam eventos ou estados de um negócio — valor de transação, quantidade de transações, saldo acumulado, volume de crédito aprovado. Estão sempre associados a eventos e, por isso, são criados e armazenados na tabela de fatos.
- **KPI (Key Performance Indicator)**: um indicador que ganha significado dentro de um contexto de negócio, com uma meta ou objetivo específico. Exemplo: "inadimplência de 2%" é um indicador; "manter a inadimplência abaixo de 1,5%" é um KPI.
- KPIs são geralmente calculados e interpretados na camada de apresentação (Business Intelligence), e não armazenados diretamente no DW. No curso, eles aparecem como consultas com CTEs na Aula 06.

#### Passo 6 — Conhecer os modelos de organização e as hierarquias

**Modelos de organização de fatos e dimensões:**

- **Modelo estrela**: uma tabela de fato central cercada por tabelas de dimensões desnormalizadas. É bom para performance. (É o modelo usado no projeto do Suprema Bank.)
- **Modelo snowflake**: cada nível hierárquico da dimensão está em uma tabela isolada. É mais fácil para manutenção das dimensões.
- **Modelo pai-filho**: usado para hierarquias irregulares, onde o número de níveis antecedentes pode variar para o nível folha.

**Dimensões, hierarquias e atributos:**

- **Dimensões**: conjuntos de informações descritivas que contextualizam os fatos, como cliente, produto, canal, agência e tempo.
- **Atributos dimensionais**: os campos dentro de uma dimensão que usamos para filtrar, agrupar ou segmentar dados (ex.: idade, renda de um cliente).
- **Hierarquias**: atributos dimensionais organizados de forma lógica, representando níveis de análise do mais consolidado ao mais detalhado (ex.: ano, mês, dia na dimensão tempo).
- **Dimensão tempo**: a mais importante em qualquer modelo gerencial, pois permite análises históricas, de tendência e comparação. Ela transforma o tempo operacional (timestamp) em uma dimensão rica, com atributos como ano, mês, trimestre, dia da semana, feriado etc.

### Resultado esperado

Você consegue explicar, sem consultar: por que OLTP e OLAP ficam separados; o que é fato, dimensão, atributo e hierarquia; o que a granularidade decide; e por que saldo não se soma no tempo, mas valor de transação sim.

### Erros comuns

- **Tratar o DW como cópia do banco operacional:** ele é reorganizado e consolidado para análise, não apenas copiado (esse alerta volta na Aula 03).
- **Armazenar percentual/média pronta na fato e depois somar:** métrica não aditiva se calcula na consulta, a partir das parcelas aditivas.
- **Escolher a granularidade depois de carregar:** se agregou mensal, não recupera o detalhe transacional depois.

### Checklist da Aula 01

- [ ] Sei explicar OLTP x OLAP e o custo de misturar os dois
- [ ] Sei diferenciar indicador, métrica aditiva/semi-aditiva/não aditiva e KPI
- [ ] Sei o que são granularidade, hierarquia e dimensão tempo
- [ ] Sei diferenciar estrela, snowflake e pai-filho

---

## Aula 02 · Estrutura Prática do DW do Suprema Bank

### Objetivo

Montar o ambiente do projeto Suprema Bank: restaurar a base fonte, criar o schema do DW, elaborar e validar o modelo multidimensional (matriz dimensão-indicador) e criar fisicamente as dimensões de negócio, a dimensão tempo e as três tabelas de fato no MySQL.

### Antes de começar

- MySQL instalado e acessível (o dump da base fonte é MySQL 8.0).
- Arquivo da base fonte: `BaseDB/5573 - Vídeo 2.1 - Base Fonte.sql`.
- Matriz de requisitos: `Dimensoes do negocio/Matriz Dimensão Indicador SupremaBank.xlsx`.

### Passo a passo

#### Passo 1 — Recuperar o backup do banco de dados (Vídeo 2.1)

Este é o ponto de partida para a construção do DW: aplicar os conceitos teóricos de dimensões, indicadores, granularidades e KPIs em um projeto real, a partir de uma base de dados fonte.

Para garantir que todos trabalhem com a mesma base, restaura-se um backup. Isso envolve remover um esquema existente, criar um novo esquema para o banco transacional (OLTP) e importar os dados do arquivo de backup para esse novo esquema. Assim, o ambiente fica pronto para ser a fonte do DW.

No projeto: a fonte é o schema `suprema_bank_db`, com as tabelas `agencias`, `clientes`, `contas`, `gerentes`, `regionais`, `status_conta`, `tipos_conta` e `transacoes` (colunas conferidas no dump):

| Tabela fonte | Colunas |
|---|---|
| `agencias` | `cod_agencia`, `codigo_agencia`, `nome`, `cidade`, `estado` |
| `clientes` | `cod_cliente`, `nome`, `documento`, `data_nascimento`, `data_cadastro`, `status`, `cidade`, `estado` |
| `contas` | `cod_conta`, `cod_cliente`, `cod_agencia`, `cod_tipo_conta`, `cod_status`, `numero_conta`, `saldo_inicial`, `data_abertura`, `cod_gerente` |
| `gerentes` | `cod_gerente`, `cod_agencia`, `nome`, `estado`, `cod_regional` |
| `regionais` | `cod_regional`, `nome` |
| `status_conta` | `cod_status`, `nome` |
| `tipos_conta` | `cod_tipo_conta`, `nome` |
| `transacoes` | `cod_transacao`, `cod_conta`, `tipo`, `descricao`, `valor`, `data_transacao`, `detalhes_json` |

**Restauração no vídeo 2.1 (MySQL Workbench, sem SQL):**

1. Apague o schema de origem existente (drop), se houver.
2. Crie o schema `suprema_bank_dw`.
3. No Workbench: **Server → Data Import → Import from Self-Contained File** e selecione o arquivo da base fonte (vídeo 2.1).
4. Em **Default Target Schema**, selecione `suprema_bank_dw`.
5. Clique em **Start Import** e aguarde a conclusão.

#### Passo 2 — Separar os ambientes e criar o banco do DW

Em projetos de DW, é crucial que ele não compartilhe o mesmo ambiente do banco transacional, nem mesmo os mesmos servidores físicos: os processos analíticos consomem muitos recursos e não devem competir com as operações do dia a dia. Conceitualmente, o DW deve estar em servidor e hardware separados, embora, por simplicidade em ambientes de estudo, possa ser criado no mesmo servidor.

Após configurar o ambiente transacional, o próximo passo é criar o banco que abrigará o DW. Este novo esquema, inicialmente vazio, será o local onde todas as tabelas dimensionais e de fatos serão construídas. No projeto: `suprema_bank_dw`.

#### Passo 3 — Escolher o motor de tabelas no MySQL

A escolha do motor de tabelas é uma decisão de arquitetura importante. No MySQL, existem motores como MyISAM e InnoDB:

- Para bancos transacionais, o **InnoDB** é a escolha padrão devido ao controle de transações e à integridade referencial.
- Para Data Warehouses, especialmente a partir do MySQL 8, o InnoDB também se tornou a opção preferencial: oferece melhor performance e a capacidade de implementar chaves primárias (PKs) e chaves estrangeiras (FKs), garantindo a integridade do DW sem comprometer o desempenho.
- Historicamente, o **MyISAM** era usado em DWs por facilitar a carga de grandes volumes de dados. No entanto, ele não suporta transações nem chaves estrangeiras, o que pode comprometer a integridade referencial. Com as melhorias no MySQL 8, o InnoDB superou as vantagens do MyISAM para DWs, tornando-se a escolha mais moderna e robusta.

#### Passo 4 — Elaborar o modelo multidimensional (antes de criar tabela)

Antes de construir as tabelas, é fundamental elaborar o modelo. Isso começa com a compreensão das necessidades de análise do negócio, geralmente obtidas através de entrevistas com os usuários. O modelo relacional existente pode ser um ponto de partida, mas o modelo multidimensional muitas vezes requer dados complementares e uma estrutura diferente para otimizar as consultas analíticas. A construção de uma **matriz dimensão-indicador** é uma ferramenta eficaz para documentar esses requisitos (no projeto, o arquivo `.xlsx` citado acima).

A elaboração segue esta ordem:

1. **Classificar indicadores e dimensões.** Indicadores = o que se quer analisar; dimensões = como se quer analisar. A dimensão tempo é sempre presente. Os indicadores podem vir diretamente da base transacional ou serem calculados. É importante analisar como os indicadores se consolidam ao longo das dimensões, pois um dado que parece ser de entrada pode precisar ser tratado como calculado para garantir a correção dos valores agregados. Exemplo: o preço, embora venha da base transacional, pode precisar ser calculado como uma média para evitar somas incorretas.
2. **Consolidar indicadores e definir atributos.** Decidir quais indicadores serão armazenados diretamente na tabela de fatos e quais serão calculados; as fórmulas de cálculo devem ser documentadas. Para as dimensões, cada uma terá, no mínimo, um identificador numérico, um código e um nome. Além disso, identificam-se atributos específicos que dependem apenas do membro da dimensão, como a data de nascimento de um cliente ou a população de uma cidade. **Se um atributo depende do cruzamento entre dimensões, ele é, na verdade, um indicador.**
3. **Analisar hierarquias e relacionamentos entre dimensões.** Dimensões que possuem relação hierárquica (como cliente, cidade, estado e país) podem ser agrupadas em uma única dimensão para simplificar o modelo e melhorar a performance. A identificação dessas hierarquias é fundamental e muitas vezes requer a colaboração dos usuários.
4. **Determinar cruzamentos de indicadores e dimensões.** Nem todos os indicadores se cruzam com todas as dimensões: é preciso analisar quais fazem sentido juntos. Exemplo: o custo de um produto pode depender apenas do produto, enquanto o preço de venda pode depender tanto do produto quanto do cliente. A dimensão tempo, no entanto, geralmente se cruza com todos os indicadores.
5. **Validar o modelo.** Após a elaboração da matriz dimensão-indicador, o modelo precisa ser validado: a matriz deve ser documentada (planilha ou outro software) e apresentada aos usuários para aprovação. Somente após essa validação a construção do banco pode prosseguir.

#### Passo 5 — Definir as dimensões de negócio do Suprema Bank

O primeiro passo da construção é transformar o modelo relacional existente em modelo multidimensional: identificar as entidades que se tornarão dimensões — os "quem", "o quê", "onde" e "quando" dos dados. No projeto, as dimensões de negócio essenciais são **cliente, agência e gerência**. Alguns atributos, como tipo e origem de transação, são mais adequados para a tabela de fatos, que registra os eventos e métricas.

Como as dimensões foram pensadas a partir do modelo relacional:

- Em vez de criar uma dimensão detalhada para "conta" (muito granular), optou-se por dimensões de negócio mais abrangentes.
- **Agência:** código, nome, cidade e estado.
- **Cliente:** código, nome, data de nascimento, cidade, estado e data de cadastro.
- **Gerência:** código do gerente, nome e sua relação com a regional.
- Atributos como status e tipo de conta também são considerados, mas viram dimensões mais simples.

**Estruturação na matriz dimensão-indicador:**

- **Cliente:** hierarquia estado → cidade → cliente. Cada nível tem código, descritor e identificador. Para o cliente, além de código e descritor, entram o status e a idade (atributo calculado a partir da data de nascimento).
- **Agência:** hierarquia estado → cidade → agência.
- **Gerência:** regional → gerência.

#### Passo 6 — Criar as tabelas de dimensão com surrogate key (Vídeo 2.2)

Característica fundamental dessas tabelas: a **surrogate key** (chave substituta) — uma chave primária numérica, auto incremental, que identifica unicamente cada membro da dimensão, independentemente do código original do sistema transacional. Exemplo: a dimensão cliente tem `id_cliente` como chave primária, em vez do `cod_cliente` original. Isso garante flexibilidade e desempenho no DW (o conceito é aprofundado na Aula 03).

> ⚠️ Atenção antes de executar: garanta que o banco selecionado é o DW (`suprema_bank_dw`), para não criar as dimensões no banco transacional.

Código real do arquivo `Dimensoes do negocio/5573 - Vídeo 2.2 - Comandos.sql`:

```sql
-- Dimensão cliente
CREATE TABLE dim_cliente (
    id_cliente              INT AUTO_INCREMENT PRIMARY KEY,
    cod_cliente             VARCHAR(50),
    nome_cliente            VARCHAR(200),
    cod_cidade_cliente      VARCHAR(50),
    nome_cidade_cliente     VARCHAR(200),
    cod_estado_cliente      VARCHAR(50),
    nome_estado_cliente     VARCHAR(200),
    status_cliente          VARCHAR(100),
    idade_cliente           INT,
    data_primeira_transacao DATE
);

-- Dimensão agência
CREATE TABLE dim_agencia (
    id_agencia             INT AUTO_INCREMENT PRIMARY KEY,
    cod_agencia            VARCHAR(50),
    nome_agencia           VARCHAR(200),
    cod_cidade_agencia     VARCHAR(50),
    nome_cidade_agencia    VARCHAR(200),
    cod_estado_agencia     VARCHAR(50),
    nome_estado_agencia    VARCHAR(200)
);

-- Dimensão gerência
CREATE TABLE dim_gerencia (
    id_gerencia    INT AUTO_INCREMENT PRIMARY KEY,
    cod_gerencia   VARCHAR(50),
    nome_gerencia  VARCHAR(200),
    cod_regional   VARCHAR(50),
    nome_regional  VARCHAR(200)
);

-- Dimensão simples: tipo de conta (id + cod + nome, sem hierarquia complexa)
CREATE TABLE dim_tipo_conta (
    id_tipo_conta    INT AUTO_INCREMENT PRIMARY KEY,
    cod_tipo_conta   VARCHAR(50),
    nome_tipo_conta  VARCHAR(200)
);

-- Dimensão simples: status de conta
CREATE TABLE dim_status_conta (
    id_status_conta    INT AUTO_INCREMENT PRIMARY KEY,
    cod_status_conta   VARCHAR(50),
    nome_status_conta  VARCHAR(200)
);
```

Repare no padrão: cada nível da hierarquia vira colunas `cod_...` + `nome_...` **dentro da mesma tabela** (modelo estrela, desnormalizado), e o código natural (`cod_cliente` etc.) é mantido como atributo — ele será a chave de lookup no ETL.

#### Passo 7 — Criar a dimensão tempo e populá-la (Vídeo 2.3)

A dimensão tempo tem uma surrogate key própria, no formato `YYYYMMDD` (ex.: `20250101` = 1º de janeiro de 2025; `20251231` = 31 de dezembro de 2025): legível, ordenável e fácil de gerar a partir da data do fato.

Código real do arquivo `Dimensoes do negocio/5573 - Vídeo 2.3 - Comandos.sql`:

```sql
CREATE TABLE dim_tempo (
    id_tempo          INT PRIMARY KEY,    -- Surrogate key no formato YYYYMMDD
    data_completa     DATE NOT NULL,      -- A data em si
    ano               INT NOT NULL,
    mes               TINYINT NOT NULL,
    nome_mes          VARCHAR(20) NOT NULL,
    dia_mes           TINYINT NOT NULL,
    nome_dia_semana   VARCHAR(20) NOT NULL,
    dia_semana_num    TINYINT NOT NULL,   -- 1 a 7 (dependendo da config do MySQL)
    semana_ano        TINYINT NOT NULL,
    trimestre         TINYINT NOT NULL,
    semestre          TINYINT NOT NULL,
    eh_fim_de_mes     TINYINT(1) NOT NULL, -- 1 = sim, 0 = não
    eh_dia_util       TINYINT(1) NOT NULL  -- 1 = dia útil, 0 = fim de semana (feriado deixamos para depois)
);
```

Funções de tempo do MySQL usadas para preencher os atributos:

```sql
-- YEAR(data) → ano
-- MONTH(data) → número do mês
-- MONTHNAME(data) → nome do mês
-- DAY(data) → dia do mês
-- DAYNAME(data) → nome do dia da semana
-- WEEK(data) → semana do ano
-- QUARTER(data) → trimestre
-- LAST_DAY(data) → último dia do mês
-- DAYOFWEEK(data) → número do dia da semana
-- DATE_ADD(data, INTERVAL 1 DAY) → soma um dia
-- DATE_FORMAT(data, '%Y%m%d') → nossa surrogate key no formato YYYYMMDD

-- Teste das funções com uma data de exemplo:
SELECT
    '2025-03-15'                         AS data_exemplo,
    YEAR('2025-03-15')                   AS ano,
    MONTH('2025-03-15')                  AS mes,
    MONTHNAME('2025-03-15')              AS nome_mes,
    DAY('2025-03-15')                    AS dia_mes,
    DAYNAME('2025-03-15')                AS nome_dia_semana,
    DAYOFWEEK('2025-03-15')              AS dia_semana_num,
    WEEK('2025-03-15')                   AS semana_ano,
    QUARTER('2025-03-15')                AS trimestre,
    LAST_DAY('2025-03-15')               AS ultimo_dia_mes,
    DATE_FORMAT('2025-03-15', '%Y%m%d')  AS id_tempo;
```

A população é feita por uma stored procedure que percorre dia a dia o intervalo pedido:

```sql
DELIMITER $$

CREATE PROCEDURE prc_popula_dim_tempo (
    IN p_data_inicio DATE,
    IN p_data_fim    DATE
)
BEGIN
    DECLARE v_data DATE;

    SET v_data = p_data_inicio;

    WHILE v_data <= p_data_fim DO

        INSERT INTO dim_tempo (
            id_tempo, data_completa, ano, mes, nome_mes, dia_mes,
            nome_dia_semana, dia_semana_num, semana_ano, trimestre,
            semestre, eh_fim_de_mes, eh_dia_util
        )
        VALUES (
            -- surrogate key YYYYMMDD
            CAST(DATE_FORMAT(v_data, '%Y%m%d') AS SIGNED),
            v_data,
            YEAR(v_data),
            MONTH(v_data),
            MONTHNAME(v_data),
            DAY(v_data),
            DAYNAME(v_data),
            DAYOFWEEK(v_data),
            WEEK(v_data, 3),  -- modo 3: ISO-like (segunda como primeiro dia)
            QUARTER(v_data),
            IF(QUARTER(v_data) IN (1,2), 1, 2), -- semestre 1 ou 2
            IF(v_data = LAST_DAY(v_data), 1, 0), -- eh_fim_de_mes
            -- eh_dia_util: 1 se não for sábado (7) nem domingo (1) no padrão MySQL
            IF(DAYOFWEEK(v_data) IN (1,7), 0, 1)
        );

        SET v_data = DATE_ADD(v_data, INTERVAL 1 DAY);
    END WHILE;
END$$

DELIMITER ;

-- Executando a procedure (intervalo usado no arquivo):
CALL prc_popula_dim_tempo('2020-01-01', '2030-12-31');

-- Conferindo o conteúdo da tabela:
SELECT
    id_tempo, data_completa, ano, mes, nome_mes, dia_mes,
    nome_dia_semana, semana_ano, trimestre, semestre,
    eh_fim_de_mes, eh_dia_util
FROM dim_tempo
ORDER BY data_completa DESC
LIMIT 20;
```

> **Atenção:** nesta versão, rodar a procedure de novo sobre datas já carregadas gera erro de chave primária duplicada. A correção (tornar a carga idempotente) aparece no Vídeo 4.1, na Aula 04.

#### Passo 8 — Criar as tabelas de fato e as chaves estrangeiras (Vídeo 2.4)

Três fatos, com granularidades diferentes:

1. **`fato_transacoes`** — transacional: uma linha por transação.
2. **`fato_engajamento_cliente`** — mensal por cliente (`id_tempo` representa o mês, ex.: 1º dia do mês).
3. **`fato_performance_agencia`** — mensal por agência/gerência.

Código real do arquivo `Dimensoes do negocio/5573 - Vídeo 2.4 - Comandos.sql`:

```sql
CREATE TABLE fato_transacoes (
    -- Chave da fato (surrogate key da transação no DW)
    id_fato_transacao BIGINT AUTO_INCREMENT PRIMARY KEY,

    -- Chaves estrangeiras para as dimensões
    id_tempo        INT         NOT NULL,  -- FK dim_tempo(id_tempo)
    id_cliente      INT         NOT NULL,  -- FK dim_cliente(id_cliente)
    id_agencia      INT         NOT NULL,  -- FK dim_agencia(id_agencia)
    id_gerencia     INT         NOT NULL,  -- FK dim_gerencia(id_gerencia)
    id_tipo_conta   INT         NOT NULL,  -- FK dim_tipo_conta(id_tipo_conta)
    id_status_conta INT         NOT NULL,  -- FK dim_status_conta(id_status_conta)

    -- Atributos "degenerados" (detalhes da transação)
    num_conta_operacional VARCHAR(20),     -- vem de contas.numero_conta
    tipo_transacao        VARCHAR(30),     -- vem de transacoes.tipo (ENUM)
    origem_transacao      VARCHAR(30),     -- se você tiver essa info na fonte
    descricao_transacao   VARCHAR(200),    -- opcional, texto da transação

    -- MEDIDAS / INDICADORES
    -- 1) Contagem de transações (sempre 1 por linha)
    qtd_transacoes   INT           NOT NULL DEFAULT 1,

    -- 2) Valor original da transação (com sinal ou sempre positivo)
    valor_transacao  DECIMAL(15,2) NOT NULL,

    -- 3) Quebra em crédito x débito e saldo (preenchido no ETL)
    valor_credito    DECIMAL(15,2) NOT NULL DEFAULT 0,
    valor_debito     DECIMAL(15,2) NOT NULL DEFAULT 0,
    saldo_liquido    DECIMAL(15,2) NOT NULL DEFAULT 0,

    -- Metadados de carga (opcionais, mas úteis)
    data_carga       DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
    fonte_sistema    VARCHAR(50)   NULL
);

-- Chaves estrangeiras da fato de transações:
ALTER TABLE fato_transacoes
    ADD CONSTRAINT fk_fato_transacoes_tempo
        FOREIGN KEY (id_tempo)
        REFERENCES dim_tempo(id_tempo);

ALTER TABLE fato_transacoes
    ADD CONSTRAINT fk_fato_transacoes_cliente
        FOREIGN KEY (id_cliente)
        REFERENCES dim_cliente(id_cliente);

ALTER TABLE fato_transacoes
    ADD CONSTRAINT fk_fato_transacoes_agencia
        FOREIGN KEY (id_agencia)
        REFERENCES dim_agencia(id_agencia);

ALTER TABLE fato_transacoes
    ADD CONSTRAINT fk_fato_transacoes_gerencia
        FOREIGN KEY (id_gerencia)
        REFERENCES dim_gerencia(id_gerencia);

ALTER TABLE fato_transacoes
    ADD CONSTRAINT fk_fato_transacoes_tipo_conta
        FOREIGN KEY (id_tipo_conta)
        REFERENCES dim_tipo_conta(id_tipo_conta);

ALTER TABLE fato_transacoes
    ADD CONSTRAINT fk_fato_transacoes_status_conta
        FOREIGN KEY (id_status_conta)
        REFERENCES dim_status_conta(id_status_conta);
```

```sql
CREATE TABLE fato_engajamento_cliente (
    id_fato_engajamento    BIGINT AUTO_INCREMENT PRIMARY KEY,

    -- Dimensões
    id_cliente             INT NOT NULL,   -- FK dim_cliente(id_cliente)
    id_tempo               INT NOT NULL,   -- FK dim_tempo(id_tempo) representando o mês (ex: 1º dia do mês)

    -- Medidas
    qtd_transacoes_cliente INT            NOT NULL,
    valor_total_cliente    DECIMAL(15,2)  NOT NULL,
    ticket_medio_cliente   DECIMAL(15,2)  NOT NULL,

    -- Metadados de carga (opcional)
    data_carga             DATETIME       NOT NULL DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE fato_engajamento_cliente
    ADD CONSTRAINT fk_fato_eng_cli_cliente
        FOREIGN KEY (id_cliente)
        REFERENCES dim_cliente(id_cliente);

ALTER TABLE fato_engajamento_cliente
    ADD CONSTRAINT fk_fato_eng_cli_tempo
        FOREIGN KEY (id_tempo)
        REFERENCES dim_tempo(id_tempo);
```

```sql
CREATE TABLE fato_performance_agencia (
    id_fato_performance   BIGINT AUTO_INCREMENT PRIMARY KEY,

    -- Dimensões
    id_tempo              INT NOT NULL,          -- mês (1º dia), FK dim_tempo
    id_agencia            INT NOT NULL,          -- FK dim_agencia
    id_gerencia           INT NOT NULL,          -- FK dim_gerencia

    -- Medidas
    qtd_transacoes        INT           NOT NULL,  -- número de transações no período
    valor_total_mov       DECIMAL(15,2) NOT NULL,  -- valor total movimentado
    valor_tarifas         DECIMAL(15,2) NOT NULL,  -- total de tarifas no período

    -- Metadados de carga (opcional)
    data_carga            DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE fato_performance_agencia
    ADD CONSTRAINT fk_perf_agencia_tempo
        FOREIGN KEY (id_tempo)
        REFERENCES dim_tempo(id_tempo);

ALTER TABLE fato_performance_agencia
    ADD CONSTRAINT fk_perf_agencia_agencia
        FOREIGN KEY (id_agencia)
        REFERENCES dim_agencia(id_agencia);

ALTER TABLE fato_performance_agencia
    ADD CONSTRAINT fk_perf_agencia_gerencia
        FOREIGN KEY (id_gerencia)
        REFERENCES dim_gerencia(id_gerencia);
```

Pontos para guardar desta estrutura:

- **Atributos degenerados**: detalhes da transação que ficam na própria fato (`num_conta_operacional`, `tipo_transacao`, `origem_transacao`, `descricao_transacao`) em vez de virarem dimensão — coerente com a decisão do Passo 5 de que tipo/origem de transação pertencem à fato.
- **`qtd_transacoes` sempre 1**: facilita contar transações com `SUM(qtd_transacoes)` em qualquer agrupamento.
- **Quebra crédito x débito x saldo** é preenchida no ETL (Aula 04), já deixando as parcelas aditivas prontas para somar.
- **Metadados de carga** (`data_carga`, `fonte_sistema`): opcionais, mas úteis para auditoria e governança.

### Resultado esperado

- Schema `suprema_bank_db` restaurado com as 8 tabelas fonte.
- Schema `suprema_bank_dw` criado, com 6 dimensões e 3 fatos, FKs criadas sem erro.
- `dim_tempo` populada no intervalo chamado (no arquivo, 2020-01-01 a 2030-12-31) e conferida com o `SELECT ... LIMIT 20`.
- Matriz dimensão-indicador elaborada e validada antes da construção.

### Erros comuns

- **Criar as dimensões no banco errado:** conferir o schema selecionado (`suprema_bank_dw`) antes de rodar os `CREATE TABLE`.
- **Erro de PK ao popular a `dim_tempo` de novo:** a procedure original não trata duplicidade; a versão corrigida está no Vídeo 4.1 (Aula 04).
- **Criar dimensão para tudo:** "conta" era granular demais e virou atributo degenerado na fato, não dimensão.
- **Pular a validação da matriz:** construir antes de o usuário aprovar o modelo gera retrabalho de estrutura e de carga.

### Checklist da Aula 02

- [ ] Base fonte restaurada em `suprema_bank_db`
- [ ] Schema `suprema_bank_dw` criado (separado do transacional)
- [ ] Matriz dimensão-indicador elaborada e validada
- [ ] 5 dimensões de negócio criadas com surrogate key
- [ ] `dim_tempo` criada e populada via `prc_popula_dim_tempo`
- [ ] 3 fatos criados, com FKs para as dimensões

---

## Aula 03 · Processos de ETL e dimensões

### Objetivo

Entender o processo de ETL e suas camadas, o papel das surrogate keys e do lookup, os tipos de carga (inicial x incremental) e implementar na prática o SCD Tipo 1 (sobrescrita) e o SCD Tipo 2 (histórico completo) nas dimensões do Suprema Bank.

### Antes de começar

- Aula 02 concluída: dimensões e fatos criados em `suprema_bank_dw`, fonte em `suprema_bank_db`.
- Arquivos desta aula: `ETL/5573 - Vídeo 3.3 - Comandos.sql`, `ETL/5573 - Vídeo 3.5 - Comandos.sql` e `ETL/5573 - Vídeo 3.6 - Comandos.sql`.

**Vídeos conceituais sem arquivo `.sql`:** o 3.1 introduz o ETL de forma conceitual, com SQL e sem ferramenta de ETL; o 3.2 trata de lookup e surrogate key — a chave natural (ex.: CPF do cliente, código da agência) é trocada pela chave substituta da dimensão, sobrescrevendo os atributos existentes quando aplicável; o 3.4 apresenta os SCD Tipos 1, 2 e 3, contrastando o controle por flag de registro atual com o controle por datas de validade. A parte prática abaixo cobre os vídeos 3.3, 3.5 e 3.6.

### Passo a passo

#### Passo 1 — Entender o que é ETL (a biblioteca)

Imagine que você construiu uma biblioteca muito bem organizada, com prateleiras e seções para cada tipo de livro: essa é a estrutura do seu DW. Mas uma biblioteca sem livros não serve para nada. É aí que entra o ETL: ele é a equipe que busca os livros em diversas livrarias (fontes de dados), os organiza e cataloga (transformação) e os coloca nas prateleiras certas (carga). Sem o ETL, o DW seria apenas um belo projeto vazio.

Pense em dois mundos: o **operacional**, onde acontecem as transações do dia a dia (vendas, cadastros, movimentações bancárias), e o **analítico**, onde queremos entender o que aconteceu, por que aconteceu e o que pode acontecer. O ETL é a ponte entre os dois: pega os dados brutos do mundo operacional e os prepara para análises e decisões estratégicas.

**A sigla ETL representa três grandes etapas:**

- **Extrair (Extract)**: coletar os dados de suas origens. Como um pescador lançando a rede: ele não se preocupa em limpar ou cozinhar ainda, apenas em trazer os peixes para o barco. O foco é buscar os dados de forma eficiente, seja de um banco de dados, de arquivos ou de outros sistemas.
- **Transformar (Transform)**: a etapa mais "inteligente" e crucial — os dados são "cozinhados" e "temperados" para a análise: aplicar regras de negócio (ex.: calcular o lucro de uma venda), padronizar informações (garantir que "SP" e "São Paulo" sejam tratados da mesma forma), limpar dados inconsistentes (corrigir erros, remover duplicados) e criar novos atributos úteis. É aqui que dados brutos viram informação valiosa.
- **Carregar (Load)**: inserir os dados transformados no DW — organizar os livros já catalogados nas prateleiras corretas. Nesta etapa também se garante que o histórico seja mantido, que as versões sejam controladas e que a integridade seja preservada para as análises futuras serem confiáveis.

> **Erro comum:** pensar que um DW é apenas uma cópia do banco do dia a dia. Não é: o banco operacional (OLTP) é otimizado para transações rápidas e frequentes; o DW (OLAP) é otimizado para análises complexas e consultas que buscam padrões e tendências ao longo do tempo. Os dados no DW são reorganizados e consolidados para esse fim, não apenas copiados.

#### Passo 2 — Conhecer as camadas do ETL

Para gerenciar o processo de forma organizada, o ETL geralmente utiliza camadas intermediárias:

- **Stage (Área de Staging)**: "área de desembarque" ou "depósito temporário". Os dados extraídos são colocados aqui quase em seu formato original. O objetivo é apenas gravar rapidamente e de forma controlada, sem regras de negócio ou integridade analítica ainda.
- **ADS (Área de Dados de Suporte)**: camada intermediária onde os dados já estão um pouco mais organizados e limpos. Pode conter um nível de detalhe mais granular do que o DW final. Útil para auditorias e verificações, permitindo consultar detalhes mais específicos se necessário.
- **Data Warehouse**: camada final, onde os dados já estão totalmente transformados e estruturados para a análise. É aqui que os históricos são armazenados conforme a modelagem dimensional e onde os KPIs são construídos e consultados.

> Frase que resume a arquitetura: **"Staging recebe dados, ADS organiza os dados e Data Warehouse analisa."**

No projeto do curso, essa ideia aparece de forma simplificada nas cargas de fato da Aula 04, que usam tabelas temporárias `tmp_ods_...` como área intermediária antes de inserir na fato.

#### Passo 3 — Surrogate keys e lookup

No DW, não usamos os códigos originais dos sistemas operacionais para identificar os itens das dimensões (como um cliente ou um produto). Criamos um novo identificador numérico sequencial para cada item: a **surrogate key**. Exemplo: se um cliente é identificado pelo CNPJ no sistema operacional, no DW o CNPJ será apenas um atributo do cliente, e o cliente terá uma surrogate key única (1, 2, 3...). Isso otimiza desempenho e flexibilidade.

O **lookup** é o mecanismo que converte o código original na surrogate key correspondente durante o ETL — é o que as cargas de fato fazem ao trocar `cod_cliente` por `id_cliente` (Aula 04).

#### Passo 4 — Tipos de carga

- **Carga inicial**: primeira vez que os dados são carregados; o objetivo é trazer o máximo de histórico possível, preenchendo o DW desde o início.
- **Carga incremental**: depois da inicial, mantém o DW atualizado carregando apenas dados novos ou modificados desde a última carga.

#### Passo 5 — O problema que o SCD resolve

Um dos maiores desafios do DW é lidar com a evolução dos dados ao longo do tempo: informações sobre clientes, produtos ou locais não são estáticas. Como garantir que os relatórios históricos reflitam a realidade de cada período, mesmo quando os atributos de uma dimensão se alteram? É o conceito de **Slowly Changing Dimensions (SCD)** — dimensões que mudam lentamente.

Exemplo: um cliente mora em Niterói e suas transações são registradas nesse período. Meses depois, ele se muda para Santos. Se simplesmente atualizarmos o registro com a nova cidade, todos os relatórios passados passariam a mostrar "Santos", mesmo para o período em que ele morava em Niterói — distorcendo a análise histórica. O SCD oferece estratégias para preservar a integridade dos dados históricos:

- **SCD Tipo 1 — a simplicidade da sobrescrita.** Quando um atributo muda, o valor antigo é simplesmente substituído pelo novo; não há registro do histórico. Ideal para atributos onde a perda do histórico não impacta a análise — por exemplo, corrigir um erro de digitação no nome de um cliente: a versão mais recente é a única relevante. Fácil de implementar, mas qualquer análise histórica baseada nesse atributo sempre refletirá o valor mais recente.
- **SCD Tipo 2 — preservando o histórico completo.** Em vez de sobrescrever, uma nova linha é criada na dimensão sempre que um atributo relevante muda. Cada versão recebe uma nova surrogate key e um período de validade: a linha antiga é "fechada" e uma nova é "aberta" com os novos atributos. Essencial quando o histórico é crucial — cidade do cliente, agência de uma conta, faixa etária. Se você precisa saber onde o cliente morava em um determinado mês no passado, o Tipo 2 garante essa informação. Permite análises históricas precisas, vinculando os fatos ao estado correto da dimensão em qualquer ponto no tempo.
- **SCD Tipo 3 — histórico limitado.** Solução intermediária: mantém o valor atual e o valor anterior de um atributo em colunas separadas no mesmo registro. Usado quando apenas o valor imediatamente anterior é relevante. É menos comum e mais complexo de gerenciar que os Tipos 1 e 2 para a maioria dos cenários.

**Desafio central do Tipo 2:** saber qual versão do registro (qual surrogate key) usar para um determinado evento na tabela de fatos, quando há várias versões do mesmo cliente ao longo do tempo. Duas abordagens:

1. **Flags de atividade.** Uma coluna booleana (ex.: "EstáAtivo"): a nova versão é marcada como `true` e as anteriores, do mesmo código natural, como `false`. Vantagem: simples para cargas incrementais, onde só dados novos são adicionados e o passado não é alterado. Limitação: falha ao recarregar dados históricos — um evento de 2023 recarregado hoje seria associado à versão "ativa" mais recente, mesmo que ela não existisse em 2023, distorcendo o histórico.
2. **Datas de validade (`DataInicioValidade` e `DataFimValidade`)** — a abordagem mais robusta, usada no projeto como `valid_from`/`valid_to`. Ao criar o registro, a data de início é uma data muito antiga e a de fim é uma data futura máxima (ou nula). Quando um atributo muda, a data de fim do registro antigo é atualizada para a data da mudança (ou um dia antes) e um novo registro é inserido com os novos atributos, início na data da mudança e fim na data futura máxima. Vantagem: permite vincular eventos da fato à versão correta da dimensão em qualquer ponto no tempo, mesmo recarregando históricos — basta procurar a surrogate key onde a data do fato está entre o início e o fim de validade. Garante máxima precisão histórica e flexibilidade para análises e recargas.

#### Passo 6 — SCD Tipo 1 na prática: `dim_tipo_conta` (Vídeo 3.3)

**1) Criar um índice único no código natural da dimensão.** Objetivo: garantir que cada registro tenha um código natural exclusivo, para o MySQL identificar se um registro já existe ou é novo.

```sql
ALTER TABLE dim_tipo_conta ADD UNIQUE KEY uk_dim_tipo_conta_cod (cod_tipo_conta);
```

O comando adiciona uma restrição de chave única (UNIQUE KEY) à coluna `cod_tipo_conta`. Se você tentar inserir um registro com um `cod_tipo_conta` que já existe, o MySQL detecta a duplicidade — e é isso que dispara o comportamento de atualização do passo seguinte.

**2) Criar a stored procedure de carga (UPSERT).** Objetivo: automatizar inserir novos dados ou atualizar os existentes, buscando da fonte transacional. Comandos principais dentro da procedure:

```sql
INSERT INTO suprema_bank_dw.dim_tipo_conta (cod_tipo_conta, nome_tipo_conta)
SELECT s.cod_tipo_conta, s.nome
FROM suprema_bank_db.tipos_conta AS s
ON DUPLICATE KEY UPDATE nome_tipo_conta = IF(nome_tipo_conta <> VALUES(nome_tipo_conta), VALUES(nome_tipo_conta), nome_tipo_conta);
```

Como ler esse comando:

- O `INSERT ... SELECT` tenta inserir na dimensão os dados da tabela `tipos_conta` da fonte (`suprema_bank_db`), selecionando o código natural (`cod_tipo_conta`) e o nome (`nome`).
- **`ON DUPLICATE KEY UPDATE`** é a parte central do SCD Tipo 1: se o INSERT tentar adicionar um registro com uma chave única que já existe, em vez de falhar, ele executa uma atualização.
- **`VALUES(nome_tipo_conta)`** refere-se ao valor que está vindo do SELECT (o novo valor da fonte).
- **`IF(condição, valor_se_verdadeiro, valor_se_falso)`** testa se o `nome_tipo_conta` atual na dimensão é diferente (`<>`) do novo valor: se for diferente, atualiza para o novo; se for igual, mantém o existente (nenhuma alteração). Isso otimiza o processo, atualizando apenas quando há mudança real.

No arquivo do vídeo, a procedure é criada como `prc_upsert_dim_tipo_conta` (primeiro numa versão simples, depois na versão melhorada que testa atributos alterados, como acima).

**3) Executar a stored procedure:**

```sql
CALL prc_upsert_dim_tipo_conta();
```

> Nota das anotações originais: esse comando não foi explicitamente mostrado na transcrição da aula, mas é a forma padrão de executar uma stored procedure sem parâmetros. No arquivo `.sql` do vídeo ele aparece como `CALL suprema_bank_dw.prc_upsert_dim_tipo_conta();`, intercalado com `SELECT * FROM dim_tipo_conta;` para conferir antes/depois.

**4) Testar e verificar.** Objetivo: validar se inserção e atualização funcionam, observando a dimensão após alterações na fonte:

```sql
-- Novo registro na fonte → deve entrar como novo membro da dimensão:
INSERT INTO suprema_bank_db.tipos_conta VALUES ('00004', 'Conta Salário');

-- Alteração em registro existente → deve sobrescrever o nome na dimensão:
UPDATE suprema_bank_db.tipos_conta SET nome = 'Conta de Investimento - Poupança' WHERE cod_tipo_conta = '00002';
```

Depois de alterar a fonte, rode a procedure de novo e confira com `SELECT * FROM dim_tipo_conta;`: o registro novo aparece e o nome alterado está sobrescrito — sem nenhuma linha de histórico. Isso é o SCD Tipo 1 funcionando.

#### Passo 7 — SCD Tipo 2 na prática: `dim_cliente` (Vídeo 3.5)

**1) Preparar a tabela da dimensão.** Para registrar o histórico, adicionam-se as colunas de validade — cada "versão" do cliente tem um período de validade:

```sql
valid_from  -- data em que esta versão do registro se tornou válida
valid_to    -- data em que esta versão deixou de ser válida
```

Por padrão, quando um registro é criado, ele é válido desde a menor data possível (`'1000-01-01'`) até a maior data possível (`'9999-12-31'`) — indicando que é a versão "atual".

**2) Otimizar as consultas com índice.** Numa dimensão Tipo 2, o mesmo cliente (código natural) pode ter várias linhas, uma por versão. Para encontrar rapidamente a versão correta — especialmente a atual — cria-se um índice combinando o código natural com `valid_to`: ele localiza todas as versões do cliente e identifica a atualmente válida (a de maior `valid_to`).

**3) Automatizar com stored procedure.** A procedure trata três cenários:

- **Inserir novos clientes:** quando um cliente aparece pela primeira vez, uma nova linha é adicionada, com `valid_from`/`valid_to` no período padrão (menor e maior data).
- **Atualizar atributos que preservam histórico** (cidade, estado, status, idade): a versão atual tem o `valid_to` alterado para "ontem" (fecha o período da versão antiga) e uma nova linha é inserida com os novos valores, `valid_from` = "hoje" e `valid_to` = maior data possível (nova versão atual).
- **Atualizar atributos que não preservam histórico** (ex.: correção no nome): apenas a versão atual é modificada diretamente, sem nova linha — ou seja, SCD Tipo 1 dentro da mesma dimensão.

**4) Executar e testar.** Para certas atualizações, pode ser necessário desativar temporariamente o recurso de segurança do cliente SQL (`SQL_SAFE_UPDATES`), pois a lógica da procedure pode não usar chaves primárias como filtro em todas as etapas. Após executar, verifique: se você alterar a cidade de um cliente na fonte e rodar a procedure, o esperado são **duas linhas** para esse cliente — uma com a cidade antiga e validade "fechada" (até ontem), outra com a nova cidade e validade "aberta" (de hoje até a maior data).

Código completo, como anotado (arquivo `ETL/5573 - Vídeo 3.5 - Comandos.sql`):

```sql
-- Transformando a tabela de dimensão cliente para ter os atributos da data de validade
USE suprema_bank_dw;

ALTER TABLE dim_cliente
  ADD COLUMN valid_from DATE NOT NULL DEFAULT '1000-01-01',
  ADD COLUMN valid_to   DATE NOT NULL DEFAULT '9999-12-31';

-- Criando alguns índices desejados
USE suprema_bank_dw;

-- Lookup da versão atual (SCD2)
CREATE INDEX ix_dim_cliente_cod_validto
ON dim_cliente (cod_cliente, valid_to);

-- Criando a stored procedure de atualização da dimensão cliente
USE suprema_bank_dw;

DROP PROCEDURE IF EXISTS prc_carga_dim_cliente_scd2;
DELIMITER $$

CREATE PROCEDURE prc_carga_dim_cliente_scd2()
BEGIN
    DECLARE v_dt_hoje DATE;
    DECLARE v_dt_ontem DATE;

    SET v_dt_hoje  = CURDATE();
    SET v_dt_ontem = DATE_SUB(v_dt_hoje, INTERVAL 1 DAY);

    /* 1) INSERT de novos clientes */
    INSERT INTO suprema_bank_dw.dim_cliente
    (cod_cliente,
        nome_cliente,
        cod_cidade_cliente,
        nome_cidade_cliente,
        cod_estado_cliente,
        nome_estado_cliente,
        status_cliente,
        idade_cliente,
        data_primeira_transacao,
        valid_from,
        valid_to
    )
    SELECT
        s.cod_cliente,
        s.nome,
        s.cidade,
        s.cidade,
        s.estado,
        s.estado,
        s.status,
        CASE
            WHEN s.data_nascimento IS NULL THEN NULL
            ELSE TIMESTAMPDIFF(YEAR, s.data_nascimento, v_dt_hoje)
        END AS idade_cliente,
        s.data_cadastro AS data_primeira_transacao,
        '1000-01-01' AS valid_from,
        '9999-12-31' AS valid_to
    FROM suprema_bank_db.clientes AS s
    LEFT JOIN (
        SELECT DISTINCT cod_cliente
        FROM suprema_bank_dw.dim_cliente
    ) AS d
      ON d.cod_cliente = s.cod_cliente
    WHERE d.cod_cliente IS NULL;


    /* 2a) SCD2: FECHAR versão atual dos que mudaram (usando PK no WHERE) */
    UPDATE suprema_bank_dw.dim_cliente d
    SET d.valid_to = v_dt_ontem
    WHERE d.id_cliente IN (
        SELECT x.id_cliente
        FROM (
            SELECT d2.id_cliente
            FROM suprema_bank_dw.dim_cliente d2
            JOIN suprema_bank_db.clientes s
              ON s.cod_cliente = d2.cod_cliente
            WHERE d2.valid_to = '9999-12-31'
              AND (
                    (COALESCE(d2.status_cliente,'') <> COALESCE(s.status,''))
                 OR (COALESCE(d2.nome_cidade_cliente,'') <> COALESCE(s.cidade,''))
                 OR (COALESCE(d2.cod_estado_cliente,'') <> COALESCE(s.estado,''))
                 OR (
                      d2.idade_cliente IS NULL <> (s.data_nascimento IS NULL)
                      OR (
                            d2.idade_cliente IS NOT NULL
                            AND s.data_nascimento IS NOT NULL
                            AND d2.idade_cliente <> TIMESTAMPDIFF(YEAR, s.data_nascimento, v_dt_hoje)
                         )
                    )
              )
        ) x
    );

    /* 2b) Inserir nova versão (os que foram fechados ontem) */
    INSERT INTO suprema_bank_dw.dim_cliente
    (
        cod_cliente,
        nome_cliente,
        cod_cidade_cliente,
        nome_cidade_cliente,
        cod_estado_cliente,
        nome_estado_cliente,
        status_cliente,
        idade_cliente,
        data_primeira_transacao,
        valid_from,
        valid_to
    )
    SELECT
        s.cod_cliente,
        s.nome,
        s.cidade,
        s.cidade,
        s.estado,
        s.estado,
        s.status,
        CASE
            WHEN s.data_nascimento IS NULL THEN NULL
            ELSE TIMESTAMPDIFF(YEAR, s.data_nascimento, v_dt_hoje)
        END AS idade_cliente,
        s.data_cadastro AS data_primeira_transacao,
        v_dt_hoje AS valid_from,
        '9999-12-31' AS valid_to
    FROM suprema_bank_db.clientes AS s
    JOIN suprema_bank_dw.dim_cliente d_old
      ON d_old.cod_cliente = s.cod_cliente
    WHERE d_old.valid_to = v_dt_ontem;


    /* 3) SCD1: atualizar atributos "tipo 1" na versão atual (PK no WHERE) */
    UPDATE suprema_bank_dw.dim_cliente d
    SET d.nome_cliente = (
        SELECT s.nome
        FROM suprema_bank_db.clientes s
        WHERE s.cod_cliente = d.cod_cliente
        LIMIT 1
    )
    WHERE d.id_cliente IN (
        SELECT y.id_cliente
        FROM (
            SELECT d3.id_cliente
            FROM suprema_bank_dw.dim_cliente d3
            JOIN suprema_bank_db.clientes s
              ON s.cod_cliente = d3.cod_cliente
            WHERE d3.valid_to = '9999-12-31'
              AND COALESCE(d3.nome_cliente,'') <> COALESCE(s.nome,'')
        ) y
    );

END$$

DELIMITER ;

-- Executando a carga desativando o SQL_SAFE_UPDATES
SET SQL_SAFE_UPDATES = 0;
CALL suprema_bank_dw.prc_carga_dim_cliente_scd2();
SET SQL_SAFE_UPDATES = 1;

-- Exemplo de caso de SAFE UPDATE (comandos que seriam bloqueados):
-- UPDATE clientes SET status = 'INATIVO';
-- DELETE FROM pedidos;

-- Verificando as versões de SKs de um mesmo cliente
SELECT
  cod_cliente, nome_cliente, nome_cidade_cliente, cod_estado_cliente,
  status_cliente, idade_cliente,
  valid_from, valid_to, id_cliente
FROM suprema_bank_dw.dim_cliente
WHERE cod_cliente = '00001'  -- troque por um existente
ORDER BY valid_from;

-- Obter o SK mais atual (versões vigentes)
SELECT *
FROM suprema_bank_dw.dim_cliente
WHERE valid_to = '9999-12-31';

-- Modificando os atributos de um cliente para teste
UPDATE suprema_bank_db.clientes
SET cidade = 'São Paulo', estado = 'SP'
WHERE cod_cliente = '00001';

SELECT * FROM suprema_bank_db.clientes WHERE cod_cliente = '00001';

-- Rodando de novo a procedure de atualização
SET SQL_SAFE_UPDATES = 0;
CALL suprema_bank_dw.prc_carga_dim_cliente_scd2();
SET SQL_SAFE_UPDATES = 1;

-- Verificando novamente as versões do cliente 00001
SELECT
  cod_cliente, nome_cliente, nome_cidade_cliente, cod_estado_cliente,
  status_cliente, idade_cliente,
  valid_from, valid_to, id_cliente
FROM suprema_bank_dw.dim_cliente
WHERE cod_cliente = '00001'  -- troque por um existente
ORDER BY valid_from;
```

Detalhes da implementação que valem guardar:

- **Idade é atributo calculado**: `TIMESTAMPDIFF(YEAR, s.data_nascimento, v_dt_hoje)`, com `NULL` quando não há data de nascimento. Como a idade muda com o tempo, ela entra na lista de atributos que geram nova versão.
- **`COALESCE(..., '')`** nas comparações: evita que `NULL <> valor` resulte em `NULL` (e não em verdadeiro), o que faria a mudança passar despercebida.
- **Fechar ontem, abrir hoje** (`valid_to = v_dt_ontem`, nova versão com `valid_from = v_dt_hoje`): garante que não haja sobreposição nem buraco entre as versões.
- A etapa 2b encontra quem precisa de nova versão procurando quem foi fechado ontem (`valid_to = v_dt_ontem`).

#### Passo 8 — Replicar o padrão nas demais dimensões (Vídeo 3.6)

O mesmo desenho é aplicado às outras dimensões (arquivo `ETL/5573 - Vídeo 3.6 - Comandos.sql`):

| Dimensão | Tipo | Procedure | Observações do arquivo |
|---|---|---|---|
| `dim_agencia` | SCD Tipo 2 | `prc_carga_dim_agencia_scd2` | Ganha `valid_from`/`valid_to` e índice `ix_dim_agencia_cod_validto`; nova versão quando muda cidade ou estado; nome é atributo Tipo 1, montado como `CONCAT(s.codigo_agencia, ' - ', s.nome)` |
| `dim_gerencia` | SCD Tipo 2 | `prc_carga_dim_gerencia_scd2` | Ganha `valid_from`/`valid_to` e índice `ix_dim_gerencia_cod_validto`; a fonte é uma "vista" de gerentes + regionais |
| `dim_status_conta` | SCD Tipo 1 | `prc_upsert_dim_status_conta_scd1` | Índice único `uk_dim_status_conta_cod (cod_status_conta)`, mesmo padrão do tipo de conta |

Execução e conferência, como no arquivo:

```sql
CALL suprema_bank_dw.prc_carga_dim_agencia_scd2();
CALL suprema_bank_dw.prc_carga_dim_gerencia_scd2();
CALL suprema_bank_dw.prc_upsert_dim_status_conta_scd1();
-- Depois: verificar as versões de SKs da agência e a versão atual de gerência e status
```

Resumo de quem é quem no projeto: **SCD Tipo 2** para cliente, agência e gerência (histórico importa); **SCD Tipo 1** para tipo de conta e status de conta (sobrescreve); a dimensão tempo também é tratada como Tipo 1 na carga (Aula 04).

### Resultado esperado

- `dim_tipo_conta` e `dim_status_conta` carregadas via UPSERT, sem duplicar código natural e sobrescrevendo nome quando muda.
- `dim_cliente`, `dim_agencia` e `dim_gerencia` com `valid_from`/`valid_to`, índice `(cod, valid_to)` e procedures SCD2 criadas.
- Teste do cliente `00001`: após mudar cidade/estado na fonte e rodar a procedure, existem duas versões — antiga fechada ontem, nova aberta hoje até `9999-12-31`.

### Erros comuns

- **Esquecer o índice único no código natural (Tipo 1):** sem ele, o `ON DUPLICATE KEY UPDATE` nunca dispara e a dimensão duplica membros.
- **Comparar com `NULL` sem `COALESCE`:** `NULL <> 'valor'` não é verdadeiro; a mudança não é detectada e nenhuma nova versão é criada.
- **`SQL_SAFE_UPDATES` bloqueando a procedure:** desativar (`= 0`), executar e reativar (`= 1`), como nos exemplos.
- **Usar flag de ativo achando que resolve recarga histórica:** não resolve; para recarregar o passado, o lookup precisa das datas de validade.
- **Tratar todo atributo como Tipo 2:** correção de digitação em nome não merece nova versão; misturar Tipo 1 e Tipo 2 na mesma dimensão, por atributo, é o desenho certo.

### Checklist da Aula 03

- [ ] Sei explicar Extract, Transform e Load e as camadas Stage/ADS/DW
- [ ] Sei o que são surrogate key, lookup, carga inicial e incremental
- [ ] SCD Tipo 1 implementado e testado em `dim_tipo_conta`
- [ ] SCD Tipo 2 implementado e testado em `dim_cliente` (duas versões após a mudança)
- [ ] Padrão replicado em agência, gerência (Tipo 2) e status de conta (Tipo 1)

---

## Aula 04 · Carga de dimensões e fato

### Objetivo

Carregar o DW de ponta a ponta: ajustar a população da dimensão tempo, criar as procedures de carga das três tabelas de fato (com lookup das surrogate keys) e orquestrar tudo numa procedure de carga completa por período.

### Antes de começar

- Dimensões criadas e carregadas (Aulas 02 e 03), fatos criados e vazios.
- Arquivos desta aula: `Carga do DW/5573 - Vídeo 4.1- Comandos.sql` até `5573 - Vídeo 4.4 - Comandos.sql`.

### Passo a passo

#### Passo 1 — Dimensão tempo na carga: corrigir a procedure e validar o período (Vídeo 4.1)

A procedure original do Vídeo 2.3 dava erro de chave primária ao ser executada sobre datas já existentes. No Vídeo 4.1 o código é alterado para não dar erro de PK — a dimensão tempo é tratada como **SCD Tipo 1**: se o dia já existe, apenas sobrescreve/garante consistência.

O arquivo também mostra:

- Verificar a menor e a maior data da fonte, para saber o período que a dimensão tempo precisa cobrir.
- Apagar os dados da dimensão para carregar novamente:

```sql
USE suprema_bank_dw;
SET SQL_SAFE_UPDATES = 0;
DELETE FROM dim_tempo;
SET SQL_SAFE_UPDATES = 1;
```

- Uma alternativa comentada (não usada no curso): descobrir menor/maior data da tabela de transações da fonte, guardar em `@dt_inicio`/`@dt_fim` e chamar `CALL suprema_bank_dw.prc_popula_dim_tempo(@dt_inicio, @dt_fim);`.
- Para fins didáticos, carregar apenas o primeiro mês do histórico verificado na fonte:

```sql
USE suprema_bank_dw;
SET @dt_inicio = '2020-01-15';
SET @dt_fim    = '2020-01-31';
CALL suprema_bank_dw.prc_popula_dim_tempo(@dt_inicio, @dt_fim);
```

- Validar o que foi carregado:

```sql
SELECT MIN(data_completa) AS inicio, MAX(data_completa) AS fim, COUNT(*) AS qtd_dias
FROM dim_tempo;
```

**Implementação corrigida no vídeo 4.1:** a procedure percorre em loop de 2021-01-01 a 2023-12-31 inserindo em `dim_tempo (ano, mes, dia, data_completa, trimestre)` com `ON DUPLICATE KEY UPDATE` dos mesmos campos. Como a chave única é `(ano, mes, dia)`, rodar de novo não duplica nem quebra: é idempotente, no comportamento Tipo 1.

#### Passo 2 — Carga da fato de transações (Vídeo 4.2)

A procedure `prc_carga_fato_transacoes(p_data_inicio, p_data_fim)` segue o padrão que se repete nas três fatos:

1. **Excluir por período:** apaga da fato as linhas do período que será recarregado (recarga idempotente: rodar de novo não duplica). O fim é exclusivo — `DATE_ADD(p_data_fim, INTERVAL 1 DAY)` — para pegar o dia final inteiro, independentemente da hora.
2. **ODS temporária:** cria a tabela temporária `tmp_ods_transacoes` (a camada intermediária, no espírito Stage/ADS da Aula 03) e carrega nela os dados selecionados da fonte.
3. **Inserir na fato com lookup:** ao inserir em `fato_transacoes`, cada código natural é convertido na surrogate key da dimensão:
   - **Tempo (SCD Tipo 1):** garante que o dia existe na `dim_tempo` (join).
   - **Cliente, agência e gerência (SCD Tipo 2):** pega a versão válida na data do fato (data do evento entre `valid_from` e `valid_to`).
   - **Tipo de conta e status de conta (SCD Tipo 1):** lookup direto pelo código natural.

Execução e conferência, como no arquivo:

```sql
-- Carga de janeiro de 2020
SET SQL_SAFE_UPDATES = 0;
CALL suprema_bank_dw.prc_carga_fato_transacoes('2020-01-01', '2020-01-31');
SET SQL_SAFE_UPDATES = 1;

-- Conferir o conteúdo da fato
SELECT * FROM fato_transacoes;

-- Verificar a dimensão tempo
SELECT * FROM dim_tempo;
```

O arquivo inclui ainda um **teste de integridade referencial**: uma consulta com flags para enxergar rapidamente qual lookup falhou (qual dimensão não encontrou correspondência para alguma transação). E um cenário de erro proposital: **carga de fevereiro de 2020 sem atualizar a dimensão tempo** —

```sql
CALL suprema_bank_dw.prc_carga_fato_transacoes('2020-02-01', '2020-02-29');
-- Depois: verificar os registros recusados após a carga de fevereiro de 2020
```

— para observar o que acontece quando o fato referencia dias que ainda não existem na `dim_tempo` (registros recusados). Lição: **dimensões sempre carregadas antes dos fatos, cobrindo todo o período do fato.**

#### Passo 3 — Carga das fatos mensais: engajamento e performance (Vídeo 4.3)

Mesmo padrão (excluir por período → ODS temporária → inserir com lookup), agora com agregação mensal:

- **`prc_carga_fato_engajamento_cliente`**: consulta os dados da fonte agregados por cliente/mês, carrega na `tmp_ods_engajamento_cliente` e insere em `fato_engajamento_cliente` com lookup de tempo (Tipo 1) e cliente (Tipo 2, versão válida na data). Inclui checagem de quantas linhas entraram e do intervalo de datas, e consulta de flags para identificar onde o lookup falhou.
- **`prc_carga_fato_performance_agencia`**: idem para `fato_performance_agencia`, com ODS `tmp_ods_performance_agencia`, fim exclusivo para cobrir o último dia inteiro e consulta para determinar se houve falha de lookup.

```sql
SET SQL_SAFE_UPDATES = 0;
CALL suprema_bank_dw.prc_carga_fato_engajamento_cliente('2020-01-01', '2020-01-31');
CALL suprema_bank_dw.prc_carga_fato_performance_agencia('2020-01-01', '2020-01-31');
SET SQL_SAFE_UPDATES = 1;

SELECT * FROM fato_engajamento_cliente;
```

#### Passo 4 — Procedure de carga completa do DW (Vídeo 4.4)

Para não chamar procedure por procedure na mão (e na ordem errada), cria-se a `prc_carga_completa_dw(p_data_inicio, p_data_fim)`, que orquestra tudo na ordem certa: **dimensões primeiro, tempo, depois fatos** — com `SQL_SAFE_UPDATES` desativado no início e reativado no fim:

```sql
DROP PROCEDURE IF EXISTS prc_carga_completa_dw;
DELIMITER $$
CREATE PROCEDURE prc_carga_completa_dw(
    IN p_data_inicio DATE,
    IN p_data_fim    DATE
)
BEGIN
    -- Desabilita SAFE UPDATES para evitar bloqueios no Workbench
    SET SQL_SAFE_UPDATES = 0;

    /* Dimensões de negócio */
    CALL prc_carga_dim_agencia_scd2();
    CALL prc_carga_dim_cliente_scd2();
    CALL prc_carga_dim_gerencia_scd2();
    CALL prc_upsert_dim_status_conta_scd1();
    CALL prc_upsert_dim_tipo_conta();

    /* Dimensão tempo no período */
    CALL prc_popula_dim_tempo(p_data_inicio, p_data_fim);

    /* Fatos no período */
    CALL prc_carga_fato_transacoes(p_data_inicio, p_data_fim);
    CALL prc_carga_fato_engajamento_cliente(p_data_inicio, p_data_fim);
    CALL prc_carga_fato_performance_agencia(p_data_inicio, p_data_fim);

    -- Reabilita SAFE UPDATES
    SET SQL_SAFE_UPDATES = 1;
END$$
DELIMITER ;

-- Carga do ano de 2020
CALL prc_carga_completa_dw('2020-01-01', '2020-12-31');
SELECT DISTINCT id_tempo FROM fato_transacoes;

-- Carga de 2020 a 2024
CALL prc_carga_completa_dw('2020-01-01', '2024-12-31');
SELECT MIN(id_tempo), MAX(id_tempo) FROM fato_transacoes;
```

### Resultado esperado

- `dim_tempo` cobrindo todo o período carregado, validada por `MIN`/`MAX`/`COUNT`.
- As três fatos carregadas por período, com lookup resolvendo as surrogate keys (Tipo 2 pela data do evento) e sem registros recusados quando as dimensões estão em dia.
- Carga completa executável com um único `CALL`, para 2020 e depois para 2020–2024.

### Erros comuns

- **Carregar fato antes da dimensão (ou sem cobrir o período):** registros recusados por integridade referencial — o cenário de fevereiro de 2020 do Vídeo 4.2.
- **Recarregar sem excluir o período:** duplicidade na fato. O padrão "excluir por período → inserir" torna a recarga segura.
- **Fim de período inclusivo com hora:** usar fim exclusivo (`p_data_fim + 1 dia`) para não perder transações do último dia.
- **Lookup Tipo 2 pegando a versão atual em vez da versão da data do fato:** distorce o histórico; o join precisa considerar `valid_from`/`valid_to`.

### Checklist da Aula 04

- [ ] `prc_popula_dim_tempo` corrigida (sem erro de PK ao recarregar)
- [ ] `prc_carga_fato_transacoes` criada, executada e conferida, incluindo o teste de lookup
- [ ] Procedures das fatos mensais criadas e executadas
- [ ] `prc_carga_completa_dw` orquestrando dimensões → tempo → fatos
- [ ] Carga de 2020–2024 executada e validada

---

## Aula 05 · Consultas Analíticas no DW

### Objetivo

Consultar o modelo estrela com SQL analítico: agrupar por tempo e canal, segmentar por faixa etária, cruzar fato com dimensões e calcular crescimento mês contra mês com função de janela.

### Antes de começar

- DW carregado (Aula 04). Sem carga, as consultas retornam vazio.
- Arquivos: `Consultas analíticas/5573 - Vídeo 5.2 - Comandos.sql` a `5.4` (o vídeo 5.1 é conceitual, sem arquivo).

**Vídeo 5.1 (conceitual):** consultar o DW é combinar as medidas da tabela de fato com `JOIN` e agrupamento pelas dimensões, agregar e respeitar a granularidade da fato — é esse o padrão de todas as consultas práticas a seguir.

### Passo a passo

Padrão de leitura das consultas do curso: cada consulta é montada em **CTEs** (`WITH ... AS (...)`) e, para entender, executa-se primeiro só a CTE parcial (`SELECT * FROM nome_da_cte`) e depois a consulta completa. Use esse método sempre que uma consulta parecer grande demais.

#### Passo 1 — Volume de transações por mês e ticket médio por canal (Vídeo 5.2)

```sql
-- Volume de transações por mês
WITH transacoes_mes AS (
    SELECT
        t.ano,
        t.mes,
        COUNT(*) AS qtd_transacoes,
        SUM(f.valor_transacao) AS valor_total
    FROM fato_transacoes f
    JOIN dim_tempo t ON f.id_tempo = t.id_tempo
    GROUP BY t.ano, t.mes
)
SELECT *
FROM transacoes_mes
ORDER BY ano, mes;

-- Ticket médio por canal
WITH ticket_canal AS (
    SELECT
        f.origem_transacao,
        COUNT(*) AS qtd_transacoes,
        SUM(f.valor_transacao) AS valor_total,
        AVG(f.valor_transacao) AS ticket_medio
    FROM fato_transacoes f
    GROUP BY f.origem_transacao
)
SELECT *
FROM ticket_canal;
```

Repare: o ticket médio (métrica não aditiva, Aula 01) é **calculado na consulta** com `AVG`, não somado de um valor pronto. E o agrupamento por ano/mês só é simples porque a `dim_tempo` já traz `ano` e `mes` como atributos.

#### Passo 2 — Faixa etária, indicadores da fato e agência x gerência (Vídeo 5.3)

```sql
-- Análise por faixa de idade (dimensão cliente)
WITH clientes_faixa AS (
    SELECT
        CASE
            WHEN idade_cliente < 25 THEN 'Até 24'
            WHEN idade_cliente BETWEEN 25 AND 40 THEN '25 a 40'
            WHEN idade_cliente BETWEEN 41 AND 60 THEN '41 a 60'
            ELSE '60+'
        END AS faixa_etaria,
        COUNT(*) AS qtd_clientes
    FROM dim_cliente
    WHERE valid_to = '9999-12-31'   -- só a versão atual de cada cliente (SCD2)
    GROUP BY faixa_etaria
)
SELECT *
FROM clientes_faixa;

-- Indicadores financeiros diretamente da fato
WITH credito_tipo_conta AS (
    SELECT
        tc.nome_tipo_conta,
        SUM(f.valor_credito) AS total_credito
    FROM fato_transacoes f
    JOIN dim_tipo_conta tc ON f.id_tipo_conta = tc.id_tipo_conta
    GROUP BY tc.nome_tipo_conta
)
SELECT *
FROM credito_tipo_conta;

-- Transações por agência e gerência
WITH transacoes_agencia AS (
    SELECT
        g.nome_gerencia,
        a.nome_agencia,
        COUNT(*) AS qtd_transacoes,
        SUM(f.valor_transacao) AS valor_total
    FROM fato_transacoes f
    JOIN dim_agencia a ON f.id_agencia = a.id_agencia
    JOIN dim_gerencia g ON f.id_gerencia = g.id_gerencia
    GROUP BY g.nome_gerencia, a.nome_agencia
)
SELECT *
FROM transacoes_agencia
ORDER BY nome_gerencia, valor_total DESC;
```

Detalhe que não pode passar: ao contar clientes na dimensão Tipo 2, o filtro `valid_to = '9999-12-31'` garante **uma linha por cliente** (a versão atual). Sem ele, clientes com histórico seriam contados várias vezes.

#### Passo 3 — Crescimento mês contra mês com `LAG` (Vídeo 5.4)

```sql
-- Crescimento mês contra mês
WITH transacoes_mes AS (
    SELECT
        t.ano,
        t.mes,
        (t.ano * 100 + t.mes) AS ano_mes,
        COUNT(*) AS qtd_transacoes,
        SUM(f.valor_transacao) AS valor_total
    FROM fato_transacoes f
    JOIN dim_tempo t ON f.id_tempo = t.id_tempo
    GROUP BY t.ano, t.mes
),
mom_calculo AS (
    SELECT
        *,
        LAG(valor_total) OVER (ORDER BY ano_mes) AS valor_deslocado,
        valor_total
        - LAG(valor_total) OVER (ORDER BY ano_mes) AS variacao_abs,
        (valor_total / LAG(valor_total) OVER (ORDER BY ano_mes) - 1) * 100
            AS variacao_pct
    FROM transacoes_mes
)
SELECT *
FROM mom_calculo
ORDER BY ano_mes;
```

Como ler: a primeira CTE agrega por mês e cria `ano_mes` (`ano * 100 + mes`, ex.: `202001`) para ordenar o tempo como número. A segunda usa `LAG(...) OVER (ORDER BY ano_mes)` para trazer o valor do mês anterior para a mesma linha — aí variação absoluta e percentual viram contas simples entre colunas. No primeiro mês, `LAG` retorna `NULL` (não há mês anterior), e as variações também vêm `NULL`: isso é esperado.

### Resultado esperado

Consultas retornando séries mensais, ticket médio por canal, distribuição por faixa etária, crédito por tipo de conta, ranking de agências por gerência e a variação mês contra mês em valor e percentual.

### Erros comuns

- **Contar dimensão Tipo 2 sem filtrar a versão atual:** clientes/agências duplicados na contagem.
- **Somar ticket médio ou percentual:** média se recalcula a partir das parcelas (`SUM`/`COUNT` ou `AVG` na granularidade certa).
- **Ordenar mês como texto:** usar `ano_mes` numérico (ou ano, mes) para a ordem cronológica sair certa.

### Checklist da Aula 05

- [ ] Volume mensal e ticket médio por canal executados
- [ ] Faixa etária com filtro de versão atual conferida
- [ ] Crescimento mês contra mês com `LAG` entendido CTE a CTE

---

## Aula 06 · Consultas Avançadas e KPIs

### Objetivo

Construir KPIs em SQL a partir das fatos e dimensões, decompondo cada cálculo em CTEs verificáveis uma a uma — a aplicação prática da diferença indicador x KPI da Aula 01.

### Antes de começar

- DW carregado e consultas da Aula 05 dominadas (CTE + `GROUP BY` + join fato-dimensão).
- Arquivos: `Consultas analíticas/5573 - Vídeo 6.1 - Comandos.sql` a `6.4`.

### Passo a passo

Método de trabalho registrado nos arquivos: para cada KPI, executar primeiro a consulta parcial de cada CTE (`SELECT * FROM primeira_cte`, depois a segunda) e só então o KPI completo. É assim que se confere onde um número "quebrou" sem depurar a consulta inteira de uma vez.

#### Passo 1 — Ticket médio por canal com comparação trimestral e score de agência (Vídeo 6.1)

- **Ticket Médio por Canal com Comparação Trimestral (QoQ):** CTE `canal_trimestre` agrega por canal/trimestre; CTE `ticket_trimestre` calcula o ticket e a comparação com o trimestre anterior.
- **Score de Agência (combinação de tabelas fato):** CTE `transacoes_agencia` resume as transações por agência; CTE `credito_agencia` resume o crédito por agência; o resultado final combina as duas visões num score por agência — exemplo de KPI que cruza mais de uma fato/agregação.

#### Passo 2 — KPI de liquidez (Vídeo 6.2)

- Consulta montada em CTEs, começando por uma CTE `base`; o arquivo executa a primeira CTE isolada antes do KPI completo.

#### Passo 3 — KPI de MIX por tipo de conta (Vídeo 6.3)

- CTE `por_tipo` agrega por tipo de conta; CTE `totais_mes` traz os totais do mês; o KPI final expressa a participação (mix) de cada tipo no total. Depois de entender a construção, o arquivo executa o KPI completo de novo para conferir o resultado.

#### Passo 4 — KPI de desalinhamento geográfico cliente x agência (Vídeo 6.4)

- Compara a geografia do cliente com a da agência para medir desalinhamento.
- O arquivo traz uma segunda versão com o **join mais assertivo**: obter estado/cidade de cliente e agência levando em consideração o **período de validade** das dimensões Tipo 2 — ou seja, a versão da dimensão vigente no período analisado, não simplesmente a atual. É o mesmo cuidado do lookup da carga (Aula 04), agora na consulta.

**Fórmulas e metas confirmadas no curso:**

- **Liquidez:** `devedores / contas_ativas * 100`, contando contas com `COUNT(DISTINCT pk_conta)`; meta: ficar abaixo de 10%, rumo à inadimplência zero.
- **MIX:** por agência e tipo, `contas do tipo / contas ativas da agência * 100`, com `DENSE_RANK` para ranquear.
- **Score de agência:** combina transações com peso 0,6 (`transações * 0.6`) e o valor de crédito. Na leitura do curso não foi encontrado um peso explícito para a parcela de crédito — confira esse coeficiente no SQL do vídeo 6.1 antes de interpretar o score.
- **Desalinhamento geográfico:** `GROUP BY nome_cidade HAVING COUNT(DISTINCT nome_estado) > 1` — a mesma cidade aparecendo em mais de um estado sinaliza o desalinhamento.

### Resultado esperado

Cada KPI executado CTE a CTE e depois completo, com o número final rastreável até a agregação de origem.

### Erros comuns

- **Depurar o KPI inteiro de uma vez:** isole cada CTE com `SELECT * FROM cte` antes.
- **Join com dimensão Tipo 2 sem considerar validade:** mistura versões e distorce geografia/segmentação histórica (o Vídeo 6.4 mostra a correção).
- **Confundir indicador com KPI:** o número bruto sai da fato; o KPI é a leitura com contexto/meta, calculada na consulta/BI.

### Checklist da Aula 06

- [ ] QoQ de ticket médio por canal e score de agência executados CTE a CTE
- [ ] KPI de liquidez e KPI de MIX executados e conferidos
- [ ] Desalinhamento geográfico entendido nas duas versões de join

---

## Aula 07 · Análises Avançadas e Otimização

### Objetivo

Aplicar análises avançadas sobre o DW: Pareto/Curva ABC por participação acumulada e funções de janela para acumulado no ano, rolling de 3/6/12 meses e média móvel.

### Antes de começar

- DW carregado; familiaridade com CTEs e com `LAG` (Aula 05).
- Arquivos: `Consultas analíticas/5573 - Vídeo 7.1 - Comandos.sql` e `7.2`.

### Passo a passo

#### Passo 1 — Análise de Pareto e Curva ABC (Vídeo 7.1)

A consulta é construída em etapas nomeadas nas CTEs do arquivo: `base` (agregação inicial), `ordenada` (ranking pelo valor), `kpis` (participações) e a classificação final da **Curva ABC baseada no % acumulado do valor**. As linhas de conferência de cada CTE estão no arquivo (comentadas como `-- SELECT * FROM base;` etc.) — descomente/execute uma a uma para acompanhar a construção.

#### Passo 2 — Acumulado e rolling com janela (Vídeo 7.2)

Consultas registradas no arquivo:

- **Valor acumulado por ano** — e a mesma consulta **sem o `PARTITION BY`**, para comparar o efeito de reiniciar (ou não) o acumulado a cada ano.
- **Rolling 3 Months (R3M)** do valor transacionado; depois **Rolling 6** e **Rolling 12** meses.
- **Rolling 12 dentro de cada regional** (janela particionada por regional).
- **Média móvel de 3 meses do saldo líquido por tipo de conta.**

A regra de leitura das janelas, anotada no próprio arquivo:

```sql
-- UNBOUNDED PRECEDING → CURRENT ROW = acumulado total
-- 2 PRECEDING → CURRENT ROW = janela de 3 meses
-- 11 PRECEDING → CURRENT ROW = janela de 12 meses
```

Ou seja: `ROWS BETWEEN n PRECEDING AND CURRENT ROW` soma a linha atual com as `n` anteriores — janela de `n + 1` meses. E o `PARTITION BY` define onde a janela "recomeça" (por ano, por regional, por tipo de conta).

**Cortes da Curva ABC confirmados:** classe **A** até 80% do valor acumulado, **B** de 80% a 95% e **C** acima de 95%. No vídeo 7.2, a média móvel de 3 meses usa janela `ROWS`/`RANGE` sobre os meses ordenados.

### Resultado esperado

Curva ABC classificando os itens pela participação acumulada; séries com acumulado anual, R3M/R6M/R12M e média móvel executadas e conferidas.

### Erros comuns

- **Janela sem `ORDER BY` temporal:** acumulado/rolling sem ordem cronológica não significa nada.
- **Esquecer o `PARTITION BY`:** o acumulado atravessa anos/regionais e mistura contextos (o arquivo mostra os dois lados de propósito).
- **Confundir `2 PRECEDING` com janela de 2 meses:** são 2 anteriores + a atual = 3 meses.

### Checklist da Aula 07

- [ ] Pareto/Curva ABC executada etapa a etapa (`base` → `ordenada` → `kpis`)
- [ ] Acumulado com e sem `PARTITION BY` comparado
- [ ] Rolling 3/6/12 e média móvel de 3 meses executados

---

## Aula 07 (continuação) · Otimização de performance no Data Warehouse

Tema tratado diretamente na Aula 07, com prática guiada: criar índice nas colunas de filtro/`JOIN`, medir com `EXPLAIN`, criar view, montar tabela resumida com CTAS, particionar com `ALTER TABLE ... PARTITION BY RANGE` por período e comparar a medição antes/depois de cada mudança.

### Objetivo

Saber onde o DW perde performance e quais alavancas usar: índices (e seu custo), `EXPLAIN`, views, tabelas sumarizadas e particionamento — sem quebrar a carga.

### Antes de começar

- DW carregado e consultas das Aulas 05–07 funcionando: otimizar só faz sentido sobre consulta real.

### Passo a passo

- **Impacto dos índices.** Embora as conexões entre tabelas (PKs e FKs) já sejam eficientes por padrão, as análises raramente se limitam a elas: os usuários filtram ou agrupam por atributos descritivos, como cidade ou tipo de produto. Se essas colunas não tiverem índices, o sistema examina cada linha da tabela, o que fica lento conforme o volume cresce. Além disso, agrupar (`GROUP BY`) ou ordenar (`ORDER BY`) sem índices exige que o sistema organize tudo manualmente, consumindo muita memória e, em casos extremos, gravando dados temporários em disco, o que desacelera drasticamente a consulta. (No projeto, os índices `(cod, valid_to)` das dimensões Tipo 2 são esse princípio aplicado ao lookup.)
- **Custo dos índices.** Índices aceleram consultas, mas têm custo: a cada inserção, alteração ou remoção, o sistema atualiza os dados **e** todas as estruturas de índice. Em grandes volumes de carga, isso torna a atualização mais lenta e consome mais recursos. O desafio é o equilíbrio: acelerar a leitura sem comprometer demais a velocidade de carga.
- **Dimensões do Tipo 2.** Para as tabelas que registram histórico, é vital encontrar a versão correta de um registro num determinado período, através dos campos de validade. Indexar esses campos combinados com o identificador da dimensão permite localizar rapidamente a informação correta.
- **Comando `EXPLAIN`.** Para entender como o sistema processa uma consulta e identificar gargalos: ele revela o "plano de execução", mostrando se os índices estão sendo utilizados ou se o sistema está varrendo tabelas inteiras. Analisar esse plano é fundamental para otimizar e garantir que os índices criados realmente tragam benefícios.

  ```sql
  -- Exemplo genérico de uso:
  EXPLAIN SELECT ... FROM fato_transacoes WHERE ...;
  ```

- **Views.** Consultas pré-salvas que organizam e padronizam lógicas complexas: em vez de reescrever a mesma lógica várias vezes, a view a centraliza, deixando o código mais limpo, fácil de ler e manter. Se uma regra de negócio muda, basta ajustar a view e todas as consultas que a utilizam são atualizadas automaticamente. Views **não** melhoram a performance diretamente (o sistema ainda executa a consulta por trás delas), mas são excelentes para consistência e manutenção.
- **Views materializadas e tabelas sumarizadas.** Quando a performance é crítica e o banco não oferece views materializadas (que armazenam fisicamente o resultado de uma consulta), criam-se **tabelas sumarizadas**: tabelas físicas com dados já agregados ou pré-processados. Os relatórios consultam dados já prontos, reduzindo drasticamente o tempo de processamento. A desvantagem: a carga fica mais complexa, pois essas tabelas precisam ser atualizadas regularmente. (As fatos mensais do projeto, `fato_engajamento_cliente` e `fato_performance_agencia`, são esse princípio: agregação pronta em vez de recalcular tudo da fato transacional.)
- **Particionamento de tabelas.** Para tabelas que crescem muito (milhões ou bilhões de linhas), divide-se fisicamente uma tabela grande em partes menores, mantendo a aparência de uma única tabela para quem consulta. O critério mais comum é o tempo (por ano ou mês), pois a maioria das análises envolve recortes temporais. Quando a consulta filtra por esse critério, o sistema acessa apenas as partições relevantes. **Mas atenção:** o particionamento só traz benefícios se a coluna de partição for consistentemente usada nos filtros; caso contrário, o sistema lê todas as partes e a complexidade adicional não traz ganhos.
- **Práticas essenciais de manutenção.** A manutenção de um DW é contínua: manter as estatísticas do banco sempre atualizadas, revisar os índices periodicamente (as necessidades de consulta mudam), monitorar as consultas mais lentas, evitar trazer colunas desnecessárias (`SELECT *`) e mover cálculos complexos para o processo de carga sempre que possível. Documentar todas as decisões de performance é crucial para a sustentabilidade e evolução do sistema.

### Resultado esperado

Diante de uma consulta lenta, você sabe rodar `EXPLAIN`, decidir entre índice, sumarização e particionamento — e justificar o custo de cada um na carga.

### Erros comuns

- **Indexar tudo:** leitura rápida, carga inviável. Índice é equilíbrio, não coleção.
- **Achar que view acelera:** view organiza; quem acelera é índice/sumarização/partição.
- **Particionar sem filtrar pela coluna de partição:** complexidade sem ganho.

### Checklist de performance

- [ ] Sei usar `EXPLAIN` para ver se há varredura completa
- [ ] Sei explicar o custo de índice na carga
- [ ] Sei quando usar tabela sumarizada e quando particionar

---

## Aula 07 (continuação) · Governança de dados no Data Warehouse

Governança aparece só na Aula 07, fechando o curso: depois de modelar, carregar, consultar e otimizar, é o tema que garante confiança no DW.

### Objetivo

Entender por que construir o DW não basta: garantir que o que está dentro dele seja confiável, compreensível, seguro e auditável para toda a organização.

### Antes de começar

- Nenhum pré-requisito técnico: é o tema que amarra modelagem, ETL e consultas.

### Passo a passo

Imagine um grande armazém de informações, o nosso "data warehouse". Não basta construí-lo com a melhor tecnologia; é crucial garantir que tudo o que está lá dentro seja confiável e compreensível para todos. É aí que entra a **governança de dados**: um conjunto de práticas que assegura que todos, de quem analisa os dados até a alta direção, confiem plenamente nos números que veem. Não é apenas sobre quem pode acessar o quê, mas sobre como os dados são gerenciados desde o momento em que nascem até serem usados para tomar decisões.

**Os quatro pilares:**

- **Confiabilidade**: os dados precisam ser corretos, consistentes e refletir a realidade do negócio.
- **Disponibilidade**: as informações devem estar acessíveis quando necessário, de forma previsível e estável.
- **Segurança**: proteger dados sensíveis, controlar quem pode vê-los, rastrear seu uso e garantir conformidade com as leis.
- **Clareza**: todos precisam entender o significado dos dados, sua granularidade e as regras por trás deles.

**Linhagem de dados.** Conceito-chave da governança: um mapa detalhado que mostra a jornada de cada informação. Se você vê um número em um relatório, a linhagem permite saber exatamente de onde ele veio, por quais transformações passou e como chegou até ali. Vital para entender as regras de negócio aplicadas e investigar rapidamente se algo parece errado.

**Qualidade dos dados.** Não importa quão bem construído seja o armazém: se os dados não forem de boa qualidade, todo o esforço perde o sentido. A qualidade precisa ser monitorada continuamente:

- **Completude**: campos essenciais não podem estar vazios.
- **Consistência**: os números precisam "fechar" e não se contradizer.
- **Acurácia**: os dados representam fielmente os eventos reais.
- **Integridade**: evitar duplicações e garantir que as relações entre os dados estejam corretas.

Para manter essa qualidade, os processos de carga (ETL) devem incorporar **controles automáticos**: validar volumes, identificar duplicidades e garantir que as regras de versionamento de dados históricos sejam seguidas. (No projeto, os testes de lookup e as validações de período da Aula 04 são esse princípio em miniatura.)

**Documentação.** Pilar essencial: um manual de instruções completo do armazém. Cada tabela, cada coluna e cada regra de cálculo de indicadores precisa estar claramente explicada. Boa documentação torna o sistema transparente, fácil de manter e de auditar. (A matriz dimensão-indicador da Aula 02 é o primeiro documento desse tipo.)

**Compliance e segurança.** Em muitos setores, não é só boa prática, é exigência legal: controlar acesso com base em funções, separar ambientes de desenvolvimento e produção, mascarar dados sensíveis e manter trilhas de auditoria registrando quem fez o quê.

Com todos esses elementos em prática, o armazém de dados se torna um ativo estratégico, confiável e pronto para apoiar as decisões mais importantes da organização.

### Resultado esperado

Você consegue defender, para qualquer número do DW: de onde veio (linhagem), como é calculado (documentação), como a qualidade é controlada (ETL) e quem pode ver (segurança/compliance).

### Erros comuns

- **Governança como "permissão de acesso" apenas:** ela cobre confiabilidade, disponibilidade, segurança e clareza — do nascimento do dado ao uso.
- **Qualidade conferida só no relatório:** o controle tem que estar no ETL, antes de o dado errado entrar.
- **Regra de cálculo só na cabeça de quem fez:** sem documentação, o número não é auditável.

### Checklist de governança

- [ ] Sei explicar os quatro pilares e o conceito de linhagem
- [ ] Sei os quatro aspectos de qualidade monitorados
- [ ] Sei o papel de documentação, compliance e trilhas de auditoria

---

## Glossário rápido

| Termo | Significado |
|---|---|
| **OLTP** | Banco transacional: registra eventos em tempo real, otimizado para escrita |
| **OLAP / DW** | Data Warehouse: dados históricos desnormalizados, otimizado para leitura e análise |
| **Modelagem multidimensional** | Modelagem orientada a perguntas de negócio: fatos (o quê) x dimensões (como) |
| **Tabela de fato** | Registra os eventos de negócio e as métricas numéricas |
| **Dimensão** | Tabela descritiva que contextualiza os fatos (cliente, agência, tempo...) |
| **Atributo dimensional** | Campo da dimensão usado para filtrar, agrupar ou segmentar |
| **Hierarquia** | Atributos organizados do consolidado ao detalhado (ano → mês → dia) |
| **Granularidade** | Nível mais básico de detalhe de uma fato (transacional, diária, mensal...) |
| **Indicador** | Métrica bruta que quantifica um evento ou estado do negócio |
| **KPI** | Indicador com contexto e meta; calculado na consulta/BI, não armazenado |
| **Métrica aditiva** | Pode ser somada em qualquer dimensão, inclusive tempo |
| **Métrica semi-aditiva** | Soma em algumas dimensões, mas não no tempo (ex.: saldo) |
| **Métrica não aditiva** | Não se soma (média, taxa, percentual); calcula-se na consulta |
| **Modelo estrela** | Fato central cercada por dimensões desnormalizadas; bom para performance |
| **Modelo snowflake** | Cada nível da hierarquia em tabela separada; bom para manutenção |
| **Matriz dimensão-indicador** | Documento de requisitos que cruza indicadores e dimensões |
| **Surrogate key** | Chave substituta numérica do DW, independente do código da fonte |
| **Código natural** | Código original do sistema transacional, mantido como atributo |
| **Lookup** | Conversão do código natural na surrogate key durante o ETL |
| **Atributo degenerado** | Detalhe do evento guardado na própria fato, sem virar dimensão |
| **ETL** | Extract, Transform, Load: extrair, transformar e carregar |
| **Stage / ADS / DW** | Camadas do ETL: recebe, organiza e analisa |
| **Carga inicial / incremental** | Primeira carga (máximo histórico) / cargas seguintes (só o novo ou alterado) |
| **SCD Tipo 1** | Mudança sobrescreve o valor; sem histórico |
| **SCD Tipo 2** | Mudança cria nova versão com `valid_from`/`valid_to`; histórico completo |
| **SCD Tipo 3** | Guarda valor atual e anterior em colunas separadas; histórico limitado |
| **UPSERT** | Inserir se não existe, atualizar se existe (`ON DUPLICATE KEY UPDATE`) |
| **CTE** | `WITH nome AS (...)`: consulta nomeada reutilizável dentro do SQL |
| **LAG** | Função de janela que traz o valor da linha anterior |
| **Rolling (R3M/R6M/R12M)** | Janela móvel dos últimos 3/6/12 meses |
| **Curva ABC / Pareto** | Classificação por participação acumulada no valor total |
| **EXPLAIN** | Mostra o plano de execução de uma consulta |
| **Tabela sumarizada** | Tabela física com dados pré-agregados para acelerar relatórios |
| **Particionamento** | Dividir fisicamente uma tabela grande (geralmente por tempo) |
| **Governança de dados** | Práticas de confiabilidade, disponibilidade, segurança e clareza dos dados |
| **Linhagem de dados** | Mapa da origem e das transformações de cada informação |

---

## Modelo para as próximas aulas

Copie esta estrutura a cada nova aula. É assim que vamos manter o padrão:

```markdown
## Aula XX · Nome da aula

### Objetivo
O que consigo fazer ao final, em uma ou duas frases.

### Antes de começar
- O que precisa estar pronto (conta, pasta, tabela, arquivo).

### Passo a passo
1. Ação concreta, na ordem de execução.
2. Próxima ação, com o nome exato do botão/menu.

### Código da aula
Comandos prontos para copiar, com comentário do que cada um faz.

### Resultado esperado
Como confirmar que funcionou (o que aparece na tela).

### Erros comuns
- Erro provável: causa e como resolver.

### Checklist
- [ ] Item executado e conferido
```
