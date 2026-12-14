# Databricks: Lakehouse, notebooks e consultas com IA generativa (Alura)

> **Objetivo destas anotações:** ser um guia prático de consulta. Quem ler deve conseguir entender os conceitos e executar os passos mesmo sem ter assistido às aulas.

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

| Aula | Tema | Status |
|---|---|---|
| 01 | O Databricks e o mercado de dados | Anotada |
| 02 | Explorando o ambiente | Anotada |
| 03 | Primeira análise de dados | Anotada |
| 04 | SQL no Databricks | Pendente |
| 05 | Organização e boas práticas desde o início | Pendente |

## O projeto do curso

- **Empresa fictícia:** Tecnova Brasil, empresa de tecnologia com cerca de 800 colaboradores.
- **Pessoa responsável:** Mariana Costa, gerente de People Analytics.
- **Problema:** os dados de RH eram tratados manualmente em Excel.
- **Meta:** estruturar esses dados para analisar rotatividade, salários e desempenho.
- **Fonte dos dados:** arquivos locais, CSVs e planilhas de RH.
- **Escopo deste curso:** camada **Bronze** da arquitetura medalhão, ou seja, receber os dados brutos, explorá-los com SQL e extrair os primeiros insights com apoio de IA.

### Arquitetura medalhão, em uma frase por camada

| Camada | O que contém | Neste curso? |
|---|---|---|
| **Bronze** | Dados brutos, do jeito que chegam | Sim, é o foco |
| **Silver** | Dados limpos e padronizados | Próximos cursos da trilha |
| **Gold** | Dados prontos para relatórios e BI | Próximos cursos da trilha |

### Fora do escopo deste curso

- Transformações aprofundadas com PySpark (próximo treinamento da trilha).
- Agendamento de pipelines.
- Pipelines em produção.
- Machine Learning.

---

## Aula 01 · O Databricks e o mercado de dados

### Objetivo

Entender o que é o Databricks, criar a conta gratuita, reconhecer a interface e gerar a primeira consulta SQL com ajuda da IA da plataforma.

### Conceito central: Lakehouse

Antes, três ambientes costumavam trabalhar separados:

- **Data Lake:** recebe dados brutos de sistemas, aplicativos, formulários e planilhas.
- **Data Warehouse:** guarda dados organizados para BI e indicadores.
- **Ambiente de Machine Learning:** onde modelos são treinados.

O **Lakehouse** junta Data Lake e Data Warehouse em um ambiente só e colaborativo. Engenheiros de dados, analistas SQL, cientistas de dados, desenvolvedores e engenheiros de IA trabalham juntos sem montar uma arquitetura complexa do zero.

Os quatro pilares da plataforma são: **engenharia de dados, análise de dados (forte em SQL), Machine Learning e Inteligência Artificial**. É usada por empresas como iFood, Itaú, Magalu e Nubank no Brasil, e Shell, HSBC e Adobe no exterior.

**Por que a Tecnova escolheu o Databricks:**

1. A equipe já conhecia **SQL**.
2. **Notebooks** permitem colaboração no mesmo ambiente.
3. A arquitetura é mais amigável e tem IA nativa (**Databricks Assistant**) para ajudar nas consultas.

### Passo 1 — Criar a conta gratuita (Free Edition)

A Free Edition é gratuita para estudo, sem cartão de crédito. Ela tem limites de volume de dados, consultas, capacidade de cluster e uma cota diária de uso que se renova. É suficiente para o curso.

1. Acesse o site do Databricks e procure por **Databricks Free Edition** (ou clique em *Explorar o produto* / *Experimentar o Databricks*).
2. Clique em **Continuar com o Google** e escolha a **Free Edition** para uso pessoal.
3. Preencha nome e país. Na pesquisa inicial sobre seus objetivos, responda ou clique em **Omitir**.
4. Aguarde alguns segundos até o workspace ser liberado.

**Resultado esperado:** você entra na tela principal do Databricks, com o menu lateral esquerdo visível.

### Passo 2 — Reconhecer a interface

No menu lateral esquerdo, localize:

- **Novo:** cria notebooks, consultas, painéis, pipelines e tarefas de ETL.
- **Workspaces:** organiza projetos e arquivos em pastas.
- **SQL Editor:** editor dedicado a consultas SQL.
- **Seções de IA e Machine Learning:** recursos avançados, fora do foco inicial.

Outros dois pontos importantes:

- **Databricks Assistant:** ícone de lâmpada no canto superior direito. É um chat para tirar dúvidas sobre a plataforma. Atenção: ele consome a cota diária da Free Edition.
- Na edição de aprendizado podem aparecer vídeos curtos e a seção *Comece a aprender* no canto inferior direito.

### Passo 3 — Entender o que é um cluster

O **cluster** é o conjunto de computadores na nuvem que executa seu código. Analogia da aula:

- O **notebook** é o **volante**: onde você escreve código, formata dados e cria gráficos.
- O **cluster** é o **motor**: sem ele, girar o volante não leva a lugar nenhum.

Como ele é formado:

- **Nó driver:** coordena as tarefas.
- **Nós workers:** executam o processamento em paralelo.

Vantagens: escala conforme a demanda, não para se um único nó falhar e executa operações ao mesmo tempo, o que ajuda com grandes volumes.

Tipos que você vai ouvir falar:

| Tipo | Para que serve |
|---|---|
| All-Purpose Cluster | Uso geral, interativo |
| Job Cluster | Executar tarefas agendadas |
| SQL Warehouse | Consultas SQL e BI |
| **Serverless** | A própria Databricks gerencia a infraestrutura e cobra pelo uso |

Na **Free Edition**, a conexão padrão (perto do botão *Run All*, no canto superior direito do notebook) é **Serverless**. Ou seja: você não precisa configurar cluster para começar.

Exemplo de configuração de cluster em conta paga (apenas para reconhecer o formato):

```json
{
  "cluster_name": "Cluster de Processamento",
  "spark_version": "7.3.x-scala2.12",
  "node_type_id": "i3.xlarge",
  "num_workers": 4,
  "autoscale": {
    "min_workers": 2,
    "max_workers": 8
  }
}
```

### Passo 4 — Gerar a primeira consulta SQL com IA (Vibe Coding)

1. No menu, clique em **New** e selecione **Notebook**.
2. Na célula criada, troque a linguagem de **Python** para **SQL** no seletor à direita da célula.
3. Pressione **`Ctrl + I`** para abrir a caixa de instrução da IA dentro da célula.
4. Cole o prompt abaixo e clique em **Generate** (ou pressione `Enter`):

   ```text
   Gere uma query SQL que conte quantos funcionários temos por departamento, ordenado do maior para o menor
   ```

5. Avalie o código gerado. Clique em **Ask** para rejeitar/revisar ou aceite com `Enter` para inserir na célula.
6. Execute a célula pelo botão no canto superior esquerdo dela. A primeira execução demora mais, porque o ambiente está iniciando.

**Resultado esperado:** a IA gera algo parecido com isto:

```sql
SELECT departamento, COUNT(*) AS quantidade_funcionarios
FROM funcionarios
GROUP BY departamento
ORDER BY quantidade_funcionarios DESC;
```

Se a execução der erro de tabela inexistente, **está tudo bem nesta etapa**: a tabela ainda não foi carregada. O objetivo é aprender o fluxo e validar a lógica da consulta.

### Passo 5 — Escrever prompts que funcionam

A qualidade da resposta depende da qualidade do pedido, mesmo na IA do próprio Databricks.

- ❌ Prompt fraco: `"Faça uma query aí."` ou `"Está dando erro."`
- ✅ Prompt direcionado: `"Crie uma query SQL que conte o número de desligamentos por mês em 2024, usando a tabela empregados, que tem a coluna data_de_desligamento."`

Para diagnosticar um erro, informe sempre três coisas: **a mensagem de erro completa, o contexto da consulta e as colunas da tabela**. Exemplo: `"Esta query retorna o erro X. A tabela tem as colunas A, B e C. O que pode ser?"`

### Erros comuns da Aula 01

- **A IA inventou o nome da tabela** (ex.: `empregados`, `funcionarios`): ela não conhece sua base. Troque pelo nome real quando os dados existirem.
- **Cota diária esgotada:** a Free Edition limita o uso por dia, inclusive do Assistant. Se travar, espere a renovação.
- **Primeira execução lenta:** é normal, o ambiente serverless está iniciando.

### Checklist da Aula 01

- [ ] Conta Free Edition criada e acessível
- [ ] Sei onde ficam Novo, Workspaces e SQL Editor
- [ ] Sei explicar Lakehouse e cluster com minhas palavras
- [ ] Gerei uma consulta SQL com `Ctrl + I` e entendi a lógica dela

---

## Aula 02 · Explorando o ambiente

### Objetivo

Organizar o Workspace do projeto, criar o primeiro notebook, alternar entre SQL e Python e salvar uma consulta no SQL Editor.

### Passo 1 — Criar a estrutura de pastas do projeto

Organizar antes de começar evita dezenas de arquivos tipo `teste_final_v3`, facilita encontrar tudo depois e conta a história do fluxo de dados.

1. No menu lateral, abra **Workspaces** e acesse **Início**. O notebook de exemplo inicial pode ser ignorado.
2. Clique com o botão direito em **Início** > **Criar** > **Pasta** e crie a pasta principal: `Projeto Tecnova RH` (ou, no padrão técnico, `projeto_tecnova_rh`).
3. Dentro dela, crie as subpastas conforme a necessidade:

   | Pasta | Para quê |
   |---|---|
   | `01_exploracao` | Notebooks de exploração e tratamento inicial |
   | `02_queries` | Consultas SQL reutilizáveis |
   | `03_dashboards` | Painéis, quando houver |
   | `_arquivos_originais` | Arquivos brutos de entrada, como CSVs |

Não é obrigatório usar todas em todo projeto. O importante é separar arquivos originais, exploração e consultas reutilizáveis.

**Resultado esperado:** a árvore de pastas do projeto aparece no Workspace.

### Passo 2 — Criar e testar o primeiro notebook

1. Dentro da pasta `01_exploracao`, clique com o botão direito > **Criar** > **Notebook**.
2. Observe a célula: botão **Play** (executar), área de código, seletor de linguagem, excluir célula e o recurso de IA (`Ctrl + I`).
3. Mude a linguagem da célula para **SQL** e execute com **`Shift + Enter`** ou pelo botão Play:

   ```sql
   SELECT 'Olá, Tecnova' AS mensagem;
   ```

**Resultado esperado:** logo abaixo da célula aparece uma tabela com a coluna `mensagem` e o valor `Olá, Tecnova`.

### Passo 3 — Alternar linguagens no mesmo notebook

Um notebook do Databricks mistura **Python** e **SQL** em células diferentes. Há duas formas de trocar:

- Pelo **seletor de linguagem** da célula (ao escolher SQL, o Databricks adiciona `%sql` automaticamente no topo).
- Pelos **comandos mágicos** no início da célula: `%sql` ou `%python`.

```sql
%sql
SELECT 'Olá, Tecnova' AS mensagem;
```

### Passo 4 — Conhecer o SQL Editor e salvar uma consulta

Além do notebook, existe o **SQL Editor**, dentro da seção de SQL Warehouse. Quando usar cada um:

| Critério | Notebook | SQL Editor |
|---|---|---|
| Linguagens | SQL e Python juntos | Só SQL |
| Anotações em Markdown | Sim | Não |
| Estrutura | Várias células | Uma query por vez |
| Salvar e reutilizar | Mais limitado | Fácil de salvar e localizar |
| Melhor para | Exploração e documentação | Consultas pontuais, views e BI |

Para criar e salvar uma consulta:

1. No menu lateral, abra **SQL Editor** e clique em **Create New SQL Query**. Se o painel de IA abrir, feche no `X` se preferir.
2. Cole a consulta abaixo e selecione todo o conteúdo:

   ```sql
   SELECT current_date() AS data_hoje, 'Tecnova' AS empresa, 'Mariana Costa' AS solicitante;
   ```

3. Clique em **Run Selected** ou **Run All**. Se perguntar onde executar, escolha **Start, Attach and Run**. A primeira execução demora mais.
4. Clique em **Save** (canto superior direito), escolha a pasta `02_queries` do projeto e clique em **Move**.
5. Para renomear, abra a consulta pelo Workspace, edite o nome na aba superior, pressione `Enter` e clique em **Save** de novo.

**Resultado esperado:** a consulta roda mostrando a data de hoje, a empresa e a solicitante, e fica salva na pasta de consultas.

### Passo 5 — Usar a IA para explorar o catálogo

O **catálogo** é o espaço onde os dados entram no Databricks. Dentro de um notebook, pressione `Ctrl + I` e peça, por exemplo:

```text
gere uma query que liste todas as tabelas disponíveis no catálogo workspace
```

A IA pode sugerir algo como `SHOW TABLES IN workspace`, executado via `spark.sql(query)` e `display(...)`. Como ainda não há tabelas carregadas, o resultado tende a vir vazio ou com erro. Isso é esperado nesta etapa.

Também dá para pedir explicações, como `"Como eu faço para criar uma tabela do zero usando SQL?"`, e receber uma sugestão do tipo `CREATE TABLE workspace.nova_tabela (...)`.

> **Cuidado prático:** a IA responde com conhecimento genérico. Ela não conhece as regras do projeto, as mensagens da Mariana nem os dados reais enquanto eles não forem carregados. Sem contexto, a resposta também será genérica.

### Erros comuns da Aula 02

- **Resultado vazio ao listar tabelas:** ainda não há dados no catálogo. Não é erro seu.
- **Consulta salva no lugar errado:** confira a pasta de destino ao clicar em **Save**; o padrão pode não ser a pasta do projeto.
- **Misturar linguagens sem avisar:** código SQL em célula Python (sem `%sql`) gera erro de sintaxe.

### Checklist da Aula 02

- [ ] Pasta do projeto criada com as subpastas
- [ ] Notebook criado dentro de `01_exploracao`
- [ ] Executei um `SELECT` simples e vi o resultado
- [ ] Sei alternar entre SQL e Python com `%sql` / `%python`
- [ ] Salvei uma consulta no SQL Editor dentro de `02_queries`

---

## Aula 03 · Primeira análise de dados

> **Roteiro da aula:** 1) Importando dados brutos (vídeo) · 2) Importação de dados para análise de tendências musicais · 3) Explorando dados com SQL e IA (vídeo) · 4) Identificando padrões de atraso na Hermex Log · 5) Visualizações nativas do Databricks (vídeo) · 6) Análise de vendas no UseDev · 7) Primeiros insights e interpretação (vídeo) · 8) Faça como eu fiz: CSV no Databricks · 9) Para saber mais: detecção automática de tipos de dados · 10) O que aprendemos?

### Vídeo 1 — Importando dados brutos

#### Objetivo

Enviar o CSV de RH da Tecnova para o Databricks, criar a tabela `funcionarios` na camada Bronze e confirmar com SQL que os dados realmente entraram.

#### Antes de começar

- Conta Databricks Free Edition acessível (Aula 01).
- Arquivo `funcionários-tecnova.csv` baixado dos materiais do curso. Ele traz os dados de **500 colaboradores** exportados do sistema de RH pela Mariana.
- Conhecimento básico de SQL. O curso não é de SQL nem de Python; ele usa os dois como ferramenta.

#### Passo a passo

1. No Databricks, abra o menu lateral esquerdo e clique em **Catalog**. É lá que fica a estrutura de dados e tabelas.
2. No canto superior direito, abra **Create** e clique em **Add Data**.
3. Na página que abrir, escolha a primeira opção: **Create or Modify Table** (criar ou modificar tabela a partir de arquivo).
4. Clique em **Browse**, navegue até onde você salvou o arquivo e selecione `funcionários-tecnova.csv`. Se aparecer outro arquivo na lista, ignore e selecione esse. O processamento pode levar alguns instantes.
5. Defina o destino da tabela:
   - **Catálogo:** `workspace`
   - **Schema:** `default`
   - **Nome da tabela:** `funcionarios` — sem o sufixo `_tecnova`, para as consultas seguintes ficarem mais simples.
   - Escolha **criar uma nova tabela** (não assinar/subscribe uma tabela existente).
6. Confira a **prévia** que o Databricks mostra do CSV, com colunas como ID do empregado e nome completo. O botão de atributos avançados mostra detalhes como caminho do arquivo e tipo.
7. Clique em **Create table**, no canto inferior direito. Pode demorar um pouco.

#### Validando a importação

Criar a tabela não basta: é preciso provar que os dados entraram. No notebook criado na Aula 02, em uma célula SQL, execute a contagem:

```sql
SELECT COUNT(*) AS total_funcionarios
FROM workspace.default.funcionarios;
```

**Resultado esperado:** `total_funcionarios = 500`. Se o número bater com o total de colaboradores do arquivo, a importação deu certo.

Depois, olhe uma amostra para conhecer as colunas:

```sql
SELECT *
FROM workspace.default.funcionarios
LIMIT 5;
```

**Resultado esperado:** as 5 primeiras linhas, com colunas como ID da pessoa funcionária, nome completo e gênero. O `LIMIT 5` evita trazer a tabela inteira só para espiar a estrutura.

> **Lendo o nome completo da tabela:** `workspace.default.funcionarios` segue o padrão `catálogo.schema.tabela`. É esse endereço que você vai usar nas consultas das próximas aulas.

#### Erros comuns

- **Contagem diferente de 500:** confira se selecionou o arquivo certo no upload e se a tabela foi criada como nova, não sobrescrita ou assinada.
- **Tabela não encontrada na consulta:** verifique o endereço completo `workspace.default.funcionarios` e se a célula está em modo SQL (`%sql` ou seletor de linguagem).
- **Prévia com colunas estranhas:** volte e confira o arquivo antes de clicar em **Create table**; corrigir depois dá mais trabalho.

#### Checklist do vídeo 1

- [ ] Arquivo `funcionários-tecnova.csv` baixado
- [ ] Tabela `workspace.default.funcionarios` criada pelo **Add Data**
- [ ] Contagem retornou 500 registros
- [ ] Amostra com `LIMIT 5` executada e colunas reconhecidas

### Exercício 2 — Importação de dados para análise de tendências musicais

Cenário: uma empresa de streaming de música precisa importar um CSV com o histórico de audições para identificar tendências. A pergunta é quais etapas são necessárias para importar o arquivo e criar a tabela no Databricks.

Pense no fluxo que você acabou de fazer no vídeo 1: não basta subir o arquivo, é preciso **criar a tabela a partir dele e conferir uma amostra** dos dados.

<details>
<summary>Gabarito comentado (abra só depois de responder)</summary>

A alternativa correta é a que combina as três etapas: **upload do CSV → criação da tabela no Databricks a partir do arquivo → conferência de uma amostra**. Só fazer upload sem criar tabela não deixa os dados consultáveis; criar tabela vazia e inserir na mão ignora o arquivo; e ferramenta externa sem upload não coloca os dados no Lakehouse.

</details>

### Vídeo 3 — Explorando dados com SQL e IA

#### Objetivo

Fazer as primeiras explorações da tabela `funcionarios`: quantos registros existem, qual é a estrutura da tabela e quais departamentos ela contém.

#### Passo a passo

1. No Databricks, abra **Workspace**, entre na pasta do projeto Tecnova RH e crie um notebook chamado `02 Exploração Inicial` (botão direito na pasta > **Create** > **Notebook**). Alternativa: usar o **SQL Editor** do menu lateral.
2. Em células SQL, execute as três consultas abaixo, uma de cada vez, com `Shift + Enter`.

**Consulta 1 — quantos funcionários existem:**

```sql
SELECT COUNT(*) AS total_funcionarios
FROM workspace.default.funcionarios;
```

Resultado esperado: **500**.

**Consulta 2 — qual é a estrutura da tabela:**

```sql
DESCRIBE TABLE workspace.default.funcionarios;
```

Resultado esperado: a lista de colunas com seus tipos. Na aula aparecem, entre outras: nome do funcionário (`STRING`), departamento (`STRING`), idade (inteiro), salário (`DOUBLE`) e data de ingresso (`DATE`). Rodar o `DESCRIBE` antes de escrever consultas evita erro de nome de coluna.

**Consulta 3 — quais departamentos existem, sem repetir:**

```sql
SELECT DISTINCT departamento
FROM workspace.default.funcionarios;
```

Resultado esperado: **8 departamentos** distintos. O `DISTINCT` elimina as repetições, então cada departamento aparece uma única vez, mesmo tendo dezenas de funcionários.

### Exercício 4 — Identificando padrões de atraso na Hermex Log

Cenário de logística: a tabela `entregas_hermex` tem as colunas `transportadora`, `data_entrega_prevista`, `data_entrega_real` e `status_entrega`. O pedido é a consulta que identifica a transportadora com mais atrasos.

A chave do raciocínio: atraso é **entrega real depois da prevista**, então é preciso filtrar comparando as duas datas, agrupar por transportadora e ordenar da maior contagem para a menor.

<details>
<summary>Gabarito comentado (abra só depois de responder)</summary>

A alternativa correta é a que conta apenas os registros em que `data_entrega_real > data_entrega_prevista`, agrupa por transportadora e ordena do maior para o menor. Em SQL, seria algo como:

```sql
SELECT transportadora, COUNT(*) AS total_atrasos
FROM entregas_hermex
WHERE data_entrega_real > data_entrega_prevista
GROUP BY transportadora
ORDER BY total_atrasos DESC;
```

Contar todas as entregas ou só as concluídas não mede atraso; somar os dias de diferença mede gravidade total, não quantidade de atrasos.

</details>

### Vídeo 5 — Visualizações nativas do Databricks

#### Objetivo

Transformar uma consulta SQL em gráfico de barras dentro do próprio notebook, sem ferramenta externa de BI.

#### Passo a passo

1. Abra um notebook em modo SQL (na aula, `02 Visualização de dados`).
2. Acione a IA pelo ícone de estrela roxa e peça em linguagem natural a média salarial por departamento. Confira e ajuste a consulta gerada:

   ```sql
   SELECT departamento, AVG(salario) AS salario_medio
   FROM workspace.default.funcionarios
   GROUP BY departamento;
   ```

3. Execute a célula. Abaixo do resultado, clique em **Visualization**.
4. Escolha **Bar Chart** (gráfico de barras) e configure:
   - Eixo X: `departamento`
   - Eixo Y: `salario_medio`
   - **Aggregate:** `Average`
5. Clique em **Apply**.

**Resultado esperado:** um gráfico de barras comparando o salário médio dos departamentos. Na aula, **Operações** aparece com o maior salário médio.

> O `AVG` calcula a média e o `GROUP BY departamento` faz esse cálculo separadamente para cada departamento. Sem o `GROUP BY`, você teria uma única média geral da empresa.

### Exercício 6 — Análise de vendas no UseDev

Cenário: a loja de tecnologia UseDev tem a tabela `produtos_usedev` com `id_produto`, `nome_produto`, `categoria`, `preco`, `data_venda` e `quantidade_vendida`. O pedido é mostrar os **três produtos mais vendidos em 2024**.

A chave do raciocínio: "mais vendidos" é **soma da quantidade vendida** por produto, com filtro do ano de 2024, ordenação decrescente e limite de 3 linhas.

<details>
<summary>Gabarito comentado (abra só depois de responder)</summary>

A alternativa correta é a que soma `quantidade_vendida` por produto em 2024, ordena pela soma e limita a 3. Em SQL:

```sql
SELECT nome_produto, SUM(quantidade_vendida) AS total_vendido
FROM produtos_usedev
WHERE YEAR(data_venda) = 2024
GROUP BY nome_produto
ORDER BY total_vendido DESC
LIMIT 3;
```

Contar vendas (`COUNT`) mede número de pedidos, não unidades vendidas; sem o filtro de ano, entram vendas de outros anos; ordenar por data só mostra as vendas mais recentes.

</details>

### Vídeo 7 — Primeiros insights e interpretação

#### Objetivo

Calcular o **turnover** (rotatividade) de cada departamento: que percentual dos funcionários daquele departamento já foi desligado.

#### A consulta

Peça à IA (ícone de estrela roxa / AI Assistant) a taxa de turnover por departamento, confira a lógica e execute:

```sql
SELECT
  departamento,
  COUNT(*) AS total_funcionarios,
  COUNT(CASE WHEN data_demissao IS NOT NULL THEN 1 END) AS total_demissoes,
  (COUNT(CASE WHEN data_demissao IS NOT NULL THEN 1 END) * 100.0) / COUNT(*) AS taxa_turnover
FROM workspace.default.funcionarios
GROUP BY departamento
ORDER BY taxa_turnover DESC;
```

Lendo a consulta por partes:

- `COUNT(*)` conta todos os funcionários do departamento.
- `COUNT(CASE WHEN data_demissao IS NOT NULL THEN 1 END)` conta só quem tem data de demissão preenchida, ou seja, quem saiu.
- A divisão, multiplicada por `100.0`, transforma a proporção em percentual. O `.0` força divisão decimal; sem ele, alguns bancos retornariam número inteiro.
- `ORDER BY taxa_turnover DESC` coloca o pior departamento no topo, que é onde a atenção deve ir primeiro.

**Resultado esperado na aula, do maior para o menor turnover:** Operações 28,57% · Jurídico 20,00% · RH 14,29% · Marketing 12,50% · Financeiro 11,11% · Produto 10,53% · Vendas 9,09% · Engenharia 6,67%.

**Interpretação:** Operações concentra a maior rotatividade e Engenharia, a menor. É esse tipo de leitura, e não a consulta em si, que interessa para a Mariana decidir onde agir.

> **Atenção a um erro comum ao usar o botão Fix da IA:** se a IA "corrigir" a consulta trocando o total de funcionários por `COUNT(DISTINCT departamento)`, **não aceite**. Como a consulta já agrupa por departamento, dentro de cada grupo só existe um departamento distinto, então esse total viraria sempre 1 e a taxa explodiria para valores acima de 100%. O total correto de funcionários é `COUNT(*)`, e é com ele que os percentuais acima fecham. Lição da aula: a IA ajuda a corrigir sintaxe, mas quem valida a lógica é você.

### Tarefa 8 — Faça como eu fiz: CSV no Databricks

Prática guiada para repetir sozinho o fluxo do vídeo 1:

1. Acesse o Databricks e abra **Catalog**.
2. Clique em **Create** > **Add Data** > **Create or Modify Table**.
3. Clique em **Browse** e selecione o arquivo CSV disponível.
4. Escolha o destino (catálogo e schema) e defina o nome da tabela.
5. Confira a prévia e clique em **Create table**.
6. Volte ao **Catalog** e confirme que a tabela foi criada.

### Tarefa 9 — Para saber mais: detecção automática de tipos de dados

Ao importar um CSV, o Databricks lê uma amostra das linhas e **infere o tipo de cada coluna**: `STRING` (texto), `INTEGER` (inteiro), `DOUBLE` (decimal), `DATE` e `TIMESTAMP` (data e data com hora).

Onde a inferência tropeça:

- **Valores mistos ou inconsistentes** na mesma coluna podem gerar um tipo errado.
- **Datas fora do padrão** podem não ser reconhecidas: `31/12/2023` tende a virar texto, enquanto `2023-12-31` é detectado como data.

Por isso, a recomendação é sempre revisar os tipos sugeridos na prévia da importação e corrigir manualmente quando necessário. Tipos corretos deixam as consultas mais rápidas e precisas, evitam erro em cálculo e filtro, facilitam a conexão com ferramentas de BI e mantêm o Lakehouse organizado.

### O que a Aula 03 ensinou

- Subir um CSV e criar uma tabela a partir dele, conferindo prévia, delimitador e tipos detectados.
- Validar a carga com `COUNT(*)` e inspecionar a estrutura com `DESCRIBE TABLE`.
- Usar `SELECT DISTINCT` para listar valores únicos.
- Agregar com `AVG`, `SUM` e `GROUP BY`, ordenar com `ORDER BY` e limitar com `LIMIT`.
- Criar visualização nativa a partir do resultado de uma consulta.
- Calcular turnover por departamento e interpretar o ranking.
- Usar a IA para gerar e corrigir SQL, validando a lógica antes de aceitar.

### Checklist da Aula 03

- [ ] Tabela `funcionarios` criada e validada com 500 registros
- [ ] `DESCRIBE TABLE` executado e tipos das colunas reconhecidos
- [ ] Departamentos listados com `DISTINCT` (8 no total)
- [ ] Gráfico de barras de salário médio por departamento criado
- [ ] Turnover por departamento calculado e interpretado
- [ ] Exercícios 2, 4 e 6 respondidos por conta própria

---

## Glossário rápido

| Termo | Significado |
|---|---|
| **Lakehouse** | Arquitetura que une Data Lake e Data Warehouse |
| **Data Lake** | Repositório de dados brutos, em vários formatos |
| **Data Warehouse** | Repositório de dados organizados para BI |
| **Cluster** | Conjunto de computadores que executa o código |
| **Serverless** | Cluster gerenciado pela própria Databricks, sem configuração manual |
| **Notebook** | Caderno interativo com células de código e texto |
| **Workspace** | Espaço de organização de pastas, notebooks e arquivos |
| **SQL Warehouse** | Recurso de processamento voltado a consultas SQL |
| **Catálogo** | Espaço onde tabelas e dados ficam registrados |
| **Schema** | Agrupamento de tabelas dentro do catálogo; endereço completo: `catálogo.schema.tabela` |
| **ETL** | Extrair, transformar e carregar dados |
| **Arquitetura medalhão** | Organização em Bronze, Silver e Gold |
| **People Analytics** | Análise de dados de RH para decisões estratégicas |
| **Vibe Coding** | Programar com apoio de IA a partir de linguagem natural |
| **Turnover** | Rotatividade: percentual de funcionários desligados em relação ao total |
| **DISTINCT** | Remove linhas repetidas do resultado da consulta |
| **DESCRIBE TABLE** | Mostra as colunas de uma tabela e o tipo de cada uma |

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
