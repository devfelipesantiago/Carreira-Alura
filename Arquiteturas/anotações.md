# Arquiteturas de Dados Modernas — DW, Data Lake e Lakehouse (Alura)

> **Objetivo destas anotações:** ser um guia prático de consulta. Quem ler deve conseguir entender os conceitos, reconhecer cada arquitetura e saber quando usar cada uma, mesmo sem ter assistido às aulas.

## Como usar este documento

Para cada tema, siga sempre esta ordem:

1. **Objetivo** — o que você vai conseguir explicar ou decidir ao final.
2. **Antes de começar** — o conceito anterior que precisa estar claro.
3. **Passo a passo** — o raciocínio ou as ações na ordem em que devem ser executados.
4. **Código** — exemplos prontos para copiar e adaptar, quando o tema pede.
5. **Resultado esperado** — como confirmar que você entendeu ou que a modelagem ficou coerente.
6. **Erros comuns** — o que verificar quando algo não fizer sentido.
7. **Checklist** — marque somente depois de conseguir explicar com suas palavras, não apenas de ler.

> **Regra de ouro:** arquitetura de dados se aprende decidindo. Ao terminar cada tema, pegue um exemplo real (uma loja, um sistema que você conhece) e responda: onde o dado nasce, onde ele é analisado e quem consome o resultado?

> **Sobre os exemplos de código:** as anotações originais deste curso são conceituais e quase não trazem código. Quando aparecer SQL neste documento, ele está marcado como **exemplo ilustrativo** — serve para enxergar o conceito funcionando, não é transcrição da aula.

## Progresso do curso

As anotações originais não estavam divididas por número de aula, então o progresso abaixo está organizado **por tema**, na ordem em que os assuntos aparecem no material.

| Tema | Assunto | Status |
|---|---|---|
| 01 | OLTP × OLAP: operar × analisar | Anotado |
| 02 | Data Warehouse (DW): fundamentos | Anotado |
| 03 | Modelagem multidimensional: fatos, dimensões, estrela e snowflake | Anotado |
| 04 | O DW do Minishop: matriz dimensional, atributos degenerados e surrogate keys | Anotado |
| 05 | ETL: cargas, lookup, SCD Type 2, dimensão tempo e cargas incrementais | Anotado |
| 06 | Data Lake: camadas Bronze, Prata e Ouro | Anotado |
| 07 | Lakehouse e os papéis de Data Lake, DW e Lakehouse | Anotado |
| 08 | Camada semântica e governança de dados | Anotado |

## O projeto do curso

- **Empresa fictícia:** Minishop, um e-commerce usado como exemplo ao longo do curso.
- **Ambiente operacional (OLTP):** gerencia pedidos, clientes e estoque no dia a dia.
- **Ambiente analítico (OLAP/DW):** analisa vendas, faturamento e crescimento.
- **Evolução ao longo do curso:** o Minishop ganha um Data Warehouse modelado (matriz dimensional, dimensões e fatos), depois um Data Lake em camadas (Bronze, Prata e Ouro) e, por fim, uma arquitetura final com Lakehouse.
- **Meta do curso:** entender por que essas arquiteturas existem, o que cada uma resolve e como elas se combinam — não é um curso de ferramenta específica.

Detalhes confirmados no curso: o Minishop é um **pequeno e-commerce de produtos físicos** e o sistema de origem é o **OLTP próprio** da empresa. O uso analítico é da diretoria e das áreas de financeiro, marketing e estoque. Volume numérico de dados e responsáveis nomeados pelo projeto **não constam no curso**.

### O mapa da arquitetura, em uma frase por peça

| Peça | O que faz | Pergunta que responde |
|---|---|---|
| **OLTP** | Registra as operações do dia a dia | "Qual é o status do pedido 1050?" |
| **OLAP / DW** | Analisa o histórico com dados organizados para leitura | "Qual foi o faturamento total de março?" |
| **ETL** | Extrai, transforma e carrega os dados no DW | "Como o dado operacional vira dado analítico?" |
| **Data Lake** | Guarda dados brutos de todos os tipos, sem estrutura prévia | "Onde guardo tudo, do jeito que chegou?" |
| **Lakehouse** | Consulta os dados do Data Lake como se fossem tabelas analíticas | "Como analiso sem mover o dado de lugar?" |
| **Camada semântica** | Traduz tabelas técnicas em métricas de negócio padronizadas | "O que é 'faturamento total' para todo mundo?" |
| **Governança** | Cataloga, rastreia e valida os dados | "Posso confiar neste dado? De onde ele veio?" |

---

## Tema 01 · OLTP × OLAP: operar × analisar

### Objetivo

Diferenciar o sistema que **opera** o negócio (OLTP) do sistema que **analisa** o negócio (OLAP), e entender por que os dois não devem morar no mesmo ambiente.

### Antes de começar

- Nada além da ideia de que uma empresa tem sistemas que registram o dia a dia (vendas, pedidos, pagamentos) e pessoas que precisam analisar esses registros depois.

### Passo a passo

#### Passo 1 — Entender o OLTP: o coração do negócio

O **OLTP** (Online Transaction Processing) é o sistema responsável por registrar as operações do dia a dia de uma empresa: registrar um pedido, atualizar um inventário, processar um pagamento ou cadastrar um cliente. Ele garante que as operações ocorram de forma correta, rápida, segura e consistente — é o "coração do negócio".

Características fundamentais de um sistema OLTP:

- **Alta concorrência:** lida com muitos usuários e transações simultâneas sem corromper os dados.
- **Baixa latência:** otimizado para operações rápidas e específicas, com respostas em milissegundos.
- **Dados normalizados:** organiza os dados em tabelas separadas para evitar redundância e garantir a integridade.
- **Transações ACID:** garante a confiabilidade do sistema através de Atomicidade, Consistência, Isolamento e Durabilidade.

#### Passo 2 — Entender o OLAP: analisar o passado

O **OLAP** (Online Analytical Processing) é o sistema que analisa o passado, transformando dados brutos em informações úteis para a tomada de decisões estratégicas.

A diferença aparece no tipo de pergunta:

- O OLTP responde a perguntas específicas sobre registros individuais: *"Qual é o pedido 1050?"*
- O OLAP responde a perguntas sobre padrões e tendências agregadas: *"Qual foi a faturação total de março?"*

Características principais do OLAP:

- **Análise de grandes volumes de dados históricos:** trabalha com meses, anos ou até décadas de informações para identificar tendências.
- **Consultas complexas:** utiliza funções de agregação (soma, média, contagem) e agrupamentos (por mês, categoria, região) para análises aprofundadas.
- **Modelagem de dados orientada à leitura:** prioriza o desempenho de leitura, utilizando estruturas como modelo estrela, tabelas de fatos e tabelas de dimensão (aprofundadas no Tema 03).
- **Escritas em lotes programados:** diferente do OLTP, onde ocorrem milhares de escritas simultâneas, no OLAP as escritas são menos frequentes e ocorrem em lotes.

#### Passo 3 — Comparar os dois lado a lado

| Critério | OLTP | OLAP |
|---|---|---|
| **Tipo de perguntas** | Pontuais e operacionais (endereço de um cliente, status de pagamento) | Agregadas e estratégicas (faturamento total do mês, crescimento de categoria) |
| **Carga de trabalho** | Muitas pequenas transações simultâneas (inserções, atualizações), com foco em baixa latência e consistência | Menos escritas, mas muitas consultas pesadas que percorrem grandes volumes para agregações |
| **Modelagem de dados** | Normalização, para evitar redundância e garantir integridade | Aceita redundância; modelagem multidimensional (modelo estrela, tabela de fatos e dimensões) para facilitar e acelerar consultas analíticas |
| **Tipos de usuários** | Clientes e operadores, focados na experiência do usuário final e nas operações diárias | Analistas de negócios, gestores e cientistas de dados, influenciando decisões estratégicas |

#### Passo 4 — Aplicar ao Minishop

Um e-commerce como o Minishop teria:

- Um ambiente **OLTP** para gerenciar pedidos, clientes e estoque.
- Um ambiente **OLAP** para analisar vendas, faturamento e crescimento.

#### Passo 5 — Separar os ambientes (regra arquitetural)

Misturar cargas OLTP e OLAP no mesmo ambiente é um **erro clássico**: as consultas analíticas podem sobrecarregar o sistema operacional e impactar o usuário final. A separação não é preferência — é uma **necessidade arquitetônica**.

O esquema abaixo mostra o banco OLTP relacional normalizado, desenhado para evitar redundância e garantir a integridade dos dados:

![OLTP](/Arquiteturas/image/Schema_OLTP.png)

*Esquema de banco de dados OLTP relacional normalizado para evitar redundância e garantir a integridade dos dados.*

Leitura do diagrama: é de fato um **diagrama de Chen** (confirmado no curso). As entidades são **cliente, pedido, item, produto, categoria, fatura e estoque**, ligadas pelos relacionamentos **faz, contém, pertence, desconta e gera**.

### Código

Exemplo ilustrativo da diferença de pergunta — a mesma base de pedidos, duas intenções:

```sql
-- Pergunta OLTP: um registro específico, resposta imediata
SELECT status_pagamento
FROM pedidos
WHERE id_pedido = 1050;

-- Pergunta OLAP: agregação sobre o histórico inteiro
SELECT categoria, SUM(valor_total) AS faturamento
FROM pedidos
WHERE data_pedido >= '2026-03-01' AND data_pedido < '2026-04-01'
GROUP BY categoria
ORDER BY faturamento DESC;
```

A segunda consulta varre milhões de linhas e agrupa. Rodar isso no banco que está processando os pagamentos dos clientes é exatamente o erro do Passo 5.

### Resultado esperado

Você consegue olhar para qualquer pergunta de negócio e dizer se ela é OLTP (um registro, agora) ou OLAP (padrão agregado, histórico) — e em qual ambiente ela deveria ser respondida.

### Erros comuns

- **Rodar relatório pesado direto no banco transacional:** a consulta analítica compete por recurso com a operação e degrada o sistema que o cliente está usando.
- **Achar que OLAP é "o mesmo banco, só que maior":** a modelagem é outra (multidimensional, orientada à leitura), a escrita é em lotes e o usuário é outro.
- **Normalizar o ambiente analítico como se fosse OLTP:** redundância controlada no OLAP é intencional — ela acelera a leitura.

### Checklist do Tema 01

- [ ] Sei explicar OLTP e OLAP com minhas palavras
- [ ] Sei classificar uma pergunta como operacional ou analítica
- [ ] Sei citar as 4 características do OLTP (concorrência, latência, normalização, ACID)
- [ ] Sei explicar por que separar os ambientes é necessidade arquitetônica

---

## Tema 02 · Data Warehouse (DW): fundamentos

### Objetivo

Entender o problema que o Data Warehouse resolve e as quatro características que o definem, segundo Bill Inmon.

### Antes de começar

- Tema 01 claro: já existe um ambiente OLTP operando e a necessidade de analisar sem atrapalhar a operação.

### Passo a passo

#### Passo 1 — Nomear o problema

O DW resolve o problema de executar consultas complexas diretamente no banco de dados transacional, o que poderia degradar o desempenho do sistema operacional.

Em vez de analisar "em cima" da operação, os dados são levados para um ambiente próprio, desenhado para análise (o processo que faz esse transporte é o ETL, Tema 05).

#### Passo 2 — As quatro características de Bill Inmon

Um Data Warehouse é:

1. **Orientado por temas:** foca em temas de análise (vendas, clientes, produtos) em vez de processos operacionais.
2. **Integrado:** consolida e padroniza dados de diversas fontes para criar uma "versão única da verdade".
3. **Não volátil:** preserva o histórico dos dados, sem alterar registros antigos, garantindo estabilidade analítica.
4. **Variável no tempo:** permite analisar a evolução do negócio ao longo do tempo, transformando dados operacionais em memória corporativa.

![DW](/Arquiteturas/image/DW.png)

#### Passo 3 — Testar cada característica com uma pergunta

Para fixar, diante de qualquer ambiente que se diz DW, pergunte:

- **Orientado por temas?** As tabelas são organizadas por assunto de análise (vendas, clientes) ou copiam os módulos do sistema operacional?
- **Integrado?** Se duas fontes chamam o mesmo cliente de jeitos diferentes, existe padronização — uma versão única da verdade?
- **Não volátil?** Um registro de 2023 continua igual hoje, ou alguém "corrige" o passado e a análise muda retroativamente?
- **Variável no tempo?** Consigo comparar este março com o março passado e ver a evolução?

### Código

Sem código neste tema: ele é a definição do ambiente. O "como" aparece no Tema 03 (modelagem) e no Tema 05 (ETL).

### Resultado esperado

Você consegue recitar as quatro características de Inmon e dar um exemplo prático de cada uma usando o Minishop (temas: vendas/clientes/produtos; integração: pedidos + estoque + pagamentos padronizados; não volatilidade: histórico de vendas preservado; variável no tempo: crescimento mês a mês).

### Erros comuns

- **Tratar DW como cópia do banco operacional:** copiar tabelas do OLTP para outro servidor não cria um DW — falta orientação por temas, integração e modelagem analítica (este erro volta no Tema 05).
- **Atualizar registros históricos no DW:** quebra a não volatilidade e faz relatórios antigos mudarem de resultado.
- **Confundir DW com Data Lake:** o DW guarda dados já organizados para análise; o Data Lake guarda dados brutos (Tema 06).

### Checklist do Tema 02

- [ ] Sei o problema que o DW resolve
- [ ] Sei as 4 características de Bill Inmon sem consultar
- [ ] Sei dar um exemplo do Minishop para cada característica

---

## Tema 03 · Modelagem multidimensional: fatos, dimensões, estrela e snowflake

### Objetivo

Entender como os dados são organizados dentro do DW: o que é indicador (fato), o que é dimensão, e a diferença entre os modelos estrela e snowflake, incluindo tipos de hierarquia.

### Antes de começar

- Temas 01 e 02: OLAP pede modelagem orientada à leitura, e o DW é orientado por temas.

### Passo a passo

#### Passo 1 — Trocar o diário pelo cubo mágico

No modelo relacional tradicional (OLTP), que é o dia a dia da loja, você registra cada venda como uma linha em um caderno: produto vendido, preço, data, cliente etc. É ótimo para registrar transações e garantir que tudo esteja correto. Mas, se quiser saber *"quantos produtos X foram vendidos na região Sul no mês de abril?"*, teria que folhear muitas páginas e fazer várias contas. É como um **diário detalhado de cada evento**.

No modelo multidimensional (Data Warehouse), a ideia é diferente: em vez de um diário, pense em um **cubo mágico** ou em uma tabela dinâmica muito poderosa.

#### Passo 2 — Definir os indicadores: o que queremos medir

Os **indicadores** são os números que você quer medir — os valores que preenchem o interior do cubo. Por exemplo:

- **Total de vendas**
- Quantidade de produtos vendidos
- Lucro
- Custo

Na implementação, os indicadores moram na **tabela de fatos**.

#### Passo 3 — Definir as dimensões: como queremos analisar

As **dimensões** são as "faces" ou "eixos" do cubo mágico: cada face é uma perspectiva pela qual você olha os indicadores.

- **Dimensão Tempo:** vendas por ano, mês, dia, semana.
- **Dimensão Produto:** vendas por tipo de produto, categoria, marca.
- **Dimensão Cliente:** vendas por tipo de cliente, região do cliente, idade do cliente.
- **Dimensão Localização:** vendas por loja, cidade, estado.

Modelar multidimensionalmente é montar esse cubo: definir quais são os números importantes (indicadores) e quais são as lentes pelas quais você analisa esses números (dimensões).

Para responder *"quantos produtos X foram vendidos na região Sul no mês de abril?"*, você simplesmente "gira" as faces para Produto X, Região Sul e Mês de Abril — e o valor (o indicador de quantidade de vendas) já está lá, pronto para ser lido.

**Em resumo:**

- **Modelo Relacional (OLTP):** foca em registrar cada detalhe das transações. É um livro-caixa detalhado.
- **Modelo Multidimensional (DW):** foca em organizar os dados para que as perguntas de negócio sejam respondidas de forma rápida e intuitiva. É um painel de controle interativo, um cubo mágico de informações.

#### Passo 4 — Modelo Estrela: o mais comum e simples

![Modelo Estrela](/Arquiteturas/image/Estrela.png)

No modelo estrela, cada dimensão é uma **única tabela desnormalizada**, contendo todos os atributos e níveis hierárquicos. No centro fica a **tabela de fatos**, que se conecta a todas as dimensões e armazena os indicadores.

- **Vantagem:** simplicidade das consultas e melhor desempenho, pois exige menos joins.
- **Desvantagem:** redundância de dados e dificuldade em atualizar a estrutura das dimensões.

#### Passo 5 — Modelo Snowflake (Floco de Neve): dimensões normalizadas

![Modelo Snowflake](/Arquiteturas/image/Snowflake.png)

No snowflake, as tabelas de dimensão são **normalizadas**: os níveis hierárquicos são distribuídos em múltiplas tabelas que se relacionam entre si.

- **Vantagem:** reduz a redundância de dados e facilita a manutenção estrutural das dimensões.
- **Desvantagem:** aumenta a complexidade das consultas e o número de joins necessários.

| Critério | Estrela | Snowflake |
|---|---|---|
| Dimensões | Uma tabela desnormalizada por dimensão | Níveis hierárquicos em múltiplas tabelas normalizadas |
| Joins na consulta | Menos | Mais |
| Redundância | Maior | Menor |
| Manutenção da estrutura | Mais difícil | Mais fácil |
| Desempenho de leitura | Melhor | Pior (mais joins) |

#### Passo 6 — Reconhecer os tipos de hierarquia

Hierarquia é o caminho de níveis dentro de uma dimensão (ex.: Cidade → Estado → País). Três situações:

- **Hierarquias regulares:** todos os membros de um nível inferior percorrem o mesmo número de níveis até o topo (ex.: Cidade → Estado → País). Estrela e snowflake funcionam bem para elas.
- **Hierarquias irregulares:** alguns membros pulam níveis hierárquicos (ex.: uma cidade que se liga diretamente a um país, sem estado intermediário). O snowflake tem dificuldade em representá-las; o modelo estrela consegue, permitindo **valores nulos** nas colunas dos níveis ausentes.
- **Modelo Pai-Filho:** solução para hierarquias complexas e irregulares. Cada linha da tabela representa uma relação hierárquica entre dois elementos (pai e filho), independentemente do nível.
  - **Vantagem:** flexibilidade para qualquer estrutura hierárquica.
  - **Desvantagem:** complexidade das consultas, que exigem operações elaboradas como joins recursivos.

### Código

Exemplo ilustrativo de consulta sobre um modelo estrela — repare que é um join por dimensão, direto na fato:

```sql
-- "Quantos produtos X foram vendidos na região Sul no mês de abril?"
-- (nomes de tabelas/colunas ilustrativos)
SELECT p.nome_produto,
       SUM(f.quantidade_vendida) AS total_vendido
FROM fato_vendas f
JOIN dim_produto     p ON p.sk_produto     = f.sk_produto
JOIN dim_localizacao l ON l.sk_localizacao = f.sk_localizacao
JOIN dim_tempo       t ON t.sk_tempo       = f.sk_tempo
WHERE p.nome_produto = 'Produto X'
  AND l.regiao = 'Sul'
  AND t.ano = 2026 AND t.mes = 4
GROUP BY p.nome_produto;
```

Leitura do exemplo: a fato guarda o indicador (`quantidade_vendida`); cada dimensão entra com um filtro (a "face do cubo" que foi girada). No snowflake, filtrar por região poderia exigir joins adicionais dentro da própria dimensão de localização (cidade → estado → região).

### Resultado esperado

Diante de uma pergunta de negócio, você consegue separar: qual é o indicador (vai para a fato) e quais são as dimensões de análise. E consegue justificar estrela × snowflake pelo equilíbrio entre desempenho de leitura e redundância/manutenção.

### Erros comuns

- **Colocar indicador dentro da dimensão** (ou atributo descritivo somável na fato sem critério): indicador é número que se agrega; dimensão é o contexto pelo qual se filtra e agrupa.
- **Normalizar tudo por reflexo de OLTP:** no DW, a desnormalização da estrela é uma escolha de desempenho, não descuido.
- **Ignorar hierarquias irregulares no desenho:** se algum membro pula nível, o snowflake sofre; a estrela resolve com nulos, e o pai-filho resolve com flexibilidade ao custo de consulta complexa.

### Checklist do Tema 03

- [ ] Sei explicar fato × dimensão com a analogia do cubo
- [ ] Sei desenhar (no papel) um modelo estrela simples do Minishop
- [ ] Sei comparar estrela e snowflake em joins, redundância e manutenção
- [ ] Sei diferenciar hierarquia regular, irregular e modelo pai-filho

---

## Tema 04 · O DW do Minishop: matriz dimensional, atributos degenerados e surrogate keys

### Objetivo

Aplicar a modelagem multidimensional ao Minishop: organizar fatos e dimensões numa matriz dimensional e dominar dois detalhes que aparecem em toda fato real — atributos degenerados e surrogate keys.

### Antes de começar

- Tema 03: fatos, dimensões, estrela e snowflake.

### Passo a passo

#### Passo 1 — Desenhar o DW do Minishop

O ponto de partida é o esquema do DW do Minishop:

![Matriz Dimensão](/Arquiteturas/image/BD.png)

Transcrição do esquema (modelo estrela):

- **Fatos:** `Fato_Vendas` (medidas de quantidade, valor de venda/custo, margem e ticket), `Fato_Estoque` (saldo em estoque) e `Fato_Financeiro` (valor a receber, valor em atraso e faixa de aging).
- **Dimensões:** Tempo, Cliente (cidade, estado e faixa etária), Produto (nome e categoria) e Dispositivo. Promoção entra como atributo/dimensão Tipo 1 e a aging list apoia o financeiro.

#### Passo 2 — Montar a matriz dimensional

A **matriz dimensional** (bus matrix) cruza os processos/fatos do negócio com as dimensões que os descrevem. Ela serve para enxergar, numa tabela só, quais dimensões são compartilhadas entre fatos diferentes — é o mapa que evita criar "dimensão cliente" de um jeito num fato e de outro jeito em outro.

![Matriz Dimensão](/Arquiteturas/image/Matriz_dim.png)

![Matriz Dimencional](/Arquiteturas/image/Matriz_dimencional.png)

Como ler e montar (procedimento geral):

1. Liste os fatos/processos a analisar (linhas da matriz) — ex.: vendas.
2. Liste as dimensões candidatas (colunas) — ex.: tempo, produto, cliente, localização.
3. Marque o cruzamento quando aquela dimensão descreve aquele fato.
4. Dimensão marcada em vários fatos = dimensão compartilhada (conforme): deve ser a mesma tabela para todos.

Resultado da matriz do Minishop: faturamento, margem, ticket médio e número de pedidos cruzam com **tempo, cliente, produto e dispositivo**; clientes novos cruzam com tempo e cliente; estoque, com tempo e produto; e o financeiro, com tempo, cliente e aging. Taxa de cancelamento aparece como indicador possível.

#### Passo 3 — Atributos degenerados: o que fica na fato sem virar dimensão

Um **atributo degenerado** é uma característica que existe na tabela de fatos, mas não pertence diretamente a uma dimensão. Não há justificativa para criar uma dimensão própria para ele.

Exemplo clássico: **número do pedido** ou **número do documento fiscal**. Essas informações estão diretamente associadas à ocorrência do fato, mas não representam uma entidade analítica que justifique uma dimensão separada. Por isso, permanecem na própria tabela de fatos.

Cuidados:

- Use com cautela: muitos atributos degenerados aumentam o volume e a largura da tabela de fatos, impactando o desempenho, especialmente em grande escala.
- O modelo dimensional deve priorizar informações relevantes para a análise, e não reproduzir processos operacionais.

Teste rápido para decidir: *"Vou filtrar/agrupar análises por este atributo, com atributos próprios dele?"* Se sim, é dimensão. Se é só um identificador da ocorrência (número do pedido), é degenerado.

#### Passo 4 — Surrogate keys: a chave substituta das dimensões

No modelo dimensional, **não usamos as chaves naturais** (os identificadores originais dos sistemas transacionais) para identificar os membros das dimensões. Criamos uma **chave substituta (surrogate key)**, geralmente um número sequencial inteiro. Ela não tem significado para o negócio, mas é crucial dentro do DW.

Por que ela importa:

- **Eficiência em joins:** joins com números inteiros são muito mais eficientes do que com textos, códigos longos ou chaves compostas — fundamental com milhões ou bilhões de linhas na fato.
- **Otimização de espaço e indexação:** inteiros ocupam menos espaço em disco, o que facilita a indexação e melhora o desempenho das consultas.
- **Simplificação do modelo:** é a surrogate key que liga a dimensão à fato, e não o código original do sistema operacional.
- **Consistência:** garante identificação única e consistente para cada membro do nível folha da dimensão.

Onde ela aparece: na dimensão, como **chave primária** do nível folha; e na tabela de fatos, como **chave estrangeira**, conectando cada evento da fato ao membro correspondente da dimensão.

![DW](/Arquiteturas/image/DW.png)

### Código

Exemplo ilustrativo de como dimensão e fato se ligam pela surrogate key, mantendo a chave natural apenas como atributo de referência:

```sql
-- Dimensão: sk_cliente é a surrogate key (inteiro sequencial, sem significado de negócio)
-- id_cliente_origem é a chave natural vinda do sistema transacional
CREATE TABLE dim_cliente (
    sk_cliente        INT PRIMARY KEY,
    id_cliente_origem VARCHAR(50),
    nome_cliente      VARCHAR(200),
    regiao            VARCHAR(50)
);

-- Fato: guarda as surrogate keys das dimensões + indicadores
-- numero_pedido é atributo degenerado (fica na fato, sem dimensão própria)
CREATE TABLE fato_vendas (
    sk_tempo          INT,
    sk_produto        INT,
    sk_cliente        INT,
    numero_pedido     VARCHAR(50),
    quantidade_vendida INT,
    valor_total       DECIMAL(12, 2)
);
```

### Resultado esperado

Você consegue olhar para o desenho de um DW e apontar: onde estão as surrogate keys, qual coluna é atributo degenerado e por que a chave natural do sistema de origem não é usada para ligar fato e dimensão.

### Erros comuns

- **Usar a chave natural como ligação fato–dimensão:** códigos de origem podem ser texto longo, compostos ou mudar de formato entre sistemas — joins ficam lentos e frágeis.
- **Criar dimensão para número de pedido:** é o caso clássico de atributo degenerado; dimensão sem atributos analíticos só adiciona join inútil.
- **Encher a fato de atributos degenerados:** cada um alarga a tabela mais consultada do DW e cobra desempenho em escala.
- **Dar significado de negócio à surrogate key:** ela é só um inteiro sequencial; significado mora nos atributos da dimensão.

### Checklist do Tema 04

- [ ] Sei montar e ler uma matriz dimensional
- [ ] Sei decidir se um atributo é degenerado ou vira dimensão
- [ ] Sei explicar os 4 motivos da surrogate key (joins, espaço/indexação, simplificação, consistência)
- [ ] Sei onde a surrogate key aparece (PK na dimensão, FK na fato)

---

## Tema 05 · ETL: cargas, lookup, SCD Type 2, dimensão tempo e cargas incrementais

### Objetivo

Entender o processo que enche o DW de dados: as três etapas do ETL, como as surrogate keys são resolvidas (lookup), como o histórico de mudanças é preservado (SCD Type 2), como a dimensão tempo é gerada e quais estratégias de carga usar depois da primeira.

### Antes de começar

- Temas 02–04: o DW existe como desenho (fatos, dimensões, surrogate keys). Falta o processo que o alimenta.

### Passo a passo

#### Passo 1 — Entender por que o ETL existe

O **ETL** (Extract, Transform, Load) é o que realmente operacionaliza o Data Warehouse, transformando o modelo teórico em um sistema analítico funcional e contínuo.

- **A necessidade do ETL:** um DW, por mais bem modelado que seja, não tem valor sem dados. O ETL preenche o DW e o transforma de projeto em sistema analítico vivo.
- **Ponte entre OLTP e DW:** o ETL conecta os sistemas operacionais (que registram as transações do dia a dia) ao DW (focado em análise e consolidação de histórico).
- **Integração de múltiplas fontes:** o DW não se limita a um único OLTP. Ele integra APIs, Web Services, bancos de dados de parceiros e até arquivos locais (planilhas, textos), construindo uma visão analítica unificada.

#### Passo 2 — As três etapas do ETL

1. **Extract (Extração):** coleta dos dados das fontes de origem (bancos de dados, arquivos, APIs). O foco é capturar os dados de forma confiável, **sem aplicar regras de negócio complexas ainda**.
2. **Transform (Transformação):** a etapa mais crucial — os dados operacionais são preparados para o ambiente analítico:
   - aplicação de regras de negócio;
   - padronização de formatos;
   - tratamento de inconsistências;
   - correção de dados inválidos;
   - criação de novos atributos analíticos;
   - conversão das chaves operativas em **surrogate keys**.
3. **Load (Carga):** os dados transformados são inseridos nas tabelas de dimensão e de fatos. Mecanismos de controle, como gestão de históricos e verificação de integridade, garantem a confiabilidade das análises.

> **DW não é cópia do OLTP.** É um erro comum pensar que o DW é apenas uma cópia do banco operacional. O objetivo é outro (análise de negócio) — por isso os dados são reorganizados e transformados no caminho.

#### Passo 3 — Lookup: trocar a chave natural pela surrogate key

As surrogate keys são códigos sequenciais que identificam os membros das dimensões. O ETL gera essas chaves a partir dos códigos naturais e as usa para **substituir os códigos naturais dos sistemas operacionais nas tabelas de fatos** — esse processo de consulta e substituição é o **lookup**.

Exemplo de lookup antes do preenchimento da dimensão:

![Lookup](/Arquiteturas/image/LOOKUP.png)

Exemplo de lookup com a dimensão preenchida:

![Lookup](/Arquiteturas/image/LOOKUP_preenchida.png)

Ordem prática que isso impõe: **dimensões são carregadas antes dos fatos**, porque a fato precisa encontrar a surrogate key de cada membro no momento da carga.

Lookup sem correspondência: o curso **não apresenta uma estratégia formal** para esse caso (nada de membro desconhecido/inferido) — ele pressupõe as dimensões já carregadas antes dos fatos, como na ordem prática acima.

#### Passo 4 — SCD Type 2: preservar o histórico de mudanças

Em alguns casos, como nas **Slowly Changing Dimensions (SCD) Type 2**, quando um atributo relevante de um registro muda (ex.: endereço de um cliente), uma **nova linha é criada na dimensão em vez de atualizar a existente**.

Isso preserva o histórico completo das mudanças e garante que as análises reflitam o contexto de cada período: a venda de 2024 continua associada ao endereço que o cliente tinha em 2024, e não ao endereço atual.

Colunas de controle do SCD Type 2 no curso: **`ValidFrom`/`ValidTo`** delimitam a vigência de cada versão (a versão vigente vai até `9999-12-31`) e uma **flag marca a versão atual**. Cada nova versão recebe uma **nova surrogate key**, mantendo a mesma chave natural — e a fato aponta para a surrogate key válida na data do fato.

#### Passo 5 — Carga inicial × carga incremental

- **Carga inicial:** popula o DW pela primeira vez, carregando todo o histórico disponível das fontes.
- **Carga incremental:** depois da inicial, mantém o DW atualizado inserindo apenas novos dados ou modificações desde a última carga.

#### Passo 6 — Gerar a dimensão tempo sem buracos

Três enfoques para garantir a integridade das datas na dimensão tempo:

| Enfoque | Como funciona | Problema |
|---|---|---|
| **Preguiçoso** | Criar um período muito amplo de datas fixas | Garante que nenhuma data falte, mas cria muitos registros desnecessários |
| **Só datas da fato** | Gerar apenas as datas que aparecem na tabela de fatos | Mais eficiente, mas cria lacunas que prejudicam a visualização de séries históricas |
| **Equilíbrio (melhor estratégia)** | Identificar a data mínima e a máxima na fato e gerar **todos os dias contínuos** nesse intervalo | Evita datas desnecessárias e garante série temporal contínua |

#### Passo 7 — Escolher a estratégia de carga incremental da fato

Três estratégias, conforme o que a fato oferece para identificar registros:

1. **Baseada na chave natural:** atualiza ou insere registros com base em uma chave natural clara e única. Use quando a fato tem um identificador natural confiável vindo da origem.
2. **Baseada na combinação de chaves substitutas das dimensões:** usada quando a tabela de fatos **não tem chave natural própria** — a combinação das surrogate keys das dimensões é o que identifica o registro.
3. **Reprocessamento baseado no período de tempo:** elimina todos os dados de um período específico da fato e recarrega todos os dados desse período. Lida bem com novos registros, modificações **e exclusões**, mas exige a leitura completa do período.

Detalhes de implementação do curso: a detecção de mudanças combina **chave natural + data de atualização + comparação de atributos**. Para exclusões não há soft-delete formal — quem cobre exclusões e registros atrasados é a **janela de reprocessamento** (delete + reload do período, estratégia 3). A primeira carga é completa; as seguintes são incrementais.

#### Passo 8 — Processos de ETL no Minishop (imagens da aula)

Cargas dimensionais:

![CargasDimensões](/Arquiteturas/image/CargasDim.png)

Carga 1 (factual):

![CargasFactuais](/Arquiteturas/image/cargasFato1.png)

Carga 2 (factual):

![CargasFactuais](/Arquiteturas/image/cargaFato2.png)

Carga 3 (factual):

![CargasFactuais](/Arquiteturas/image/cargaFato3.png)

Leitura das imagens: o curso apresenta três abordagens de ETL e o Minishop usa um **programa com SQL/DuckDB**. A ordem é **dimensões primeiro, fatos depois**, com orquestração das cargas. Na evolução para Lakehouse, o ETL passa a consumir a camada **Silver**.

### Código

Exemplos ilustrativos dos dois movimentos centrais deste tema.

Lookup — resolver a surrogate key ao carregar a fato:

```sql
-- A origem traz a chave natural (id_cliente_origem);
-- a fato grava a surrogate key encontrada na dimensão.
INSERT INTO fato_vendas (sk_tempo, sk_produto, sk_cliente, numero_pedido,
                         quantidade_vendida, valor_total)
SELECT t.sk_tempo,
       p.sk_produto,
       c.sk_cliente,              -- resultado do lookup
       o.numero_pedido,           -- atributo degenerado
       o.quantidade,
       o.valor_total
FROM origem_pedidos o
JOIN dim_cliente c ON c.id_cliente_origem = o.id_cliente_origem
JOIN dim_produto p ON p.id_produto_origem = o.id_produto_origem
JOIN dim_tempo   t ON t.data              = o.data_pedido;
```

Reprocessamento por período — apaga a janela e recarrega:

```sql
-- Estratégia 3: simples e trata inserções, alterações e exclusões do período
DELETE FROM fato_vendas
WHERE sk_tempo IN (SELECT sk_tempo FROM dim_tempo
                   WHERE data >= '2026-03-01' AND data < '2026-04-01');

-- em seguida, recarregar março inteiro a partir da origem (lookup incluído)
```

### Resultado esperado

Você consegue desenhar o fluxo completo: fontes → extração → transformação (regras, padronização, lookup de surrogate keys) → carga de dimensões (com SCD Type 2 quando o histórico importa) → carga de fatos (inicial uma vez, incremental depois) — e justificar a estratégia de carga escolhida.

### Erros comuns

- **Transformar na extração:** a extração deve capturar com confiabilidade; regra de negócio complexa é papel da transformação. Misturar as duas dificulta reprocessar quando a regra muda.
- **Carregar fato antes da dimensão:** sem dimensão preenchida, o lookup não encontra surrogate key e a fato fica órfã.
- **Atualizar a dimensão por cima quando o histórico importa:** sem SCD Type 2, análises antigas passam a refletir o atributo novo — o passado muda.
- **Dimensão tempo com lacunas:** séries históricas com buracos distorcem gráficos e comparações período a período.
- **Reprocessar tudo sempre:** funciona, mas lê o histórico inteiro a cada carga; incremental existe para não pagar esse custo sem necessidade.

### Checklist do Tema 05

- [ ] Sei as 3 etapas do ETL e o que acontece em cada uma
- [ ] Sei explicar lookup e por que dimensão carrega antes de fato
- [ ] Sei o que o SCD Type 2 preserva e quando usar
- [ ] Sei gerar a dimensão tempo pela estratégia do equilíbrio
- [ ] Sei diferenciar carga inicial, incremental (chave natural / combinação de SKs) e reprocessamento por período

---

## Tema 06 · Data Lake: camadas Bronze, Prata e Ouro

### Objetivo

Entender o que é um Data Lake, para que ele serve, como ele se organiza em camadas e como ele muda o fluxo de dados em relação ao ETL clássico.

### Antes de começar

- Temas 02 e 05: o DW guarda dados organizados para análise, e o ETL transforma antes de carregar. O Data Lake inverte parte dessa lógica.

### Passo a passo

#### Passo 1 — Definir o Data Lake

O **Data Lake (DL)** é um repositório centralizado que armazena grandes volumes de dados brutos, de diversas fontes e em seus formatos originais. Pense nele como um "grande lago" onde todos os tipos de dados — estruturados, semiestruturados e não estruturados — são despejados **sem a necessidade de uma estrutura pré-definida**.

Para que ele serve:

- **Armazenar dados brutos:** preserva os dados exatamente como foram gerados, permitindo análises futuras mesmo que a finalidade inicial não seja clara.
- **Flexibilidade:** trabalha com diferentes tipos e formatos (JSON, logs, CSV etc.) sem a rigidez de um DW tradicional.
- **Ingestão rápida:** como não exige transformações prévias, a ingestão é muito mais ágil.
- **Base para análises avançadas:** fonte para Data Warehouses, Data Marts e outras ferramentas analíticas; ideal para machine learning e IA, que muitas vezes precisam dos dados em estado bruto.
- **Reprocessamento:** se uma regra de negócio mudar ou surgir uma nova análise, os dados brutos estão disponíveis para reprocessar sem voltar às fontes originais.

Em resumo: o Data Lake é peça fundamental das arquiteturas modernas, oferecendo flexibilidade e capacidade de armazenamento para o volume e a variedade de dados atuais.

![Data Lake](/Arquiteturas/image/Schema_DL.png)

#### Passo 2 — Organizar em camadas: Bronze, Prata e Ouro

A organização em camadas separa o dado pelo nível de preparo:

- **Bronze** — camada de entrada
- **Prata** — camada de qualidade
- **Ouro** — camada de negócio

Detalhando cada uma:

| Camada | Também chamada de | O que contém |
|---|---|---|
| **Bronze** | RAW | Dados exatamente como chegam das fontes originais, **sem nenhuma transformação** — o "estado bruto" |
| **Prata** | Staged | Dados com transformação inicial: limpeza, padronização de formatos ou conversão para formatos mais eficientes de processamento, como Parquet ou ORC |
| **Ouro** | Curated | Dados organizados e preparados para consumo analítico: prontos para dashboards, projetos de ciência de dados ou para alimentar o DW |

![Data Lake](/Arquiteturas/image/camadas_dl.png)

Quem usa o Data Lake:

![datalake](/Arquiteturas/image/datalake.png)

Quem usa cada camada, segundo a aula: **Bronze** — engenharia de dados; **Prata (Silver)** — cientistas e analistas de dados e engenharia; **Ouro** — áreas de negócio e BI.

#### Passo 3 — Entender a mudança de fluxo: de ETL para EL

A principal mudança que o Data Lake traz é a alteração no fluxo de transporte e transformação:

- **Arquitetura clássica — ETL:** extrair, **transformar** e carregar; as transformações ocorrem **antes** do armazenamento analítico.
- **Com Data Lake — EL:** extrair e **carregar** primeiro, no formato original; as transformações acontecem **depois**, dentro do próprio lago.

Vantagens dessa inversão:

- Preservação dos dados brutos, permitindo reprocessamento e maior flexibilidade.
- Separação mais clara entre ingestão e transformação — arquitetura mais modular e escalável.
- O Data Lake vira ponto central para diferentes consumidores (cientistas de dados, engenheiros de Machine Learning) e também alimenta o DW.

#### Passo 4 — Formatos de arquivo do Data Lake

Formatos muito utilizados:

- **Parquet:** formato aberto, colunar binário, otimizado para desempenho analítico; ocupa menos espaço em disco e permite leituras rápidas.
- **Avro:** formato de serialização de dados binários, eficiente para armazenar e trocar grandes volumes; guarda os dados e o esquema (em JSON) no mesmo arquivo ou separadamente.

#### Passo 5 — O Data Lake no Minishop, camada por camada

**Camada Bronze**

![Data Lake no Minishop](/Arquiteturas/image/DL_Minishop_bronze.png)

**Camada Prata**

![Data Lake no Minishop](/Arquiteturas/image/DL_Minishop_prata.png)

**Camada Ouro**

![Data Lake no Minishop](/Arquiteturas/image/DL_Minishop_ouro.png)

Leitura das imagens, camada por camada:

- **Bronze:** dumps diários no formato original, particionados por data.
- **Prata (Silver):** Parquet, com limpeza, desnormalização e joins.
- **Ouro:** Parquet com agregados prontos para consumo.

### Código

Sem código de ferramenta neste tema. O "passo a passo executável" do Data Lake é a organização — exemplo ilustrativo de estrutura de pastas por camada:

```text
datalake/
├── bronze/          # bruto, como chegou (JSON, CSV, logs...)
│   └── pedidos/
├── prata/           # limpo e padronizado (Parquet/ORC)
│   └── pedidos/
└── ouro/            # pronto para consumo (dashboards, ciência de dados, DW)
    └── pedidos/
```

Regra prática que decorre das definições: dado novo sempre **entra pela Bronze**; ninguém consome a Bronze direto para relatório — consumo é da Ouro (ou da Prata, para exploração).

### Resultado esperado

Você consegue explicar o Data Lake sem confundi-lo com o DW, dizer o que mora em cada camada (Bronze/RAW, Prata/Staged, Ouro/Curated) e por que o fluxo vira EL em vez de ETL.

### Erros comuns

- **Despejar tudo sem camada nenhuma:** lago sem organização vira "pântano de dados" — ninguém sabe o que é bruto, o que é confiável e o que pode consumir.
- **Transformar antes de guardar o bruto:** perde-se a matéria-prima do reprocessamento; se a regra mudar, não há de onde recalcular sem voltar à fonte.
- **Consumir direto da Bronze para dashboard:** dado bruto tem duplicidade, formato inconsistente e erro da origem — relatório oficial pede camada Ouro (ou DW).
- **Achar que Data Lake substitui o DW:** nas anotações, o lago também **alimenta** o DW; são papéis diferentes (detalhe no Tema 07).

### Checklist do Tema 06

- [ ] Sei definir Data Lake e citar para que ele serve
- [ ] Sei o que contém Bronze, Prata e Ouro (e os nomes RAW/Staged/Curated)
- [ ] Sei explicar a troca de ETL para EL e suas vantagens
- [ ] Sei diferenciar Parquet e Avro em uma frase cada

---

## Tema 07 · Lakehouse e os papéis de Data Lake, DW e Lakehouse

### Objetivo

Entender a proposta do Lakehouse, os três elementos que o compõem, e — com um exemplo prático de e-commerce — qual é o papel de cada arquitetura quando elas coexistem.

### Antes de começar

- Temas 02, 05 e 06: DW (análise organizada), ETL (transporte com transformação) e Data Lake (bruto em camadas).

### Passo a passo

#### Passo 1 — A proposta do Lakehouse

O **Lakehouse** propõe que os dados continuem armazenados no Data Lake de forma bruta, mas sejam organizados e acessados **como se fossem tabelas analíticas**. Isso permite consultas analíticas diretamente sobre os dados no próprio Data Lake, eliminando a necessidade de mover continuamente os dados para um DW.

Vantagens:

- Mantém o armazenamento escalável e de baixo custo do Data Lake.
- Incorpora organização em estruturas consultáveis como tabelas.
- Permite executar consultas SQL, aplicar governança, controlar versões e estruturar datasets para análise.
- Transforma o Data Lake em uma plataforma analítica mais poderosa.

> O Lakehouse não necessariamente substitui o Data Lake ou o Data Warehouse, mas surge como uma evolução para reduzir movimentações desnecessárias de dados, simplificar a arquitetura e aproveitar melhor as ferramentas modernas de processamento distribuído.

#### Passo 2 — Os três elementos da arquitetura Lakehouse (analogia da biblioteca)

Imagine uma biblioteca enorme, cheia de livros de todos os tipos, organizados de forma bem flexível: esse é o seu **Data Lake**, onde os dados (livros) estão guardados em arquivos, de forma escalável e com baixo custo.

Agora imagine pesquisar algo específico nessa biblioteca — todos os livros de um autor, ou sobre um assunto. Se os livros fossem folhas soltas, seria difícil e demorado. O Lakehouse adiciona ferramentas e um sistema de organização inteligente a essa biblioteca:

1. **Formatos de arquivos otimizados:** os livros em formatos especiais (como Parquet ou Avro), que permitem encontrar rapidamente a informação sem ler o livro inteiro — projetados para leituras eficientes.
2. **Catálogo de metadados:** um índice super detalhado da biblioteca. Ele não guarda os livros, mas sabe onde cada um está, qual o formato, quais os capítulos (esquema das colunas) e outras informações. Ferramentas como **Hive Metastore** ou **AWS Glue Catalog** fazem esse papel.
3. **Motores de processamento analítico:** pesquisadores muito rápidos e eficientes, que usam o índice (catálogo) e os formatos especiais para encontrar e analisar o que foi pedido, executando consultas complexas diretamente nos dados do Data Lake, sem movê-los. Exemplos: **Apache Spark, Trino, Presto ou DuckDB**.

Combinando os três, o Lakehouse transforma a "biblioteca flexível" (Data Lake) em ambiente de pesquisas e análises complexas e eficientes, como uma "biblioteca super organizada e especializada" (DW) — mantendo a flexibilidade e o baixo custo da biblioteca original.

Confirmado no curso: o motor é **DuckDB**. Spark e Databricks aparecem como exemplos de processamento, e **Iceberg, Delta Lake e Hudi** como formatos de tabela do Lakehouse.

#### Passo 3 — Os papéis de cada arquitetura, num e-commerce

Imagine uma grande empresa de e-commerce que vende produtos online.

**Data Lake (camada Ouro) — dados preparados para exploração**

- **Exemplo:** a empresa coleta cliques dos usuários no site, histórico de navegação, produtos visualizados, dados de sensores de estoque e logs de servidores. Esses dados brutos vão para o Data Lake; após limpeza e padronização iniciais (remover duplicados, padronizar formatos de data, extrair informações básicas de endereço), são movidos para a camada Ouro.
- **Papel:** cientistas de dados exploram esses dados para entender padrões de comportamento do cliente, construir modelos de recomendação de produtos ou identificar anomalias no tráfego do site. Os dados estão organizados por domínio (clientes, produtos), mas ainda **sem modelo analítico rígido**.

**Data Warehouse — relatórios e métricas oficiais**

- **Exemplo:** para os relatórios financeiros mensais, a empresa precisa do faturamento exato por categoria de produto, da margem de lucro por região e do desempenho de vendas por vendedor. Os dados são extraídos do Data Lake (ou de outras fontes), transformados e carregados no DW em modelo de fatos e dimensões — fato de vendas, dimensões de tempo, produto, cliente e região.
- **Papel:** garantir relatórios consistentes e confiáveis, com métricas de negócio ("faturamento", "margem de lucro") calculadas sempre da mesma forma. É o ambiente dos **indicadores oficiais** e dos dashboards executivos.

**Lakehouse — SQL direto sobre os arquivos do lago**

- **Exemplo:** o marketing quer analisar rapidamente o impacto de uma nova campanha promocional sobre o volume de vendas de um produto, cruzando dados de cliques no site (no Data Lake) com dados de vendas (no DW ou também no Data Lake). Precisa de uma consulta SQL rápida sobre grandes volumes que ainda estão em arquivos no lago, sem esperar a modelagem e carga completas num DW tradicional.
- **Papel:** permitir consultas SQL complexas diretamente sobre os arquivos do Data Lake, como se fossem tabelas, aproveitando a escalabilidade do lago e a capacidade analítica do SQL — evitando duplicação de dados e agilizando análises que não precisam de modelo multidimensional tão rígido quanto o do DW.

**Em resumo:** o Data Lake (camada Ouro) é para dados preparados para exploração; o DW é para relatórios e métricas de negócio estruturadas; e o Lakehouse é para análises SQL diretas sobre grandes volumes no Data Lake, reduzindo movimentação e duplicação.

#### Passo 4 — A arquitetura final do Minishop

**Data Lakehouse no Minishop**

![Data Lakehouse no Minishop](/Arquiteturas/image/LW_Arquitetura.png)

**Data Warehouse no Minishop**

![Data Warehouse no Minishop](/Arquiteturas/image/ETL_DW_Arquitetura.png)

Leitura das imagens: o fluxo final é **OLTP → Bronze → Silver → Ouro → DW** (modelo estrela para BI e camada semântica), com a alternativa de consumo direto da camada Ouro.

### Código

Exemplo ilustrativo da experiência Lakehouse: SQL comum, mas a "tabela" é um dataset de arquivos no Data Lake registrado no catálogo de metadados:

```sql
-- Consulta estilo Lakehouse: SQL sobre dados que vivem em arquivos no lago
-- (nomes ilustrativos; o motor — Spark, Trino, Presto — lê via catálogo)
SELECT produto,
       COUNT(*) AS cliques,
       SUM(CASE WHEN comprou THEN 1 ELSE 0 END) AS compras
FROM lake.cliques_campanha
WHERE data_evento >= '2026-03-01'
GROUP BY produto
ORDER BY compras DESC;
```

O ponto não é a sintaxe — é que ninguém precisou copiar esses dados para um DW antes de perguntar.

### Resultado esperado

Diante de uma necessidade ("explorar comportamento", "fechar o faturamento oficial do mês", "cruzar cliques com vendas agora"), você sabe dizer qual arquitetura atende e por quê — sem declarar uma "vencedora" única.

### Erros comuns

- **Apresentar o Lakehouse como substituto obrigatório de tudo:** nas anotações, ele é evolução que reduz movimentação — DW e Data Lake continuam tendo papéis próprios.
- **Confundir Lakehouse com "Data Lake com SQL por cima" sem os três elementos:** sem formatos otimizados, catálogo de metadados e motor analítico, não há consulta eficiente sobre arquivos.
- **Mandar exploração livre para o DW:** modelo rígido de fatos e dimensões é para métrica oficial; exploração pede a flexibilidade da camada Ouro do lago.

### Checklist do Tema 07

- [ ] Sei a proposta do Lakehouse em uma frase
- [ ] Sei os 3 elementos (formatos otimizados, catálogo de metadados, motores analíticos) e um exemplo de ferramenta de cada
- [ ] Sei o papel de Data Lake (Ouro), DW e Lakehouse no exemplo do e-commerce
- [ ] Sei explicar a analogia da biblioteca com minhas palavras

---

## Tema 08 · Camada semântica e governança de dados

### Objetivo

Entender as duas camadas que ficam "por cima" da arquitetura: a camada semântica, que traduz tabelas técnicas em métricas de negócio padronizadas, e a governança, que garante que os dados sejam confiáveis, encontráveis e rastreáveis.

### Antes de começar

- Temas anteriores: já existem dados organizados (DW/Lakehouse) e pessoas querendo consumir métricas sem conhecer as tabelas.

### Passo a passo

#### Passo 1 — A camada semântica é o cardápio do restaurante

Imagine um restaurante grande e sofisticado, com uma cozinha enorme e complexa — o seu DW ou Lakehouse, onde os dados são armazenados e processados numa linguagem técnica que só os chefs (engenheiros de dados) entendem.

Os clientes do restaurante são os analistas de negócios, cientistas de dados e ferramentas de BI. Eles não querem saber como cada ingrediente foi cortado ou qual panela foi usada: querem pedir pratos específicos, como "a faturação do mês" ou "o ticket médio do cliente".

A **camada semântica** é o cardápio desse restaurante:

- **Traduz a complexidade da cozinha para a linguagem dos clientes.** Em vez de "tabela de vendas", "tabela de produtos", "tabela de clientes", o cliente vê "Faturamento Total", "Número de Pedidos", "Ticket Médio".
- **Padroniza os "pratos".** Se o cliente pede "Faturamento Total", o cardápio garante que todos os chefs (ferramentas de BI) usem a mesma receita (cálculo). Não importa quem prepare, o resultado é sempre o mesmo — sem confusão nem inconsistência.
- **Organiza as opções.** O cardápio lista os pratos (métricas) e permite escolher como analisar (dimensões): "por cliente", "por produto", "por cidade".

Historicamente, cada cliente (ferramenta de BI) tinha seu próprio "caderninho de receitas" para criar os pratos — e isso gerava muita inconsistência: cada área calculava "faturamento" de um jeito. A camada semântica centralizada é o **cardápio único e oficial** do restaurante: todos falam a mesma "linguagem de comida" e os resultados são confiáveis.

**Em resumo:** a camada semântica é a ponte entre a complexidade técnica dos dados e a simplicidade e consistência que os usuários de negócio precisam para decidir. Ela garante que todos na empresa estejam "falando a mesma língua" sobre métricas e indicadores.

#### Passo 2 — Governança de dados: confiar, encontrar, rastrear

A **governança de dados** é o conjunto de práticas e ferramentas que organizam, documentam e controlam o uso dos dados, garantindo que sejam confiáveis, bem documentados, fáceis de encontrar e usados de forma consistente.

Ela se apoia em três pilares:

1. **Catálogo de dados:** o inventário da plataforma — mostra tabelas, conjuntos de dados, métricas e responsáveis. Facilita a descoberta e o entendimento dos dados existentes.
   - Pergunta que responde: *"Que dados nós temos? Quem é o dono disso?"*
2. **Linhagem de dados:** descreve o caminho percorrido pelos dados — origem, transformações aplicadas e relatórios que os utilizam. Permite rastrear o fluxo completo da informação.
   - Pergunta que responde: *"De onde veio este número? O que acontece se eu mudar esta tabela?"*
3. **Qualidade dos dados:** garante que os dados estejam corretos através de regras de validação, identificando problemas como valores negativos, duplicidades ou dados inválidos **antes** que afetem os relatórios.
   - Pergunta que responde: *"Posso confiar neste dado hoje?"*

A governança atua como **camada transversal** na arquitetura: documenta, monitora e controla o uso dos dados, transformando-os em um ativo confiável para a empresa. Ferramentas que ajudam a implementar essas práticas: **DataHub, Amundsen, Atlan e Alation**.

Confirmado no curso: a governança é tratada de forma **transversal a todas as camadas** — não é uma governança do DW e outra do Lakehouse.

### Código

Exemplo ilustrativo de definição de métrica na camada semântica — a "receita oficial" escrita uma única vez:

```text
Métrica: Faturamento Total
  Definição: soma do valor_total das vendas concluídas no período
  Fonte: fato_vendas (valor_total)
  Dimensões permitidas: tempo, produto, cliente, cidade

Métrica: Ticket Médio
  Definição: Faturamento Total / Número de Pedidos
  Fonte: fato_vendas
  Dimensões permitidas: tempo, cliente, cidade
```

E de regra de qualidade (pilar 3 da governança) — validação que roda antes do relatório:

```sql
-- Exemplo ilustrativo: nenhum valor de venda pode ser negativo
SELECT COUNT(*) AS registros_invalidos
FROM fato_vendas
WHERE valor_total < 0;
-- Resultado esperado: 0. Se vier maior, o dado não está confiável para o relatório.
```

### Resultado esperado

Você consegue explicar por que duas áreas podem mostrar "faturamentos" diferentes sem camada semântica, e citar os três pilares da governança com a pergunta que cada um responde.

### Erros comuns

- **Cada ferramenta de BI com sua própria fórmula:** é o "caderninho de receitas" — a mesma métrica com resultados diferentes, e ninguém sabe qual está certa.
- **Governança só como documentação esquecida:** catálogo sem linhagem e sem regras de qualidade não impede o relatório errado de sair.
- **Validar qualidade depois do relatório publicado:** a regra de validação existe para pegar o problema antes de afetar a decisão.

### Checklist do Tema 08

- [ ] Sei explicar a camada semântica com a analogia do cardápio
- [ ] Sei o que ela padroniza (métricas) e o que ela expõe (dimensões de análise)
- [ ] Sei os 3 pilares da governança: catálogo, linhagem e qualidade
- [ ] Sei citar ferramentas de governança (DataHub, Amundsen, Atlan, Alation)

---

## Glossário rápido

| Termo | Significado em uma frase |
|---|---|
| **OLTP** | Sistema que registra as operações do dia a dia, com alta concorrência, baixa latência, dados normalizados e transações ACID |
| **OLAP** | Sistema que analisa o histórico com consultas agregadas sobre grandes volumes |
| **ACID** | Atomicidade, Consistência, Isolamento e Durabilidade — garantias de confiabilidade das transações OLTP |
| **Data Warehouse (DW)** | Ambiente analítico orientado por temas, integrado, não volátil e variável no tempo (Bill Inmon) |
| **Tabela de fatos** | Tabela central do modelo dimensional; guarda os indicadores e as chaves das dimensões |
| **Dimensão** | Perspectiva de análise do indicador (tempo, produto, cliente, localização) |
| **Indicador** | Número que se quer medir e agregar (total de vendas, quantidade, lucro, custo) |
| **Modelo estrela** | Dimensões desnormalizadas em tabela única ligadas à fato; menos joins, mais redundância |
| **Modelo snowflake** | Dimensões normalizadas em múltiplas tabelas; menos redundância, mais joins |
| **Hierarquia regular** | Todos os membros percorrem os mesmos níveis até o topo (Cidade → Estado → País) |
| **Hierarquia irregular** | Alguns membros pulam níveis; a estrela resolve com nulos |
| **Modelo pai-filho** | Cada linha é uma relação pai–filho; flexível para qualquer hierarquia, consulta complexa (joins recursivos) |
| **Matriz dimensional** | Cruzamento de fatos × dimensões que mostra dimensões compartilhadas |
| **Atributo degenerado** | Atributo que fica na fato sem virar dimensão (ex.: número do pedido) |
| **Surrogate key** | Chave substituta inteira e sequencial que identifica membros da dimensão no DW |
| **Chave natural** | Identificador original vindo do sistema transacional |
| **ETL** | Extract, Transform, Load — extrai, transforma e carrega os dados no DW |
| **EL** | Extrair e carregar primeiro (no Data Lake), transformar depois |
| **Lookup** | Consulta que troca a chave natural pela surrogate key ao carregar a fato |
| **SCD Type 2** | Nova linha na dimensão a cada mudança de atributo relevante, preservando o histórico |
| **Carga inicial** | Primeira carga do DW, com todo o histórico disponível |
| **Carga incremental** | Cargas seguintes, só com o que é novo ou mudou desde a última |
| **Reprocessamento por período** | Apagar uma janela de tempo da fato e recarregá-la inteira |
| **Data Lake** | Repositório centralizado de dados brutos de todos os tipos, sem estrutura pré-definida |
| **Bronze / RAW** | Camada de entrada do Data Lake: dado bruto, como chegou |
| **Prata / Staged** | Camada de qualidade: limpeza, padronização, formatos eficientes (Parquet/ORC) |
| **Ouro / Curated** | Camada de negócio: dado pronto para dashboards, ciência de dados e DW |
| **Parquet** | Formato colunar binário aberto, otimizado para leitura analítica |
| **Avro** | Formato de serialização binária que guarda dados e esquema (JSON) juntos ou separados |
| **Lakehouse** | Dados no Data Lake acessados como tabelas analíticas, com SQL, governança e versionamento |
| **Catálogo de metadados** | Índice que sabe onde cada dataset está e qual seu esquema (ex.: Hive Metastore, AWS Glue Catalog) |
| **Camada semântica** | Tradução centralizada de tabelas técnicas em métricas de negócio padronizadas |
| **Governança de dados** | Práticas e ferramentas para dados confiáveis, documentados e rastreáveis (catálogo, linhagem, qualidade) |
| **Linhagem de dados** | Caminho do dado: origem, transformações e relatórios que o consomem |

## Template para novos temas

Ao acrescentar um tema novo a este documento, copie a estrutura:

```markdown
## Tema NN · Título

### Objetivo
O que você vai conseguir explicar ou decidir ao final.

### Antes de começar
Conceito anterior que precisa estar claro.

### Passo a passo
#### Passo 1 — ...
Ações ou raciocínio na ordem de execução.

### Código
Exemplos prontos para copiar e adaptar (marcar se forem ilustrativos).

### Resultado esperado
Como confirmar que entendeu ou que ficou coerente.

### Erros comuns
- O que verificar quando algo não funcionar.

### Checklist do Tema NN
- [ ] Item verificável
```
