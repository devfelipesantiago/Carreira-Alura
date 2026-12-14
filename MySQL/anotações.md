# Engenharia de Dados: Do SQL ANSI ao Mundo Real com MySQL (Alura)

> **Objetivo destas anotações:** ser um guia prático de consulta. Quem ler deve conseguir entender os conceitos e executar os comandos mesmo sem ter assistido às aulas.

> Os arquivos de comandos da pasta são numerados como `5572 - Vídeo X.Y`, então a estrutura abaixo segue essa numeração (aula = primeiro número, vídeo = segundo). Não há arquivos dos vídeos 1.x, 3.1, 4.2, 5.3 e 8.1 na pasta — o conteúdo deles foi conferido no curso e resumido nos passos correspondentes.

## Como usar este documento

Para cada aula, siga sempre esta ordem:

1. **Objetivo** — o que você vai conseguir fazer ao final.
2. **Antes de começar** — o que precisa estar pronto.
3. **Passo a passo** — ações na ordem em que devem ser executadas.
4. **Código** — comandos prontos para copiar e adaptar (os reais dos arquivos `.sql` da pasta, salvo quando marcado como exemplo).
5. **Resultado esperado** — como confirmar que deu certo.
6. **Erros comuns** — o que verificar quando algo não funcionar.
7. **Checklist** — marque somente depois de executar, não apenas de assistir.

> **Regra de ouro:** conceito sem prática vira só leitura. Ao terminar cada aula, execute pelo menos um exemplo com suas próprias mãos e anote o resultado.

## Progresso do curso

| Aula | Tema | Vídeos com comandos na pasta | Status |
|---|---|---|---|
| 01 | Fundamentos do SQL Profissional e Introdução ao MySQL | — (só anotações) | Anotada |
| 02 | Consultas Fundamentais no MySQL com SupremaBank | 2.1 a 2.4 | Anotada |
| 03 | Trabalhando com JOINs | 3.2 a 3.4 | Anotada |
| 04 | Subqueries e CTEs em Análises Financeiras | 4.1, 4.3 e 4.4 | Anotada |
| 05 | DML, Transações e Integridade | 5.1, 5.2 e 5.4 | Anotada |
| 06 | Funções Avançadas, Datas, JSON | 6.1 a 6.4 | Anotada |
| 07 | Recursos Específicos do MySQL | 7.1 a 7.4 | Anotada |
| 08 | Índices, EXPLAIN e Boas Práticas de Performance (+ Conclusão) | 8.2 e 8.3 | Anotada |

## O projeto do curso

- **Empresa fictícia:** SupremaBank (o schema criado nos comandos se chama `suprema_bank`).
- **Domínio:** banco/financeiro — clientes, agências, contas e transações. É por isso que as anotações insistem tanto em integridade, auditoria e performance: em instituição financeira, erro de dado e consulta lenta são problema operacional, não detalhe.
- **Tabelas do estudo de caso:** `agencias`, `clientes`, `tipos_conta`, `status_conta`, `contas` e `transacoes` (esta última aparece a partir dos JOINs e ganha a coluna JSON `detalhes_json` na Aula 06).
- **Relacionamentos centrais:** um cliente tem muitas contas (1:N); uma conta tem muitas transações (1:N); cada conta pertence a uma agência, tem um tipo e um status.
- **Ambiente padrão do curso:** MySQL Server 8 + MySQL Workbench instalados pelo MySQL Installer no Windows, porta `3306`, serviço `MySQL80`, usuário `root` com `caching_sha2_password`; conexão `localhost` como root e teste com `SELECT VERSION();`. A pasta também tem um `docker-compose.yml` (`image: mysql:latest`, container `mysql`, porta `3306`, volume `dados-mysql`, banco inicial `alura`) como alternativa local dispensável. A senha de root fica definida nesse arquivo — não copie a senha para anotações nem para código versionado.
- **Arquivos de apoio na pasta:** os `.sql` por vídeo (comandos executados), os dumps de carga (`Dump DB`) e o arquivo `Boas práticas para performance no MySQL.md`, cujo conteúdo foi incorporado à Aula 08 deste documento.

### Como subir o ambiente alternativo (a partir do docker-compose da pasta)

```bash
# na pasta MySQL/
docker compose up -d

# conferir se o container subiu
docker ps

# entrar no cliente MySQL dentro do container
docker exec -it mysql mysql -u root -p
```

**Resultado esperado:** o prompt `mysql>` aberto e `SHOW DATABASES;` listando os bancos, incluindo `alura`.

O ambiente padrão do curso é o **MySQL Workbench** conectado ao MySQL Server 8 local; o Docker da pasta é só uma alternativa dispensável para reproduzir os mesmos comandos SQL.

---

## Aula 01 · Fundamentos: o MySQL, schemas, tipos e integridade

### Objetivo

Entender de onde o MySQL veio, como ele organiza os dados (database/schema), quais tipos usar em cada coluna e como chaves e restrições garantem a integridade do modelo do SupremaBank.

### Antes de começar

- Ambiente MySQL acessível: Workbench conectado ao MySQL Server 8 local (padrão do curso) ou o Docker da pasta.
- Nenhuma tabela ainda: esta aula é conceitual, a criação das tabelas vem no vídeo 2.1.

### Passo 1 — Conhecer a evolução e o impacto do MySQL (vídeos 1.1 a 1.4)

A aula abre com o roteiro e os pré-requisitos (1.1), compara SQL ANSI × dialeto do MySQL (1.2), instala o ambiente (1.3) e fecha com schemas, tipos e integridade — PK, FK, `NOT NULL`, `UNIQUE`, `CHECK` e `ENUM` (1.4), detalhados nos passos abaixo.

- Surgiu nos anos 90 e virou o banco preferido para desenvolvimento web (Linux, Apache, MySQL, PHP — a pilha **LAMP**).
- Passou pela Sun Microsystems e foi adquirido pela **Oracle**.
- O fork **MariaDB** surgiu por receio de que o MySQL se tornasse proprietário, mas ele permaneceu aberto (versões Community e Enterprise).
- Evoluiu com excelente desempenho, administração mais simples e suporte massivo para a nuvem.
- Tem uma comunidade gigantesca e é testado em milhões de implementações.
- É usado em sistemas transacionais de alto volume, ETL, APIs, microsserviços e dados semiestruturados (tipo JSON).
- Tem funções poderosas de data e tempo para auditorias e rastreamento de eventos (Aula 06).

### Passo 2 — Entender o padrão SQL ANSI (SQL11)

- É o ponto de partida e o padrão base da linguagem SQL.
- Define o núcleo comum que todas as implementações de bancos de dados devem ter.
- Padroniza comandos como `SELECT`, `INSERT`, `UPDATE`, `DELETE`, JOINs básicos e funções essenciais.
- Na prática: o que você aprende aqui (SELECT, JOIN, GROUP BY) transfere para outros bancos; o que é específico do MySQL (ex.: `LIMIT 5, 5`, `JSON_EXTRACT`, `DELIMITER`) precisa ser adaptado ao trocar de banco.

### Passo 3 — Organizar os dados: database = schema

- **Database vs. Schema:** no MySQL, os dois termos são sinônimos e representam um contêiner organizado para armazenar objetos de banco de dados.
- **Estrutura do schema:** um schema pode conter tabelas, views, procedimentos, funções e permissões.
- **Organização empresarial:** schemas costumam ser organizados por domínio de negócio (clientes, operações), ambiente (desenvolvimento, produção) ou sistema (aplicativo web, CRM).
- **Visualização no Workbench:** o MySQL Workbench permite explorar os componentes de um schema — tabelas, colunas, chaves, índices e metadados.

### Passo 4 — Escolher os tipos de dados essenciais

| Grupo | Tipo | Uso |
|---|---|---|
| Numérico | `INT` | Números inteiros |
| Numérico | `BIGINT` | Inteiros grandes |
| Numérico | `DECIMAL`, `FLOAT`, `DOUBLE` | Números com casas decimais |
| Texto | `VARCHAR` | Texto de comprimento variável |
| Texto | `CHAR` | Texto de comprimento fixo |
| Texto | `TEXT` | Textos longos |
| Data e tempo | `DATE` | Apenas data |
| Data e tempo | `DATETIME` | Data e hora |
| Data e tempo | `TIMESTAMP` | Data e hora com fuso horário |
| Data e tempo | `YEAR` | Apenas ano |
| Outros | `JSON` | Dados JSON nativos (MySQL 8+) |
| Outros | `ENUM`, `SET` | Categorias predefinidas |

> **Atenção ao dinheiro:** as anotações originais diziam "evitar `FLOAT` para dados financeiros, preferindo `DOUBLE` pela precisão". O correto é ir além: para valor financeiro, use **`DECIMAL`** (precisão exata) — é o que o próprio schema do curso faz (`saldo_inicial DECIMAL(15,2)`). `FLOAT` e `DOUBLE` são aproximações binárias e acumulam erro de centavos.

### Passo 5 — Garantir integridade: chaves, restrições e InnoDB

- **Chave primária (Primary Key):** identifica unicamente cada linha da tabela. Fundamental para consultas rápidas, atualizações corretas e manutenção da integridade do modelo.
- **Chave estrangeira (Foreign Key):** estabelece a conexão e o relacionamento entre tabelas e garante que as relações não se rompam (não existe conta apontando para cliente inexistente).
- **Regras de integridade referencial:**
  - `ON DELETE RESTRICT` — impede excluir um registro se houver dependências.
  - `ON DELETE CASCADE` — exclui os registros relacionados automaticamente.
  - `ON UPDATE` — controla atualizações em cascata.
- **Restrições adicionais:**
  - `NOT NULL` — o campo não pode ter valor nulo.
  - `UNIQUE` — os valores do campo são únicos na tabela.
  - `DEFAULT` — define um valor padrão para o campo.
  - `CHECK` — define condições para os valores do campo (suportado no MySQL 8+).
- **Motor de armazenamento InnoDB:** crucial para ambientes corporativos e sistemas de missão crítica. Suporta transações, chaves estrangeiras, bloqueio a nível de linha e integridade relacional completa. É o motor padrão e o que sustenta quase tudo neste curso (transações da Aula 05, locks, FKs).

### Resultado esperado

Você consegue explicar, sem consultar: por que database e schema são a mesma coisa no MySQL, qual tipo usar para dinheiro/data/texto, e o que PK, FK, `NOT NULL`, `UNIQUE`, `DEFAULT` e `CHECK` protegem.

### Erros comuns

- Usar `FLOAT`/`DOUBLE` para dinheiro e depois caçar diferença de centavos em relatório.
- Criar tabela sem chave primária "porque é só teste" e depois não conseguir atualizar/excluir uma linha específica com segurança.
- Confundir `VARCHAR` com `TEXT` para campos curtos e indexados (documento, número de conta): `VARCHAR` com tamanho definido é o certo.
- Achar que FK é só "documentação do relacionamento": ela bloqueia inserção/exclusão inválida de verdade.

### Checklist

- [ ] Sei diferenciar os tipos numéricos, de texto, de data e especiais.
- [ ] Sei o que PK e FK garantem e quando usar `RESTRICT` vs. `CASCADE`.
- [ ] Sei por que o InnoDB é o motor usado no curso.
- [ ] Ambiente MySQL subindo e acessível para a Aula 02.

---

## Aula 02 · Comandos básicos: criar o banco, ler e agregar

### Objetivo

Criar o schema `suprema_bank` e suas tabelas, carregar os dados de estudo e responder perguntas simples com `SELECT`, filtros, ordenação, paginação e agregações (`GROUP BY`/`HAVING`).

### Antes de começar

- MySQL acessível (Aula 01).
- Arquivos da pasta: `Comandos basicos/5572 - Vídeo 2.1 - Comandos.sql` (criação), `2.2 - Dump DB` (carga), `2.3` (leitura) e `2.4` (agregação).

### Passo 1 — Criar o schema e as tabelas (vídeo 2.1)

```sql
CREATE DATABASE suprema_bank
    DEFAULT CHARACTER SET utf8mb4
    DEFAULT COLLATE utf8mb4_general_ci;

USE suprema_bank;

CREATE TABLE agencias (
    id_agencia INT AUTO_INCREMENT PRIMARY KEY,
    codigo_agencia VARCHAR(10) NOT NULL,
    nome VARCHAR(100) NOT NULL,
    cidade VARCHAR(100),
    estado VARCHAR(2)
);

CREATE TABLE clientes (
    id_cliente INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    documento VARCHAR(20) NOT NULL UNIQUE,
    data_nascimento DATE,
    data_cadastro DATETIME DEFAULT NOW(),
    status ENUM('ATIVO','INATIVO','BLOQUEADO') DEFAULT 'ATIVO'
);

CREATE TABLE tipos_conta (
    id_tipo_conta INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(50) NOT NULL
);

CREATE TABLE status_conta (
    id_status INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(50) NOT NULL
);

CREATE TABLE contas (
    id_conta INT AUTO_INCREMENT PRIMARY KEY,
    id_cliente INT NOT NULL,
    id_agencia INT NOT NULL,
    id_tipo_conta INT NOT NULL,
    id_status INT NOT NULL,
    numero_conta VARCHAR(20) NOT NULL UNIQUE,
    saldo_inicial DECIMAL(15,2) DEFAULT 0,
    data_abertura DATE NOT NULL,
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente),
    FOREIGN KEY (id_agencia) REFERENCES agencias(id_agencia),
    FOREIGN KEY (id_tipo_conta) REFERENCES tipos_conta(id_tipo_conta),
    FOREIGN KEY (id_status) REFERENCES status_conta(id_status)
);
```

Repare como a Aula 01 aparece aqui: `AUTO_INCREMENT` nas PKs, `UNIQUE` em documento e número da conta, `ENUM` + `DEFAULT` no status, `DECIMAL(15,2)` no saldo e as quatro FKs de `contas`.

### Passo 2 — Carregar os dados (vídeo 2.2)

Execute o dump `Comandos basicos/5572 - Vídeo 2.2 - Dump DB copy.sql` para popular as tabelas. Sem carga, todos os SELECTs seguintes retornam vazio e você não valida nada.

**Resultado esperado:** `SELECT COUNT(*) FROM clientes;` retorna maior que zero (idem para `contas` e `agencias`).

### Passo 3 — Ler dados: SELECT, WHERE, ORDER BY, LIMIT (vídeo 2.3)

- `SELECT *` recupera todas as colunas — prático para exploração inicial, mas evite em produção para otimizar o desempenho.
- `SELECT coluna1, coluna2` seleciona só as colunas de interesse, melhorando a eficiência.
- `FROM tabela` indica de onde os dados serão extraídos.
- `WHERE` refina o resultado com condições. Textos e datas vão entre aspas simples; números, direto.

Operadores de filtro usados no curso:

| Operador | Para quê | Exemplo real |
|---|---|---|
| `=` | Igualdade exata | `WHERE status = 'ATIVO'` · `WHERE id_tipo_conta = 1` |
| `!=` | Diferença | `WHERE status != 'ATIVO'` |
| `>`, `<`, `>=`, `<=` | Maior/menor (datas e valores) | `WHERE data_nascimento > '1990-01-01'` · `WHERE saldo_inicial >= 1000` |
| `LIKE` | Padrão textual; `%` é curinga para qualquer sequência | `WHERE numero_conta LIKE '10%'` (começa com `10`) |
| `BETWEEN ... AND ...` | Intervalo inclusivo | `WHERE saldo_inicial BETWEEN 500 AND 2000` |
| `IN` | Qualquer um dos valores listados | `WHERE id_status IN (1, 3)` |

Ordenação e paginação:

- `ORDER BY nome ASC` — ascendente (padrão se não especificar); para texto, ordem alfabética.
- `ORDER BY saldo_inicial DESC` — descendente, do maior para o menor.
- **A ordem dos resultados não é garantida sem `ORDER BY` explícito.**
- `LIMIT 5` — só as 5 primeiras linhas.
- `LIMIT 5 OFFSET 5` — pula 5 e pega as próximas 5 (paginação).
- `LIMIT 5, 5` — sintaxe simplificada do MySQL, equivalente a `OFFSET 5 LIMIT 5`.
- Ordem das cláusulas: `SELECT`, `FROM`, `WHERE`, `ORDER BY`, `LIMIT`.

```sql
-- Combinando tudo (vídeo 2.3)
SELECT nome, data_cadastro
FROM clientes
WHERE status = 'ATIVO'
ORDER BY data_cadastro DESC
LIMIT 10;
```

### Passo 4 — Agregar dados: funções, GROUP BY e HAVING (vídeo 2.4)

Funções de agregação resumem, totalizam e consolidam dados — fundamentais para análises financeiras, relatórios e auditorias:

- `SUM` — soma dos valores de uma coluna.
- `AVG` — média dos valores.
- `COUNT` — número de linhas ou de valores não nulos.
- `MIN` — menor valor.
- `MAX` — maior valor.

**`GROUP BY`** aplica as agregações a subconjuntos: agrupa linhas com os mesmos valores em uma ou mais colunas e agrega dentro de cada grupo. Ex.: contar contas por cliente, somar saldo por agência. Agrupamento múltiplo separa as colunas por vírgula.

**`HAVING`** filtra **depois** da agregação: o `WHERE` filtra linhas individuais antes de agrupar; o `HAVING` filtra os grupos já formados pelos valores agregados. Ele sempre vem depois do `GROUP BY`. Ex.: agências com soma de saldos acima de um valor; clientes com mais de uma conta.

```sql
SELECT COUNT(*) AS total_contas FROM contas;

SELECT id_cliente, COUNT(*) AS qtd_contas
FROM contas
GROUP BY id_cliente;

SELECT id_agencia, SUM(saldo_inicial) AS total_saldo
FROM contas
GROUP BY id_agencia
HAVING SUM(saldo_inicial) > 10000;

SELECT id_cliente, COUNT(*) AS qtd_contas
FROM contas
GROUP BY id_cliente
HAVING COUNT(*) > 1;

-- Agrupamento múltiplo: saldo médio por tipo de conta em cada agência
SELECT id_agencia, id_tipo_conta, AVG(saldo_inicial) AS media_saldo
FROM contas
GROUP BY id_agencia, id_tipo_conta;
```

**Ordem de escrita da consulta agregada:** `SELECT` (colunas e agregações) → `FROM` → `WHERE` (filtra linhas, opcional) → `GROUP BY` (agrupa) → `HAVING` (filtra grupos, opcional) → `ORDER BY` (ordena o final). O vídeo 2.4 fecha com os "três passos mentais": filtrar linhas, agrupar, filtrar grupos.

```sql
SELECT id_agencia, COUNT(*) AS qtd_contas
FROM contas
WHERE saldo_inicial > 100
GROUP BY id_agencia
HAVING COUNT(*) > 2;
```

### Resultado esperado

Schema criado, tabelas populadas e você respondendo: quantas contas existem, saldo total/médio/mínimo/máximo, contas por cliente, agências acima de R$ 10.000 em saldo e clientes com mais de uma conta.

### Erros comuns

- Esquecer o `USE suprema_bank;` e criar/consultar tabela no banco errado (`No database selected`).
- Usar aspas duplas para texto (`WHERE status = "ATIVO"`) — no MySQL, texto é aspas simples.
- Filtrar agregado no `WHERE` (`WHERE COUNT(*) > 1`) — isso é `HAVING`.
- Paginar com `LIMIT`/`OFFSET` sem `ORDER BY`: as páginas podem repetir ou pular registros entre execuções.
- `SELECT *` em tabela grande só para "dar uma olhada" — use `LIMIT`.

### Checklist

- [ ] Schema `suprema_bank` criado e dump carregado.
- [ ] Sei filtrar com `=`, `!=`, comparações, `LIKE`, `BETWEEN` e `IN`.
- [ ] Sei ordenar e paginar com `ORDER BY` + `LIMIT`/`OFFSET`.
- [ ] Sei a diferença entre `WHERE` e `HAVING` e uso as 5 funções de agregação.

---

## Aula 03 · JOINs: combinando tabelas

### Objetivo

Combinar clientes, contas, agências e transações em relatórios únicos, sabendo quando usar `INNER`, `LEFT`, `RIGHT` e o `FULL JOIN` simulado — inclusive para achar quem **não** tem correspondência (cliente sem conta, conta sem transação).

### Antes de começar

- Tabelas da Aula 02 criadas e populadas, incluindo `transacoes` (o dump do vídeo 3.2 traz a carga com transações).

### Passo 1 — Entender por que JOIN existe (vídeo 3.1)

O vídeo 3.1 apresenta o JOIN como essencial: como os dados são **normalizados** em várias tabelas para não repetir informação, é o JOIN que remonta a visão completa na hora da consulta.

- **O que são:** mecanismos para combinar dados de duas ou mais tabelas.
- **Importância:** essenciais no mundo corporativo e financeiro para uma visão completa e integrada. Consulta em uma tabela só é insuficiente em sistema relacional complexo.
- **Contexto:** conectar entidades como clientes, contas e transações para gerar relatórios e análises significativas.

**Tipos de relação:**

- **Um para um (1:1):** rara; estende atributos de uma entidade em tabela separada.
- **Um para N (1:N):** a mais comum. Um cliente tem muitas contas; uma conta tem muitas transações.
- **N para M (N:M):** usa tabela intermediária. Um cliente pode ter vários produtos financeiros e um produto pode ser de vários clientes.

**O que os JOINs resolvem no dia a dia:** integração de dados (transformam dados desconectados em informação coesa), relatórios complexos (nome do cliente + saldo, transações com tipo e descrição) e análises (comportamento financeiro, KPIs, investigação de fraude).

### Passo 2 — INNER JOIN: só quem tem correspondência (vídeo 3.2)

O `INNER JOIN` é a operação mais comum: funciona como interseção e retorna apenas registros com correspondência em todas as tabelas da junção — só dados válidos e consistentes, sem registros "órfãos".

```sql
SELECT
    clientes.id_cliente,
    clientes.nome,
    contas.id_conta,
    contas.numero_conta,
    contas.data_abertura
FROM clientes
INNER JOIN contas
       ON clientes.id_cliente = contas.id_cliente;
```

Sobre o resultado do JOIN você ainda aplica:

- **Filtros (`WHERE`):** ex. `WHERE transacoes.valor > 50` (transações acima de determinado valor; no arquivo do vídeo o comentário diz "acima de 500", mas o código filtra `> 50` — vale o código).
- **Agregações (`SUM`, `GROUP BY`):** ex. `SUM(transacoes.valor) GROUP BY clientes.nome` para o total movimentado por cliente.

**Boas práticas:**

- Identifique PKs e FKs antes: é assim que você enxerga como as tabelas se conectam.
- Use **alias** (`c.nome` em vez de `clientes.nome`) para consultas mais curtas e legíveis.
- Aplique filtros depois do JOIN, sem comprometer a lógica da junção.
- Confira o número de linhas: o `INNER JOIN` geralmente retorna menos linhas que as tabelas individuais, pois elimina quem não tem correspondência.

### Passo 3 — OUTER JOINs: preservando quem não tem correspondência (vídeo 3.3)

- **LEFT JOIN:** preserva todos os registros da tabela à esquerda (a do `FROM`) e traz os correspondentes da direita; sem correspondência, os campos da direita vêm `NULL`. Útil para achar clientes que não têm contas.
- **RIGHT JOIN:** o inverso — preserva todos os da direita. Na prática, costuma-se transformar em `LEFT JOIN` invertendo a ordem das tabelas.
- **FULL JOIN:** preserva todos os registros de ambas as tabelas, com `NULL` onde não há correspondência. **O MySQL não implementa `FULL JOIN` diretamente** — simula-se combinando `LEFT JOIN` e `RIGHT JOIN` com `UNION`.

```sql
-- Clientes SEM conta (padrão clássico: LEFT JOIN + IS NULL)
SELECT DISTINCT
    clientes.id_cliente,
    clientes.nome,
    numero_conta
FROM clientes
LEFT JOIN contas
       ON clientes.id_cliente = contas.id_cliente
WHERE contas.id_cliente IS NULL;

-- Tipos de conta nunca utilizados
SELECT tipos_conta.nome
FROM tipos_conta
LEFT JOIN contas ON tipos_conta.id_tipo_conta = contas.id_tipo_conta
WHERE contas.id_conta IS NULL;

-- Contas abertas sem depósitos/transações
SELECT contas.numero_conta
FROM contas
LEFT JOIN transacoes
       ON contas.id_conta = transacoes.id_conta
WHERE transacoes.valor IS NULL;

-- Simulando o FULL JOIN
SELECT *
FROM clientes
LEFT JOIN contas ON clientes.id_cliente = contas.id_cliente
UNION
SELECT *
FROM clientes
RIGHT JOIN contas ON clientes.id_cliente = contas.id_cliente;
```

**Processo mental para consultas grandes:**

1. **Tabela principal:** a mais importante é o ponto de partida.
2. **Tabelas relacionadas diretamente:** conecte as que têm relação direta com a principal.
3. **Tabelas dependentes:** adicione as que dependem das já conectadas.
4. **Tabelas auxiliares:** inclua adicionais se necessário.
5. **Filtros, ordenações e agrupamentos:** por último, para refinar.

### Passo 4 — JOINs múltiplos e relatórios completos (vídeo 3.4)

```sql
-- Relatório completo: cliente + conta + agência (com alias)
SELECT
    c.nome AS cliente,
    ct.numero_conta,
    ag.nome AS agencia,
    ag.cidade,
    ag.estado
FROM clientes c
INNER JOIN contas ct ON c.id_cliente = ct.id_cliente
INNER JOIN agencias ag ON ct.id_agencia = ag.id_agencia;

-- Clientes com contas, mesmo sem transações (INNER + LEFT)
SELECT c.nome, ct.numero_conta, t.id_transacao, t.valor
FROM clientes c
INNER JOIN contas ct ON c.id_cliente = ct.id_cliente
LEFT JOIN transacoes t ON ct.id_conta = t.id_conta
ORDER BY c.nome;

-- Volume total movimentado por cliente (quem não movimentou aparece com 0/NULL)
SELECT
    c.nome AS cliente,
    COUNT(t.id_transacao) AS qtd_transacoes,
    SUM(t.valor) AS total_movimentado
FROM clientes c
INNER JOIN contas ct ON c.id_cliente = ct.id_cliente
LEFT JOIN transacoes t ON ct.id_conta = t.id_conta
GROUP BY c.nome
ORDER BY total_movimentado DESC;
```

O vídeo também monta: clientes sem transações nem contas (dois `LEFT JOIN` + `IS NULL`), JOIN múltiplo com tipos de conta e status, relatório financeiro cliente + conta + transações ordenado por nome e data, e volume de transações por tipo de conta.

### Resultado esperado

Você monta relatório cliente + conta + agência, total movimentado por cliente e as listas de "sem correspondência" (cliente sem conta, tipo de conta nunca usado, conta sem transação) sem duplicar linhas sem perceber.

### Erros comuns

- Esquecer o `ON` (ou errar a chave) e gerar produto cartesiano: o resultado explode em linhas.
- Usar `INNER JOIN` quando a pergunta é "quem **não** tem": isso é `LEFT JOIN` + `IS NULL`.
- Coluna ambígua (`nome` existe em clientes e agências): prefixe com alias (`c.nome`, `ag.nome`).
- Somar com JOIN que multiplica linhas (ex.: juntar contas e transações e somar `saldo_inicial`): o saldo repete por transação e o total infla. Agregue antes de juntar (Aula 04) ou some só a coluna do lado "muitos".
- Achar que `RIGHT JOIN` é obrigatório: inverter as tabelas e usar `LEFT JOIN` lê melhor.

### Checklist

- [ ] Sei a diferença entre `INNER`, `LEFT`, `RIGHT` e `FULL` (simulado).
- [ ] Sei achar registros sem correspondência com `LEFT JOIN` + `IS NULL`.
- [ ] Uso alias e prefixo de tabela em toda consulta com JOIN.
- [ ] Confiro a contagem de linhas antes/depois do JOIN.

---

## Aula 04 · Subconsultas e CTEs: cálculos em etapas

### Objetivo

Resolver perguntas que exigem cálculo intermediário (acima da média, total por cliente, ranking, transações atípicas) com subconsultas e, principalmente, com CTEs organizadas em etapas legíveis de relatório.

### Antes de começar

- Aulas 02 e 03 dominadas (agregação e JOIN são a base de tudo aqui).
- Arquivos: `CTEs/5572 - Vídeo 4.1` (subconsultas), `4.3` (CTEs com agregações) e `4.4` (relatórios completos).

### Passo 1 — Subconsultas: consulta dentro da consulta (vídeo 4.1)

Subconsultas (consultas aninhadas) são executadas dentro de outra consulta: produzem um resultado intermediário que a consulta externa usa. São essenciais quando a análise exige etapas de cálculo antes do resultado final.

Uma subconsulta pode produzir **um único valor**, **uma lista de valores** ou **uma tabela intermediária**. Problemas típicos que ela resolve:

- Encontrar a primeira/última transação de cada conta.
- Identificar clientes com movimentação acima da média.
- Listar contas com saldo maior que o saldo médio geral.
- Filtrar transações acima de um percentual ou valor específico.
- Determinar clientes que fizeram mais transações que a média geral.

**Subconsulta no WHERE** — filtra com base em cálculo dinâmico (se adapta quando os dados mudam). Ex.: contas cujo `saldo_inicial` é maior que a média de todos os saldos.

```sql
-- Sintaxe geral
SELECT * FROM tabela
WHERE coluna > (SELECT AVG(coluna) FROM tabela);
```

**Subconsulta no SELECT** — cria coluna calculada linha a linha. Ex.: total de transações de cada cliente. A subconsulta referencia a linha atual da consulta externa (correlacionada) e roda para cada linha do resultado.

```sql
SELECT
    c.id_cliente,
    c.nome,
    (
        SELECT COUNT(*)
        FROM transacoes t
        JOIN contas cc ON cc.id_conta = t.id_conta
        WHERE cc.id_cliente = c.id_cliente
    ) AS total_transacoes
FROM clientes c;
```

**Subconsulta no FROM (tabela derivada)** — cria uma tabela virtual temporária usada como tabela real pela consulta externa. Ex.: calcular o total movimentado por `id_conta` e depois fazer JOIN com `contas`. Permite encadear o raciocínio e deixar cada etapa clara.

```sql
-- Sintaxe geral
SELECT coluna1, coluna2
FROM (
  SELECT coluna_subconsulta1, coluna_subconsulta2
  FROM tabela_origem_subconsulta
  WHERE condicao_subconsulta
  GROUP BY coluna_agrupamento_subconsulta
) AS nome_alias_da_subconsulta
JOIN outra_tabela ON condicao_join;
```

O vídeo 4.1 também traz: transações maiores que o valor máximo do mês passado, clientes com mais transações que a média geral, última data de transação de uma conta, média de movimentação comparada à média do banco e tabela derivada com total por conta agregado por cliente.

**Vantagens:** organização lógica, redução de JOINs em alguns casos, cálculos intermediários claros, modularidade.
**Desvantagens:** podem ser mais lentas que JOINs em alguns cenários e o excesso prejudica a legibilidade.

### Passo 2 — CTEs: nomear cada etapa com WITH (vídeo 4.2)

No vídeo 4.2, a CTE é introduzida **refatorando uma subquery** do cenário VideoFlowNow: em vez de consultas aninhadas difíceis de ler, cada etapa do cálculo ganha um nome e a consulta vira uma sequência de etapas nomeadas.

A estrutura começa com `WITH`, um nome para a CTE e o `SELECT` entre parênteses. Várias CTEs são separadas por vírgulas, uma CTE pode referenciar as anteriores e o `SELECT` final usa o resultado.

```sql
WITH nome_cte AS (SELECT ...),
     nome_outra_cte AS (SELECT ... FROM nome_cte)
SELECT ... FROM nome_outra_cte;
```

**Quando usar CTEs:**

- Consultas muito grandes, com muitos JOINs e subconsultas, que ficaram ilegíveis.
- Necessidade de reutilizar cálculos intermediários.
- Separação da lógica em etapas claras (fluxo de raciocínio).
- Transformações sequenciais de dados.

**Vantagens:** legibilidade, depuração etapa a etapa, cálculos encadeados, menos repetição de código, SQL mais organizado e profissional.

**Boas práticas:** nomes claros e autoexplicativos; evitar CTEs excessivamente grandes; usar só quando há benefício real de organização; alias claros no SELECT final; manter a ordem lógica das etapas.

### Passo 3 — CTEs com agregações: métricas financeiras (vídeo 4.3)

CTE + agregação (`SUM`, `AVG`, `COUNT`, `MIN`, `MAX`) é a base de relatórios financeiros e métricas: montante total por cliente, média de transações, operações por período, maior/menor transação, ticket médio e ranking de clientes.

Aplicações práticas trabalhadas:

- **Total movimentado por conta:** agregação de valores por `id_conta`.
- **Total por cliente:** CTEs combinadas somando as transações de todas as contas do cliente.
- **Ticket médio por tipo de conta:** média, contagem, máximo e mínimo agrupados pelo tipo.
- **Ranking de clientes:** função de janela `RANK()` sobre o volume financeiro.
- **Transações por mês:** contagem agrupada por ano e mês (`DATE_FORMAT`).
- **Clientes acima da média geral:** total transacionado maior que a média de todos.

**CTEs com JOINs:** as CTEs preparam e organizam os dados em etapas; os JOINs conectam as métricas preparadas às entidades (clientes, contas, tipos), enriquecendo a análise. É a estrutura de qualquer relatório financeiro corporativo.

### Passo 4 — Estrutura padrão de relatório com CTEs (vídeo 4.4)

A construção segue uma sequência lógica em três camadas:

**CTE 1 — Filtragem dos dados brutos.** Extrai o conjunto inicial por tempo ou filtros básicos, sem agregar nem transformar.

```sql
WITH ultimos_30_dias AS (
    SELECT *
    FROM transacoes
    WHERE data_transacao >= DATE_SUB(CURDATE(), INTERVAL 30 DAY)
)
```

**CTE 2 — Métricas intermediárias.** Usa a CTE anterior e agrega (soma, contagem, média) por uma chave, ex.: `id_conta`.

```sql
, total_por_conta AS (
    SELECT
        id_conta,
        SUM(valor) AS total_conta,
        COUNT(*) AS qtd_transacoes
    FROM ultimos_30_dias
    GROUP BY id_conta
)
```

**CTE 3 — Enriquecimento com JOINs.** Conecta os resultados a clientes, contas e tipos para adicionar contexto.

```sql
, total_por_cliente AS (
    SELECT
        c.id_cliente,
        c.nome,
        SUM(tc.total_conta) AS total_cliente,
        SUM(tc.qtd_transacoes) AS transacoes_cliente
    FROM clientes c
    JOIN contas ct ON c.id_cliente = ct.id_cliente
    JOIN total_por_conta tc ON ct.id_conta = tc.id_conta
    GROUP BY c.id_cliente, c.nome
)
```

**SELECT final — relatório limpo.** Só apresenta o resultado, com ordenação e filtros adicionais se necessário. Sem lógica de negócio complexa aqui: a lógica já foi preparada nas CTEs.

```sql
SELECT *
FROM total_por_cliente
ORDER BY total_cliente DESC;
```

**Exemplos práticos do vídeo 4.4:**

Contas ativas sem transações (`LEFT JOIN` + `IS NULL` dentro da CTE):

```sql
WITH contas_sem_transacoes AS (
    SELECT
        ct.id_conta,
        ct.numero_conta,
        c.nome AS cliente
    FROM contas ct
    LEFT JOIN transacoes t ON ct.id_conta = t.id_conta
    JOIN clientes c ON c.id_cliente = ct.id_cliente
    WHERE t.id_transacao IS NULL
      AND ct.id_status = 1  -- status 1 = ativa (confirmar na tabela status_conta)
)
SELECT * FROM contas_sem_transacoes;
```

Extrato resumido por tipo de conta (contagem, soma, média, máximo, mínimo):

```sql
WITH transacoes_tipos AS (
    SELECT
        tp.nome AS tipo_conta,
        t.valor
    FROM transacoes t
    JOIN contas ct ON t.id_conta = ct.id_conta
    JOIN tipos_conta tp ON ct.id_tipo_conta = tp.id_tipo_conta
)
SELECT
    tipo_conta,
    COUNT(*) AS total_transacoes,
    SUM(valor) AS volume_total,
    AVG(valor) AS ticket_medio,
    MAX(valor) AS maior_valor,
    MIN(valor) AS menor_valor
FROM transacoes_tipos
GROUP BY tipo_conta
ORDER BY volume_total DESC;
```

Ranking de clientes por movimento total (total por conta → total por cliente → `RANK()`):

```sql
WITH total_por_conta AS (
    SELECT id_conta, SUM(valor) AS total
    FROM transacoes
    GROUP BY id_conta
),
total_por_cliente AS (
    SELECT
        c.id_cliente,
        c.nome,
        SUM(tc.total) AS total_cliente
    FROM clientes c
    JOIN contas ct ON c.id_cliente = ct.id_cliente
    JOIN total_por_conta tc ON ct.id_conta = tc.id_conta
    GROUP BY c.id_cliente, c.nome
),
ranking AS (
    SELECT
        *,
        RANK() OVER (ORDER BY total_cliente DESC) AS posicao
    FROM total_por_cliente
)
SELECT *
FROM ranking
WHERE posicao <= 20;
```

Transações atípicas (valor maior que o dobro da média da conta):

```sql
WITH media_por_cliente AS (
    SELECT
        ct.id_conta,
        AVG(t.valor) AS media_cliente
    FROM transacoes t
    JOIN contas ct ON t.id_conta = ct.id_conta
    GROUP BY ct.id_conta
),
transacoes_acima_do_dobro AS (
    SELECT
        t.*,
        m.media_cliente
    FROM transacoes t
    JOIN media_por_cliente m ON t.id_conta = m.id_conta
    WHERE t.valor > (m.media_cliente * 2)
)
SELECT *
FROM transacoes_acima_do_dobro
ORDER BY valor DESC;
```

### Resultado esperado

Você escreve relatório em etapas nomeadas (filtrar → agregar → enriquecer → apresentar), depura rodando uma CTE por vez e entrega ranking de clientes e detecção de transações atípicas sem uma query monolítica ilegível.

### Erros comuns

- Subconsulta escalar retornando mais de uma linha (`Subquery returns more than 1 row`): faltou agregação ou filtro dentro dela.
- Tabela derivada sem alias no `FROM`: o MySQL exige alias.
- CTE gigante fazendo tudo de uma vez: perde o benefício de depurar por etapa.
- Agregar depois de JOIN que multiplica linhas (ver Aula 03): agregue na CTE **antes** de enriquecer.
- Comparar com média incluindo o próprio registro sem perceber — em "acima da média", defina se a média é geral, por conta ou por cliente (o exemplo de atípicas usa média por conta, apesar do nome `media_por_cliente`).

### Checklist

- [ ] Sei subconsulta no `WHERE`, no `SELECT` e no `FROM` e quando cada uma serve.
- [ ] Escrevo CTEs encadeadas com nomes que explicam a etapa.
- [ ] Monto relatório no padrão filtrar → agregar → enriquecer → apresentar.
- [ ] Sei usar `RANK() OVER (...)` para ranking.

---

## Aula 05 · DML, transações, concorrência e isolamento

### Objetivo

Alterar dados com segurança (`INSERT`, `UPDATE`, `DELETE`), agrupar operações indivisíveis em transações ACID e entender o que acontece quando duas sessões mexem no mesmo saldo ao mesmo tempo.

### Antes de começar

- Banco populado das aulas anteriores.
- Arquivos: `Transacoes-DML/5572 - Vídeo 5.1` (DML), `5.2` (transações) e `5.4` (isolamento, com arquivos separados Aba1/Aba2 para duas sessões).

### Passo 1 — DML: manipular dados (vídeo 5.1)

A DML (Data Manipulation Language) altera o conteúdo das tabelas. É uma etapa poderosa e crítica, especialmente em bancos financeiros.

**Usos comuns:** carga de grandes volumes de outras fontes (APIs, arquivos); simulação de dados para testes e ajustes; correção de inconsistências ou adaptação de dados externos; processos de ETL; preparação de ambientes de teste/homologação com dados realistas.

**Os três comandos fundamentais:** `INSERT` adiciona linhas; `UPDATE` modifica linhas existentes; `DELETE` elimina linhas.

**DML × DDL × DCL:**

- **DML** (Data Manipulation Language): insere, modifica e elimina dados (`INSERT`, `UPDATE`, `DELETE`).
- **DDL** (Data Definition Language): cria ou altera a estrutura (`CREATE`, `ALTER`, `DROP`, `TRUNCATE`).
- **DCL** (Data Control Language): controla acessos e permissões (`GRANT`, `REVOKE`).

**Criticidade em bancos financeiros:** `INSERT` cria clientes, contas e transações; `UPDATE` muda estado de contas, corrige registros, ajusta saldos e atualiza dados sensíveis; `DELETE` elimina dados incorretos, limpa testes e remove registros inválidos. **Toda modificação deve ser auditável, rastreável e explicável** — conformidade legal/regulatória e confiabilidade para relatórios e decisões estratégicas.

```sql
-- INSERT: campos auto-incremento (id_cliente) não entram no comando
INSERT INTO clientes (nome, documento, data_nascimento, data_cadastro, status)
VALUES ('Carlos Henrique Lima', '12345678901', '1985-06-12', NOW(), 'ATIVO');

-- UPDATE: SET define o novo valor, WHERE define quais linhas
UPDATE clientes
SET nome = 'Carlos H. Lima'
WHERE id_cliente = 1;

-- DELETE sempre com WHERE (exemplo do vídeo: remover transação de teste)
DELETE FROM transacoes
WHERE descricao = 'Depósito inicial'
  AND id_conta = 1;
```

**Boas práticas de DML:**

- Sempre usar `WHERE` em `UPDATE` e `DELETE` para não alterar a tabela inteira.
- Respeitar as chaves primárias (integridade).
- Verificar com `SELECT` antes de um DML crítico para entender o impacto (mesmo `WHERE`, conte as linhas).
- Nunca executar DML crítico sem entender as consequências.

### Passo 2 — Transações e o princípio ACID (vídeo 5.2)

Transação é um bloco de operações executado de forma indivisível: **ou todas concluem com sucesso, ou nenhuma é aplicada** — o banco nunca fica em estado inconsistente. Fundamental em sistemas financeiros.

**ACID:**

- **Atomicidade:** as operações são uma unidade indivisível; se qualquer parte falhar, toda a transação é desfeita.
- **Consistência:** a transação leva o banco de um estado válido a outro estado válido, respeitando regras e restrições.
- **Isolamento:** transações simultâneas executam isoladas, sem interferir umas nas outras, como se fossem sequenciais.
- **Durabilidade:** depois do `COMMIT`, as alterações são permanentes e resistem a falhas do sistema.

**Estrutura básica:**

```sql
START TRANSACTION;  -- a partir daqui, nada é permanente até confirmar
-- ... INSERT / UPDATE / DELETE ...
COMMIT;             -- torna tudo permanente
-- ou
ROLLBACK;           -- desfaz tudo desde o START TRANSACTION
```

**Exemplo 1 — crédito + atualização de saldo (as duas operações juntas ou nenhuma):**

```sql
START TRANSACTION;

INSERT INTO transacoes (id_conta, tipo, descricao, valor, data_transacao)
VALUES (1, 'CREDITO', 'Depósito em dinheiro', 500.00, NOW());

UPDATE contas
SET saldo_inicial = saldo_inicial + 500.00
WHERE id_conta = 1;

COMMIT;
```

**Exemplo 2 — simulação de erro e reversão:**

```sql
START TRANSACTION;

INSERT INTO transacoes (id_conta, tipo, descricao, valor, data_transacao)
VALUES (1, 'DEBITO', 'Tentativa de saque', 2000.00, NOW());

ROLLBACK;  -- desfaz a inserção
```

**Exemplo 3 — transferência entre contas:**

```sql
START TRANSACTION;

UPDATE contas SET saldo_inicial = saldo_inicial - 300.00 WHERE id_conta = 1;
UPDATE contas SET saldo_inicial = saldo_inicial + 300.00 WHERE id_conta = 2;

INSERT INTO transacoes (id_conta, tipo, descricao, valor, data_transacao)
VALUES
(1, 'DEBITO', 'Transferência enviada', 300.00, NOW()),
(2, 'CREDITO', 'Transferência recebida', 300.00, NOW());

COMMIT;
```

**Quando usar transação:** alterações em múltiplas linhas relacionadas; regras de negócio sensíveis; atualização de saldos/valores financeiros; correção manual de dados; ajustes de auditoria.

**Boas práticas:** revise tudo antes do `COMMIT` (é irreversível); evite transações longas (bloqueiam dados e derrubam performance); confira os `WHERE` dentro da transação; `COMMIT` é decisão consciente, nunca automática.

**Transações compostas e `SAVEPOINT` (vídeo 5.3):** o vídeo aprofunda a transferência como transação composta — várias operações que só fazem sentido juntas — com `START TRANSACTION`, `COMMIT` e `ROLLBACK`. Para desfazer só parte do caminho sem perder a transação inteira, usa-se `SAVEPOINT nome;` como ponto de retorno e `ROLLBACK TO nome;` para voltar até ele (rollback parcial), mantendo o restante para o `COMMIT` final.

### Passo 3 — Concorrência e locks

Concorrência é gerenciar múltiplas operações ao mesmo tempo com segurança e consistência, sem corromper dados. O MySQL usa **bloqueios (locks)**, principalmente a nível de linha: outras partes da tabela continuam acessíveis enquanto uma linha específica é modificada.

- **Shared Lock (compartilhado):** várias transações leem o mesmo dado ao mesmo tempo, mas nenhuma escreve enquanto a leitura está ativa.
- **Exclusive Lock (exclusivo):** impede qualquer outra transação de ler ou escrever a mesma linha enquanto uma transação escreve.

### Passo 4 — Níveis de isolamento e seus problemas (vídeo 5.4)

Isolamento define quanto uma transação enxerga das alterações ainda não confirmadas das outras.

| Nível | Comportamento | Problema que ainda pode ocorrer |
|---|---|---|
| **Read Uncommitted** | Permite "leitura suja" (dirty read): lê dado ainda não confirmado por outra transação | Informação temporária/inconsistente que pode ser desfeita |
| **Read Committed** | Só lê dado já confirmado (`COMMIT`) | O mesmo dado pode mudar entre duas leituras na mesma transação (non-repeatable read) |
| **Repeatable Read** | **Padrão do MySQL.** Dentro da transação, reler o mesmo dado retorna o mesmo valor, mesmo com commits alheios no meio | Leitura fantasma (phantom read): novas linhas aparecendo em consultas repetidas* |
| **Serializable** | Máximo isolamento: transações executam sequencialmente, sem interferência | Maior consistência, impacto significativo de desempenho |

\* Ressalva: no InnoDB, o Repeatable Read usa locks de intervalo (gap locks) e na prática também evita a maioria dos phantom reads em leituras com lock — o comportamento exato depende do tipo de leitura.

**Problemas de concorrência, resumindo:** *Dirty Read* (ler o que ainda pode ser desfeito), *Non-Repeatable Read* (mesmo dado, valores diferentes na mesma transação) e *Phantom Read* (linhas novas surgindo entre execuções da mesma consulta).

**Como o vídeo 5.4 testa isso:** duas abas/sessões abertas ao mesmo tempo. A Aba 1 altera o saldo da conta 1 dentro de uma transação; a Aba 2 relê o saldo antes e depois do `COMMIT` da Aba 1, repetindo o experimento em cada nível:

```sql
-- Nas duas abas, antes de começar:
SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED;  -- ou REPEATABLE READ / SERIALIZABLE
START TRANSACTION;

SELECT CONNECTION_ID(), @@autocommit, @@transaction_isolation;

SELECT saldo_inicial FROM contas WHERE id_conta = 1;
```

No experimento `SERIALIZABLE`, a Aba 1 usa `SELECT ... FOR UPDATE` para travar a linha antes de atualizar — a Aba 2 espera.

**Boas práticas:** entender concorrência é fundamental para a integridade; transações longas bloqueiam o sistema, mais ainda em níveis altos de isolamento; a escolha do nível equilibra segurança, consistência e desempenho.

### Resultado esperado

Você faz DML com `WHERE` conferido por `SELECT`, executa transferência dentro de transação com `COMMIT`/`ROLLBACK` conscientes e demonstra, em duas sessões, a diferença prática entre Read Committed, Repeatable Read e Serializable.

### Erros comuns

- `UPDATE`/`DELETE` sem `WHERE` (ou com `WHERE` errado) fora de transação: sem volta fácil.
- Abrir transação, esquecer o `COMMIT` e travar linhas para todo mundo.
- Transação longa com leitura/espera no meio (ex.: esperando resposta de API) segurando lock.
- Achar que `ROLLBACK` desfaz `CREATE`/`ALTER`/`DROP`: DDL no MySQL faz commit implícito.
- Testar isolamento numa sessão só: sem a segunda aba, você não vê o fenômeno.

### Checklist

- [ ] Sei DML × DDL × DCL e uso `SELECT` antes de DML crítico.
- [ ] Sei explicar ACID com o exemplo da transferência.
- [ ] Uso `START TRANSACTION`/`COMMIT`/`ROLLBACK` de forma consciente.
- [ ] Sei os 4 níveis de isolamento, o padrão do MySQL e os 3 problemas clássicos.

---

## Aula 06 · Funções de texto, número e data + JSON

### Objetivo

Transformar e limpar valores direto no SQL (padronizar texto, arredondar, classificar, tratar nulos, manipular datas) e trabalhar com dados semiestruturados usando o tipo `JSON` nativo — incluindo indexar um campo JSON via coluna gerada.

### Antes de começar

- Banco populado; `transacoes` com `descricao`, `valor` e `data_transacao`.
- Arquivos: `Data_JSON/5572 - Vídeo 6.1` (funções de texto/número), `6.2` (datas), `6.3` (JSON) e `6.4` (índice em JSON). A pasta se chama Data_JSON, mas os vídeos 6.1 e 6.2 são de funções.

### Passo 1 — Funções de texto: padronizar e limpar (vídeo 6.1)

Ideais para padronizar e limpar dados textuais, como nomes de clientes e descrições:

```sql
SELECT UCASE(nome) FROM clientes;                 -- maiúsculas (LCASE = minúsculas)
SELECT TRIM(' texto com espaços ');               -- remove espaços das pontas (LTRIM/RTRIM = só um lado)
SELECT SUBSTRING(descricao, 1, 20) FROM transacoes;  -- extrai trecho: início, quantidade
SELECT REPLACE(descricao, 'PIX', 'TRANSFERÊNCIA PIX') FROM transacoes;  -- substitui fragmento
SELECT CONCAT(codigo_agencia, '-', numero_conta) FROM contas;           -- concatena valores
```

### Passo 2 — Funções numéricas, classificação e nulos (vídeo 6.1)

```sql
SELECT ROUND(valor, 1) FROM transacoes;     -- arredonda para N casas decimais
SELECT CEIL(41.6), FLOOR(41.6);             -- teto (42) e piso (41)
SELECT FORMAT(valor * 1000, 2, 'pt_BR') FROM transacoes;  -- formata como texto na localidade
```

Classificação condicional com `CASE` e tratamento de nulos:

```sql
SELECT
    id_transacao,
    valor,
    CASE
        WHEN valor >= 1000 THEN 'ALTA'
        WHEN valor >= 300 THEN 'MEDIA'
        ELSE 'BAIXA'
    END AS classificacao
FROM transacoes;

SELECT IFNULL(descricao, 'SEM DESCRIÇÃO') FROM transacoes;  -- NULL vira valor padrão
SELECT NULLIF(valor, 0) FROM transacoes;  -- retorna NULL se os dois valores forem iguais
```

O vídeo fecha com um exemplo integrado no SupremaBank: nome em maiúsculas, quantidade de transações, total movimentado arredondado e perfil de movimentação (`ALTO VOLUME` acima de 5.000) por cliente, combinando função, agregação, JOIN e `CASE`.

### Passo 3 — Datas e horários (vídeo 6.2)

O tempo é crucial em sistema bancário: registrar transações, abertura de contas, períodos de auditoria e ciclos de relatórios.

**Tipos temporais:**

- `DATE` — só a data (ano, mês, dia). Ex.: `data_abertura` das contas.
- `DATETIME` — data e hora. Ex.: `data_transacao`.
- `TIMESTAMP` — data e hora sensível a fuso: o MySQL armazena em UTC e converte para o fuso da sessão/servidor ao consultar. Ideal para logs e "última modificação" (updated at).

**Funções essenciais:**

```sql
SELECT NOW() AS data_hora_atual, CURDATE() AS data_atual, CURTIME() AS hora_atual;

SELECT data_transacao,
       DATE_SUB(data_transacao, INTERVAL 30 DAY) AS data_30_dias_antes
FROM transacoes;

SELECT CURDATE(), DATE_ADD(CURDATE(), INTERVAL 1 MONTH) AS proximo_mes;

SELECT id_conta, DATEDIFF(CURDATE(), data_abertura) AS dias_desde_abertura
FROM contas;

SELECT id_conta, TIMESTAMPDIFF(MONTH, data_abertura, CURDATE()) AS meses_de_conta
FROM contas;

SELECT YEAR(data_transacao) AS ano, MONTH(data_transacao) AS mes,
       COUNT(*) AS total_transacoes
FROM transacoes
GROUP BY YEAR(data_transacao), MONTH(data_transacao);

SELECT QUARTER(data_transacao) AS trimestre FROM transacoes;  -- trimestre 1–4
```

**Formatação com `DATE_FORMAT`** (só na exibição/exportação): `%d` dia (01–31), `%m` mês (01–12), `%Y` ano com 4 dígitos, `%H` hora (00–23), `%i` minutos (00–59), `%M` nome do mês, `%W` nome do dia da semana.

```sql
SELECT DATE_FORMAT(data_transacao, '%d/%m/%Y %H:%i') AS data_formatada
FROM transacoes;
```

O vídeo 6.2 ainda exercita: `HOUR`/`MINUTE`, formatos só-data (padrão brasileiro), só-hora, mês/ano para relatório mensal, nome do mês, dia da semana, data ISO para integrações, ano + trimestre financeiro, transações dos últimos 30 dias e contas sem movimentação há mais de 60 dias.

**Boas práticas com datas:**

- Evitar funções em colunas de filtros grandes (prejudica o desempenho e o uso de índice — Aula 08). Prefira filtrar período comparando a coluna direto com `DATE_ADD`/`DATE_SUB` calculados do outro lado.
- Formatar só na visualização: armazene no formato original e formate ao exibir/exportar.
- Usar `TIMESTAMPDIFF` para métricas temporais: é flexível para diferenças em várias unidades.

### Passo 4 — JSON como tipo nativo (vídeo 6.3)

JSON é um formato leve e padronizado, baseado em chave-valor, para informações estruturadas/semiestruturadas — muito útil em integrações e APIs, fácil para humanos e máquinas. No MySQL, **não é só texto**: é tipo nativo, com validação automática do conteúdo, funções próprias, otimizações internas e integração com SQL tradicional (JOINs, CTEs e agregações).

**Quando usar JSON:**

- As informações da entidade variam de formato.
- Metadados de transações sem alterar a estrutura principal da tabela.
- Detalhes de comunicação entre sistemas (registros de integração).
- Dados de origem da operação (tipo de dispositivo etc.).
- Dados brutos de APIs para armazenar e analisar depois.
- Configurações específicas por cliente (parametrizações).

Exemplo do curso: coluna JSON em `transacoes` guardando origem, dispositivo, localização e risco — algo como `{"risco": 0, "origem": "computador", "localizacao": {"pais": "BR", "estado": "MG"}}`.

**Funções principais:**

```sql
-- Criar objeto JSON (pode aninhar)
JSON_OBJECT('chave1', 'valor1', 'chave2', JSON_OBJECT('subchave', 'subvalor'));

-- Extrair valor pelo caminho ($. = raiz)
JSON_EXTRACT(detalhes_json, '$.origem');
JSON_EXTRACT(detalhes_json, '$.localizacao.estado');

-- Atualizar só uma parte
JSON_SET(detalhes_json, '$.risco', true);

-- Inspecionar
JSON_KEYS(detalhes_json);                              -- chaves do objeto
JSON_TYPE(JSON_EXTRACT(detalhes_json, '$.risco'));     -- tipo da propriedade
JSON_VALID(detalhes_json);                             -- 1 = válido, 0 = inválido
JSON_ARRAY('PIX', 'TED', 'DOC');                       -- cria array JSON
```

**Combinando JSON com SQL tradicional** (JOIN + filtro dentro do JSON):

```sql
SELECT
    t.id_transacao,
    c.nome,
    JSON_EXTRACT(t.detalhes_json, '$.localizacao.estado') AS estado
FROM transacoes t
JOIN contas ct ON ct.id_conta = t.id_conta
JOIN clientes c ON c.id_cliente = ct.id_cliente
WHERE JSON_EXTRACT(t.detalhes_json, '$.origem') = 'mobile';
```

### Passo 5 — Indexar JSON via coluna gerada (vídeo 6.4)

**Por que índice importa:** índice é estrutura auxiliar que acelera a busca — em vez de percorrer todas as linhas (full table scan), o banco localiza os registros relevantes como num índice de livro. Reduz drasticamente o tempo de resposta, é essencial em tabelas grandes e torna `WHERE`, `ORDER BY` e JOINs eficientes. Custos: ocupa disco e torna `INSERT`/`UPDATE`/`DELETE` mais lentos. Crie com critério, focando consultas frequentes.

**O problema:** filtrar com `JSON_EXTRACT` sem índice percorre a tabela inteira extraindo o campo linha a linha — inviável em volume bancário. **A estratégia:** não se indexa o JSON completo; indexa-se uma **coluna gerada** a partir da propriedade que você filtra.

```sql
ALTER TABLE transacoes
    ADD COLUMN origem VARCHAR(20)
    GENERATED ALWAYS AS (
        JSON_UNQUOTE(JSON_EXTRACT(detalhes_json, '$.origem'))
    ) STORED;

CREATE INDEX idx_transacoes_origem
ON transacoes (origem);
```

- **Coluna gerada (`GENERATED ALWAYS AS`):** valor calculado e atualizado automaticamente a partir de outras colunas — ninguém atualiza na mão. Alterar o JSON original atualiza a coluna gerada junto.
- **`JSON_UNQUOTE`:** remove as aspas duplas que o `JSON_EXTRACT` retorna (`"mobile"` → `mobile`).

```sql
-- Lenta: extrai e compara linha a linha
SELECT * FROM transacoes
WHERE JSON_UNQUOTE(JSON_EXTRACT(detalhes_json, '$.origem')) = 'ATM';

-- Eficiente: usa o índice da coluna gerada (mesmo resultado)
SELECT * FROM transacoes
WHERE origem = 'ATM';
```

**Boas práticas com JSON:**

- JSON **complementa** o modelo relacional, não substitui.
- Para informação essencial ao negócio, crie coluna normal (integridade e desempenho); JSON fica para o opcional/variável.
- Sempre indexe (via coluna gerada) campo JSON usado com frequência em filtro.
- Evite JSONs muito grandes: dificultam leitura, manutenção e desempenho.
- Use CTEs para organizar consultas JSON complexas, separando extração da lógica principal.

### Resultado esperado

Você limpa/padroniza texto e valores no SELECT, classifica com `CASE`, trata nulos, calcula períodos e idades de conta, grava e consulta `detalhes_json` e prova com as duas consultas (lenta × indexada) por que a coluna gerada importa.

### Erros comuns

- Comparar `JSON_EXTRACT(...) = 'mobile'` esquecendo as aspas do retorno — use `JSON_UNQUOTE` ou o operador `->>` (equivalente).
- Guardar em JSON o que é coluna de negócio (valor, data, status): perde integridade, tipo e índice simples.
- Filtrar data com `WHERE YEAR(data_transacao) = 2025` em tabela grande: função na coluna impede índice (Aula 08 mostra a reescrita).
- Formatar data/número com `DATE_FORMAT`/`FORMAT` e depois tentar ordenar/agregar pelo texto formatado.
- `CASE` sem `ELSE`: valores fora das condições viram `NULL` silenciosamente.

### Checklist

- [ ] Sei as funções de texto (`UCASE`/`LCASE`, `TRIM`, `SUBSTRING`, `REPLACE`, `CONCAT`).
- [ ] Sei `ROUND`/`CEIL`/`FLOOR`/`FORMAT`, `CASE`, `IFNULL` e `NULLIF`.
- [ ] Sei `NOW`/`CURDATE`/`DATE_ADD`/`DATE_SUB`/`DATEDIFF`/`TIMESTAMPDIFF`/`DATE_FORMAT`.
- [ ] Sei criar, extrair e atualizar JSON e indexar propriedade via coluna gerada.

---

## Aula 07 · Views, Stored Functions, Generated Columns e Strict Mode

### Objetivo

Encapsular lógica reutilizável dentro do banco: consultas nomeadas (views), regras pequenas como função (stored functions), valores derivados automáticos (generated columns) e o comportamento do MySQL diante de dado inválido (strict mode).

### Antes de começar

- Aulas 03 (JOIN) e 06 (JSON/coluna gerada `origem`, usada pela view) concluídas.
- Arquivos: `Views-Procedures-GeneratedColumns-StrictMode/5572 - Vídeo 7.1` a `7.4`.

> Apesar do nome da pasta ("Views-Procedures-..."), o curso **não trabalha stored procedures** — só **Stored Functions** (Passo 2).

### Passo 1 — Views: consulta armazenada como tabela lógica (vídeo 7.1)

View é uma consulta SQL armazenada no banco. Age como tabela lógica, mas **não armazena dados**: a consulta executa toda vez que a view é consultada — um atalho para lógica complexa.

**Utilidade:** encapsulamento de lógica (regras e joins complexos num lugar só); reutilização de SQL em relatórios e análises; manutenção num único ponto; padronização de dados para engenharia de dados e BI, acelerando análises e reduzindo erros.

**Criação:** `CREATE VIEW nome_da_view AS SELECT ...` — convenção: nome começando com `vw_`.

```sql
CREATE VIEW vw_transacoes_normalizadas AS
SELECT
    t.id_transacao,
    t.id_conta,
    c.id_cliente,
    c.nome AS nome_cliente,
    t.tipo,
    t.valor,
    t.data_transacao,
    t.origem
FROM transacoes t
JOIN contas ct ON ct.id_conta = t.id_conta
JOIN clientes c ON c.id_cliente = ct.id_cliente;

-- Consultar view é como consultar tabela (SELECT, WHERE, ORDER BY, GROUP BY, LIMIT, JOIN)
SELECT *
FROM vw_transacoes_normalizadas
WHERE origem = 'mobile'
ORDER BY data_transacao DESC
LIMIT 10;
```

View com agregação (consolidação cliente + contas):

```sql
CREATE VIEW vw_clientes_contas AS
SELECT
    c.id_cliente,
    c.nome,
    COUNT(ct.id_conta) AS total_contas,
    SUM(ct.saldo_inicial) AS saldo_total
FROM clientes c
LEFT JOIN contas ct ON ct.id_cliente = c.id_cliente
GROUP BY c.id_cliente, c.nome;

SELECT * FROM vw_clientes_contas WHERE saldo_total > 10000;
```

> No arquivo do vídeo 7.1 a consulta final usa `saldo_total < 10000`; nas anotações, `> 10000`. As duas são válidas — muda só a pergunta (quem tem pouco × quem tem muito saldo).

**O que views NÃO são:**

- Não armazenam dados — são só definições de consulta.
- Não melhoram desempenho automaticamente — a eficiência depende do SQL subjacente e dos índices das tabelas base.
- Não substituem indexação — índices ficam nas tabelas originais.
- Não são views materializadas — o MySQL não suporta view materializada nativamente; a consulta roda a cada acesso.

### Passo 2 — Stored Functions: regra pequena e reutilizável (vídeo 7.2)

Funções armazenadas encapsulam regras de negócio e lógica diretamente no banco, padronizando operações repetidas com consistência e reusabilidade.

**Características:**

- **Retorno único:** sempre devolve um único valor.
- **Integração com SQL:** usa-se dentro do `SELECT` como função nativa.
- **Lógica complexa:** combina SQL com estruturas de controle (laços etc. — não detalhados na aula, mas a linguagem permite).
- **Padronização:** todo mundo aplica a mesma lógica de cálculo/classificação.

**Criação:** exige delimitador temporário (o corpo tem `;` internos), `CREATE FUNCTION`, parâmetros, tipo de retorno e lógica.

```sql
DELIMITER $$

CREATE FUNCTION fn_categoria_transacao(valor DECIMAL(10,2))
RETURNS VARCHAR(10)
DETERMINISTIC
BEGIN
    RETURN CASE
        WHEN valor < 100 THEN 'BAIXA'
        WHEN valor BETWEEN 100 AND 500 THEN 'MEDIA'
        ELSE 'ALTA'
    END;
END$$

DELIMITER ;

SELECT id_transacao, valor, fn_categoria_transacao(valor) AS categoria
FROM transacoes;
```

Segundo exemplo — normalização de texto:

```sql
DELIMITER $$

CREATE FUNCTION fn_normaliza_texto(txt VARCHAR(255))
RETURNS VARCHAR(255)
DETERMINISTIC
BEGIN
    RETURN TRIM(UCASE(txt));
END$$

DELIMITER ;

SELECT id_transacao, descricao,
       fn_normaliza_texto(descricao) AS descricao_normalizada
FROM transacoes;
```

**Boas práticas:**

- Regras pequenas e bem definidas; função é para lógica simples e reutilizável.
- Evitar lógica pesada: função executa linha a linha e pode degradar o desempenho.
- Marcar `DETERMINISTIC` quando o resultado é sempre o mesmo para os mesmos parâmetros — ajuda o otimizador.
- Para lógica de negócio extensa, prefira CTEs a funções armazenadas.
- Cuidado com grandes volumes: nada de função abusiva em SELECT de milhões de linhas.

### Passo 3 — Generated Columns: valor derivado automático (vídeo 7.3)

Generated columns fazem o banco calcular e manter valores a partir de outras colunas da mesma tabela — centraliza a lógica, garante consistência e elimina cálculo repetido na aplicação.

**Dois tipos:**

- **Virtual:** calculada dinamicamente a cada leitura; não ocupa disco.
- **Stored:** calculada e gravada fisicamente no `INSERT`/`UPDATE`; ocupa disco, mas pode ser indexada — crucial para filtrar pela coluna. Em cenário financeiro, que exige previsibilidade e performance, a **Stored** é geralmente a preferida.

> Correção às anotações originais: elas diziam que coluna virtual "não pode ser indexada". No MySQL, coluna gerada **virtual também pode ser indexada** (o índice materializa os valores). A escolha virtual × stored é mais sobre custo de escrita/espaço × custo de leitura do que sobre poder ou não indexar.

**Exemplo 1 — `valor_nominal`:** crédito positivo, débito negativo.

```sql
ALTER TABLE transacoes
ADD COLUMN valor_nominal DECIMAL(10,2)
GENERATED ALWAYS AS (
    CASE
        WHEN tipo = 'CREDITO' THEN valor
        WHEN tipo = 'DEBITO' THEN -valor
        ELSE 0
    END
) STORED;
```

`SELECT tipo, valor, valor_nominal FROM transacoes LIMIT 5;` mostra, por exemplo: CREDITO 100.00 → 100.00; DEBITO 50.00 → -50.00; CREDITO 200.00 → 200.00.

**Exemplo 2 — `ano_transacao`:** extrai o ano da data.

```sql
ALTER TABLE transacoes
ADD COLUMN ano_transacao INT
GENERATED ALWAYS AS (YEAR(data_transacao)) STORED;
```

`SELECT data_transacao, ano_transacao FROM transacoes LIMIT 5;` mostra 2023-01-15 → 2023, 2022-11-20 → 2022, 2023-03-01 → 2023. Com índice nessa coluna, filtrar por ano vira busca indexada em vez de `WHERE YEAR(...)` (Aula 08).

**Exemplo 3 — extração de JSON:** a coluna `origem` da Aula 06 (no arquivo 7.3 ela aparece como "não executar", porque já foi criada no 6.4) + índice `idx_transacoes_origem`.

**Quando usar generated columns:** valores derivados de outros campos (evita redundância e erro); cálculos repetitivos centralizados; necessidade de indexar resultado de cálculo/extração; extração de JSON; centralização de regra de negócio consistente em todo o banco.

### Passo 4 — Strict Mode: o que acontece com dado inválido (vídeo 7.4)

> Vídeo 7.4, "Otimizações e características" — as anotações originais não tinham seção de strict mode, então este passo combina o arquivo de comandos com o conteúdo do vídeo.

O experimento do vídeo: consultar o modo da sessão, tentar inserir transação com `valor = 'ABC'` (texto numa coluna numérica) e observar o comportamento; depois inserir valor válido dentro de transação com `ROLLBACK`, inserir de verdade e conferir com `SHOW TABLE STATUS`.

```sql
SELECT @@sql_mode;

-- O teste central: valor inválido para a coluna numérica
INSERT INTO suprema_bank.transacoes
    (id_conta, tipo, descricao, valor, detalhes_json)
VALUES
    (1, 'CREDITO', 'Transferência PIX enviada', 'ABC',
     '{"risco": true, "origem": "ATM", "localizacao": {"pais": "BR", "estado": "SP"}}');

SHOW TABLE STATUS WHERE name = 'transacoes';
```

Com **strict mode** ligado (padrão no MySQL 8, `STRICT_TRANS_TABLES` no `@@sql_mode`), esse INSERT é **rejeitado com erro** em vez de gravar `0` silenciosamente com um warning. Sem strict mode, o MySQL "ajusta" o dado inválido (trunca, zera) e segue — comportamento perigoso em sistema financeiro, porque o erro vira dado errado gravado.

No vídeo, o `SELECT @@sql_mode;` mostra a lista padrão do MySQL 8: `ONLY_FULL_GROUP_BY`, `STRICT_TRANS_TABLES`, `NO_ZERO_IN_DATE`, `NO_ZERO_DATE`, `ERROR_FOR_DIVISION_BY_ZERO` e `NO_ENGINE_SUBSTITUTION`. Não há um `SET sql_mode` literal desligando o strict para comparar — a comparação é conceitual: sem strict mode, até uma **data zero** (`0000-00-00`) é aceita e gravada; com strict mode, ela é **rejeitada com erro**. E o `SHOW TABLE STATUS` do roteiro confirma a tabela em **InnoDB** com formato de linha **Dynamic**.

### Resultado esperado

Views criadas e consultadas como tabela, duas funções reutilizáveis funcionando no SELECT, colunas geradas `valor_nominal`/`ano_transacao` calculando sozinhas e clareza sobre por que strict mode ligado protege o banco financeiro.

### Erros comuns

- Esperar que view "guarde" resultado ou acelere consulta sozinha — ela só guarda a consulta.
- Criar função sem trocar o `DELIMITER`: o cliente corta o comando no primeiro `;` interno e dá erro de sintaxe.
- Função pesada chamada para milhões de linhas sem medir impacto.
- Tentar `UPDATE` direto numa coluna gerada: ela é calculada, só muda mudando as colunas de origem.
- Recriar a coluna `origem`/índice que já existe (erro de duplicidade) ao rodar os arquivos 6.4 e 7.3 em sequência.
- Desligar strict mode para "fazer o INSERT passar": você troca erro visível por dado corrompido silencioso.

### Checklist

- [ ] Crio e consulto views, sabendo o que elas não fazem.
- [ ] Crio stored function com `DELIMITER` e `DETERMINISTIC` e uso no SELECT.
- [ ] Sei virtual × stored e crio coluna gerada indexável.
- [ ] Sei consultar `@@sql_mode` e o efeito do strict mode em dado inválido.

---

## Aula 08 · Otimizador de consultas, EXPLAIN e performance

### Objetivo

Entender como o MySQL decide **como** executar uma consulta, ler o plano com `EXPLAIN` (inclusive `FORMAT=JSON`), reconhecer o full table scan e corrigir a consulta — com índice ou reescrita — validando o ganho no plano.

### Antes de começar

- Banco populado com volume (o dump grande da Aula 06, `Data_JSON/5572 - Vídeo 6.3 - DumpDB.sql`, é o que dá massa para o plano fazer sentido).
- Arquivos: `Otimizador de consulta/5572 - Vídeo 8.2` (análise) e `5772 - Vídeo 8.3` (criar/remover índices e reanalisar — repare que o nome do arquivo começa com 5772, provável erro de digitação para 5572).
- Esta aula também incorpora o arquivo `Boas práticas para performance no MySQL.md` da pasta, no Passo 5.

### Passo 1 — O otimizador de consultas (Query Optimizer) (vídeo 8.1)

O vídeo 8.1 introduz o otimizador já com o `EXPLAIN`: no plano, `type = ALL` denuncia o full table scan, e um `LIKE '%trecho%'` (curinga no início) é o exemplo clássico de filtro que **não usa índice**, mesmo havendo índice na coluna.

O MySQL não executa um `SELECT` imediatamente: primeiro constrói um **plano de execução** — ordem de acesso às tabelas, índices utilizados, como filtros e joins serão aplicados — buscando o caminho mais eficiente.

- **Uso de estatísticas:** o otimizador decide com base em estatísticas coletadas periodicamente e armazenadas; ele não verifica o tamanho real da tabela no momento da consulta. Estatística desatualizada pode gerar plano ineficiente.

### Passo 2 — EXPLAIN: desvendar o plano (vídeo 8.2)

```sql
EXPLAIN SELECT coluna1, coluna2 FROM tabela WHERE condicao;
```

**Indicadores-chave do resultado:**

- **TYPE** — tipo de acesso aos dados. Pior: `ALL` (leitura completa da tabela). Melhor: `CONST`, `EQ_REF` (acesso direto e eficiente via índice).
- **KEY** — o índice que o MySQL escolheu usar. Vazio = nenhum índice utilizado.
- **POSSIBLE_KEYS** — índices que o MySQL considerou usar.
- **ROWS** — estimativa de linhas que serão lidas.
- **FILTERED** — percentual estimado de linhas filtradas após a leitura.
- **EXTRA** — informações adicionais cruciais:
  - `USING INDEX` — consulta respondida só pelo índice, sem acessar a tabela (ótimo desempenho).
  - `USING TEMPORARY` — precisou de tabela temporária (custo de memória/disco; comum em `GROUP BY`, `DISTINCT`, `ORDER BY` complexos).
  - `USING FILESORT` — precisou ordenar fora do índice (sinal de gargalo, especialmente com `ORDER BY`/`GROUP BY`).

### Passo 3 — O inimigo: FULL TABLE SCAN

> No `EXPLAIN`, o sinal é `TYPE = ALL`: o MySQL lerá **todas** as linhas da tabela para encontrar os registros. É um alerta vermelho de performance.

**Causas comuns:**

- Ausência de índice adequado na coluna do `WHERE`.
- Função aplicada direto na coluna indexada no `WHERE` (ex.: `WHERE FUNCAO(coluna) = 'valor'`).
- Filtro pouco seletivo, em que o otimizador julga escanear a tabela inteira mais eficiente que usar índice.

**Como o EXPLAIN guia a otimização:** verificar o uso de índices (`KEY`); analisar o `TYPE` de acesso; identificar `USING FILESORT`/`USING TEMPORARY`; avaliar se o plano faz sentido para o objetivo da consulta; ajustar o SQL para aproveitar índices existentes ou criar novos.

**Por que performance importa em instituição financeira:** milhões de transações contínuas; dashboards e relatórios em tempo real; auditorias e relatórios regulatórios com prazos rígidos; cálculo de risco e conformidade; processos batch noturnos com janela de tempo limitada. Desempenho não é luxo, é requisito operacional crítico.

### Passo 4 — Lendo o plano em JSON e testando índices (vídeos 8.2 e 8.3)

`EXPLAIN FORMAT=JSON` detalha o plano e ajuda a identificar gargalos:

- **QueryBlock / SelectId** — blocos da consulta; `SelectId = 1` geralmente é consulta simples, sem subconsultas/joins complexos.
- **TableName** — tabelas envolvidas.
- **AccessType** — como o MySQL acessa as linhas: `ALL` = full table scan (alerta); `REF` = uso de índice para achar linhas correspondentes.
- **RowsExaminedPerScan** — estimativa de linhas lidas.
- **RowsProducedPerJoin** — linhas resultantes após os filtros.
- **Filtered** — percentual que passa pelo filtro; baixo = trabalho desperdiçado.
- **UsedColumns** — colunas selecionadas; `SELECT *` aumenta o I/O.
- **AttachedCondition** — filtro do `WHERE` aplicado.
- **query_cost** — estimativa interna de custo total, sem unidade; serve para comparar planos entre si.

**Consultas com JOINs:**

```sql
EXPLAIN FORMAT=JSON
SELECT c.nome, ct.numero_conta, t.valor, t.data_transacao
FROM clientes c
JOIN contas ct ON ct.id_cliente = c.id_cliente
JOIN transacoes t ON t.id_conta = ct.id_conta
WHERE c.status = 'ATIVO';
```

- O array `nested_loop` do JSON detalha o processamento de cada tabela do JOIN (nas anotações originais estava grafado "NEARTH LOOPING").
- A ordem das tabelas no JOIN influencia a ordem de processamento.
- Índices (PKs e FKs) são cruciais para acesso eficiente no JOIN (`AccessType REF`).
- Full table scan na primeira tabela do JOIN pode elevar muito o `query_cost`.

**Consultas com GROUP BY:**

```sql
EXPLAIN FORMAT=JSON
SELECT ct.id_agencia, COUNT(*) AS total_contas
FROM contas ct
GROUP BY ct.id_agencia;
```

- `grouping_operation` indica a operação de agrupamento.
- `using_filesort: false` é bom sinal: não precisou de tabela temporária para agrupar.
- `using_index: true`: agrupamento otimizado por índice (geralmente o da FK), com `query_cost` baixo.

**Consultas com ORDER BY:**

```sql
EXPLAIN FORMAT=JSON
SELECT id_transacao, valor, data_transacao
FROM transacoes
ORDER BY data_transacao DESC;
```

- `ordering_operation` indica a operação de ordenação.
- `using_filesort: true` é mau sinal: leu todas as linhas e usou tabela temporária para ordenar, por não haver índice na coluna de ordenação.
- Resulta em `query_cost` elevado — geralmente o pior cenário de performance.

**O ciclo de otimização do vídeo 8.3** — para cada consulta problemática: criar o índice, rodar o `EXPLAIN` de novo, comparar o plano e remover o índice para repetir o experimento:

```sql
-- 1) Filtro por valor
CREATE INDEX idx_transacoes_valor ON transacoes (valor);
EXPLAIN FORMAT=JSON SELECT * FROM transacoes WHERE valor > 500;
DROP INDEX idx_transacoes_valor ON transacoes;

-- 2) Filtro por data
CREATE INDEX idx_transacoes_data ON transacoes (data_transacao);
EXPLAIN FORMAT=JSON SELECT * FROM transacoes WHERE data_transacao >= '2025-01-01';
DROP INDEX idx_transacoes_data ON transacoes;

-- 3) Filtro do JOIN (status do cliente)
CREATE INDEX idx_clientes_status ON clientes (status);
-- (repetir o EXPLAIN do JOIN do Passo 4)
DROP INDEX idx_clientes_status ON clientes;

-- 4) ORDER BY: índice composto "de cobertura" (data + colunas do SELECT)
CREATE INDEX idx_transacoes_data_cover
ON transacoes (data_transacao DESC, id_transacao, valor);
EXPLAIN FORMAT=JSON
SELECT id_transacao, valor, data_transacao
FROM transacoes
ORDER BY data_transacao DESC;
DROP INDEX idx_transacoes_data_cover ON transacoes;
```

O índice 4 é o mais instrutivo: ele cobre a ordenação **e** as colunas selecionadas, então o MySQL responde só pelo índice (`USING INDEX`), sem filesort e sem acessar a tabela.

**Pontos-chave da análise de performance:** o MySQL usa índices ou faz full table scan? O `AccessType` é coerente com volume e filtros? Quantas linhas estima ler (`RowsExaminedPerScan`)? Há filesort/tabela temporária? O plano continua performático quando o volume cresce (a estimativa se baseia nas estatísticas atuais)?

### Passo 5 — Boas práticas para consultas rápidas

> Conteúdo incorporado do arquivo `Boas práticas para performance no MySQL.md` da pasta.

**Fundamento:** a base de consulta eficiente é bom índice. Colunas em filtros (`WHERE`), junções (`JOIN`), ordenações (`ORDER BY`) e agrupamentos (`GROUP BY`) devem ser indexadas. PKs e FKs já garantem índices. O `EXPLAIN` valida o impacto.

**Otimizando filtros** — função na coluna filtrada impede o uso do índice:

```sql
-- Ruim:
WHERE YEAR(data_transacao) = 2025
-- Bom:
WHERE data_transacao >= '2025-01-01' AND data_transacao < '2026-01-01'
```

**Seleção de dados** — especifique colunas; `SELECT *` custa I/O e memória:

```sql
-- Ruim:
SELECT * FROM transacoes WHERE valor > 500;
-- Bom:
SELECT id_transacao, valor, data_transacao FROM transacoes WHERE valor > 500;
```

**Planejamento de JOINs** — comece pela tabela que mais reduz o volume, especialmente se o filtro principal está nela; índice nas colunas de JOIN é mandatório:

```sql
FROM clientes c
JOIN contas ct ON ct.id_cliente = c.id_cliente
JOIN transacoes t ON t.id_conta = ct.id_conta
WHERE c.status = 'ATIVO';
```

**Agrupamentos e ordenações** — `GROUP BY`/`ORDER BY` são gargalos potenciais: crie índice nas colunas de agrupar/ordenar; `ORDER BY` + `LIMIT` reduz ainda mais a saída:

```sql
ORDER BY data_transacao LIMIT 100
```

**Evitando subconsultas desnecessárias** — muitas viram `JOIN` mais eficiente, que usa índice:

```sql
-- Ruim (subconsulta):
SELECT ct.* FROM contas ct
WHERE ct.id_cliente IN (SELECT c.id_cliente FROM clientes c WHERE c.status = 'ATIVO');
-- Bom (JOIN):
SELECT ct.*
FROM contas ct
JOIN clientes c ON c.id_cliente = ct.id_cliente
WHERE c.status = 'ATIVO';
```

**Gestão de transações** — transações curtas evitam bloqueios prolongados, aumentam a concorrência e reduzem risco de deadlock (Aula 05).

**Erros comuns a evitar:**

- Falta de índices em colunas críticas.
- `LIKE '%texto'` (curinga no início invalida o índice).
- Funções aplicadas direto na coluna.
- JOINs sem seletividade.
- Repetição de subconsultas.
- Excesso de índices (impacta a performance de escrita).

**Dicas adicionais:**

- **Tipos menores:** tipo adequado ao tamanho real do dado melhora a leitura.
- **Colunas seletivas:** índice rende mais em coluna com muitas combinações únicas (alta seletividade).
- **Índices compostos:** siga a ordem dos filtros da consulta.
- **Reescrever queries:** adapte a consulta para usar índices já existentes.
- **Evitar conversões implícitas:** comparar tipos diferentes pode impedir o uso do índice.
- **Colunas geradas:** use para filtros derivados de dado complexo (ex.: JSON) e indexe-as (Aulas 06 e 07).

> Sempre valide a otimização com `EXPLAIN`: entenda o plano e confirme o ganho antes de considerar a consulta otimizada.

### Resultado esperado

Você roda `EXPLAIN` (e `FORMAT=JSON`) nas consultas do curso, identifica `ALL`/filesort/temporária, cria o índice certo ou reescreve o filtro e comprova a melhora comparando `AccessType`, linhas estimadas e `query_cost` antes/depois.

### Erros comuns

- Criar índice "por garantia" em tudo: escrita fica lenta e o otimizador tem mais opções para errar.
- Otimizar sem medir: mudar a query e não rodar o `EXPLAIN` de novo para confirmar.
- Função na coluna do `WHERE` (`YEAR()`, `DATE()`, `UCASE()`) anulando o índice existente.
- `LIKE '%texto'` esperando busca indexada.
- Comparar coluna numérica com texto (ou vice-versa) e gerar conversão implícita que mata o índice.
- Achar que view ou função armazenada resolve performance (Aulas 07): quem resolve é índice + SQL bem escrito.

### Checklist

- [ ] Sei ler `TYPE`, `KEY`, `ROWS`, `FILTERED` e `EXTRA` no `EXPLAIN`.
- [ ] Reconheço full table scan, filesort e tabela temporária no plano JSON.
- [ ] Sei o ciclo medir → indexar/reescrever → medir de novo.
- [ ] Aplico as boas práticas: filtro sem função na coluna, sem `SELECT *`, JOIN seletivo, transação curta.

---

## Glossário rápido

| Termo | Significado |
|---|---|
| **Schema / Database** | No MySQL, sinônimos: contêiner de tabelas, views, funções e permissões |
| **InnoDB** | Motor padrão: transações, FKs, lock de linha, integridade completa |
| **PK / FK** | Chave primária (identifica a linha) / estrangeira (liga tabelas e protege a relação) |
| **ENUM** | Tipo com lista fechada de valores possíveis (ex.: status do cliente) |
| **Agregação** | Resumir linhas com `SUM`/`AVG`/`COUNT`/`MIN`/`MAX`, geralmente com `GROUP BY` |
| **HAVING** | Filtro sobre grupos já agregados (o `WHERE` filtra linhas antes) |
| **JOIN** | Combinação de tabelas por chave; `INNER` só com correspondência, `LEFT` preserva a esquerda |
| **Subconsulta** | Consulta dentro de outra (no `WHERE`, `SELECT` ou `FROM`/tabela derivada) |
| **CTE** | Etapa nomeada com `WITH ... AS (...)`, encadeável, para relatório legível |
| **DML / DDL / DCL** | Manipular dados / definir estrutura / controlar acessos |
| **ACID** | Atomicidade, Consistência, Isolamento, Durabilidade das transações |
| **Lock** | Bloqueio (compartilhado/exclusivo, geralmente de linha) que controla acesso simultâneo |
| **Nível de isolamento** | Quanto uma transação vê das outras: Read Uncommitted → Serializable (padrão: Repeatable Read) |
| **JSON nativo** | Tipo semiestruturado validado pelo banco, com funções próprias (`JSON_EXTRACT` etc.) |
| **Coluna gerada** | Coluna calculada automaticamente de outras; virtual ou stored (indexável) |
| **View** | Consulta armazenada que se usa como tabela; não guarda dados |
| **Stored function** | Regra pequena encapsulada no banco, retorna um valor, usa-se no `SELECT` |
| **Strict mode** | Rejeita dado inválido com erro em vez de ajustar silenciosamente |
| **Otimizador** | Componente que monta o plano de execução usando estatísticas |
| **EXPLAIN** | Comando que mostra o plano: acesso, índice, linhas estimadas, custo |
| **Full table scan** | Leitura da tabela inteira (`TYPE = ALL`); alerta de performance |
| **Índice** | Estrutura auxiliar de busca rápida; acelera leitura, custa escrita e disco |
| **Filesort / Temporary** | Ordenação fora do índice / tabela temporária no plano — sinais de gargalo |
| **Seletividade** | Quanto um filtro/índice reduz as linhas; alta seletividade = índice eficiente |

## Modelo para as próximas aulas

```markdown
## Aula XX · Nome da aula

### Objetivo
### Antes de começar
### Passo 1 — ...
### Resultado esperado
### Erros comuns
### Checklist
- [ ] ...
```
