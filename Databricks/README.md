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
| 04 | SQL no Databricks | Anotada |
| 05 | Organização e boas práticas desde o início | Anotada |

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

## Aula 04 · SQL no Databricks

> **Roteiro da aula:** 1) SQL no contexto do Databricks (vídeo) · 2) Adoção de animais por nível de urgência no ADOPET · 3) Consultas com IA como par de programação (vídeo) · 4) Análise de tendências de visualização na Screen Match · 5) Filtros, agregações e joins (vídeo) · 6) Gerenciamento de inventário na loja Meu Pequeno Grimório · 7) Criação e consulta de tabelas simples (vídeo) · 8) Gerenciando custos de serviços no Petpark · 9) Faça como eu fiz: SQL no Databricks · 10) Para saber mais: uso de joins em SQL · 11) O que aprendemos?

> **Tabelas usadas nesta aula:** além de `workspace.default.funcionarios`, os exemplos assumem que já existem no catálogo as tabelas `animais`, `adocoes` e `demissoes`. Se alguma não existir no seu ambiente, confira o **Catalog** antes de rodar as consultas.

### Vídeo 1 — SQL no contexto do Databricks

#### Objetivo

Entender o que muda quando o SQL roda no Databricks e executar uma consulta completa no notebook.

O SQL do Databricks se chama **Spark SQL**. A linguagem é a mesma que você já conhece, a diferença está na execução: em vez de um único servidor, a consulta é distribuída e processada em paralelo pelo cluster, o que permite trabalhar com volumes bem maiores.

#### Passo a passo

1. Abra o notebook e confirme a conexão/warehouse no canto superior direito.
2. Crie uma célula nova com o ícone `+` e deixe a linguagem em SQL.
3. Escreva a consulta e execute com `Shift + Enter`.
4. Confira a tabela de resultado e o gráfico gerado a partir dela.
5. Salve o notebook com `Ctrl + S`.

```sql
SELECT departamento, AVG(salario) AS salario_medio
FROM workspace.default.funcionarios
GROUP BY departamento
ORDER BY salario_medio DESC;
```

**Resultado esperado:** salário médio por departamento, do maior para o menor, com **Operações** no topo. Repare que aqui entra o `ORDER BY salario_medio DESC`: ordenar pelo apelido da coluna calculada deixa o ranking pronto para leitura.

### Exercício 2 — Adoção de animais por nível de urgência no ADOPET

Cenário: a ONG ADOPET tem as tabelas `animais` (`id_animal`, `nome_animal`, `especie`, `raca`, `idade`, `nivel_urgencia`), `adocoes` (`id_adocao`, `id_animal`, `id_adotante`, `data_adocao`) e `adotantes` (`id_adotante`, `nome_adotante`, `cidade`). O pedido é contar as adoções por `nivel_urgencia`, ordenando do mais urgente para o menos urgente.

A chave do raciocínio: a urgência está em `animais` e a adoção está em `adocoes`, então é preciso **juntar as duas tabelas** antes de agrupar. E urgência não ordena alfabeticamente na ordem certa, por isso a ordenação usa `CASE`.

<details>
<summary>Gabarito comentado (abra só depois de responder)</summary>

A alternativa correta junta `animais` com `adocoes`, agrupa por `nivel_urgencia` e ordena com `CASE` na sequência alta, média, baixa. Em SQL:

```sql
SELECT a.nivel_urgencia, COUNT(*) AS total_adocoes
FROM workspace.default.animais a
INNER JOIN workspace.default.adocoes d
  ON a.id_animal = d.id_animal
GROUP BY a.nivel_urgencia
ORDER BY CASE a.nivel_urgencia
  WHEN 'alta' THEN 1
  WHEN 'média' THEN 2
  WHEN 'baixa' THEN 3
  ELSE 4
END;
```

Antes de rodar, confira os valores reais da coluna com `SELECT DISTINCT nivel_urgencia FROM workspace.default.animais;`, porque acento ou maiúscula diferente faz o `CASE` cair no `ELSE`. Contar só `animais` mede animais cadastrados, não adoções; agrupar por cidade ou espécie responde outra pergunta.

</details>

### Vídeo 3 — Consultas com IA como par de programação

#### Objetivo

Usar a IA para gerar uma consulta com join e cálculo de datas, conferindo o resultado antes de confiar nele.

#### Passo a passo

1. Abra o notebook `03 Consultas com IA` e acione o **AI Assistant** pelo ícone de estrela roxa.
2. Peça em linguagem natural o tempo médio entre o cadastro do animal e a adoção, por espécie.
3. Confira tabelas, colunas e a lógica da consulta gerada. Só então execute.

```sql
SELECT
    a.especie,
    AVG(DATEDIFF(d.data_adocao, a.data_cadastro)) AS tempo_medio_adocao_dias
FROM workspace.default.animais a
INNER JOIN workspace.default.adocoes d
    ON a.id_animal = d.id_animal
GROUP BY a.especie
ORDER BY tempo_medio_adocao_dias DESC;
```

Lendo a consulta:

- `DATEDIFF(data_final, data_inicial)` retorna a diferença em **dias**. A ordem importa: invertida, o resultado fica negativo.
- O `INNER JOIN` liga cada adoção ao seu animal por `id_animal`. Animal sem adoção fica fora, o que é correto aqui, porque ele ainda não tem tempo até a adoção.
- `AVG` tira a média dos dias por espécie.

**Resultado esperado:** `cachorro` no topo, como a espécie que mais demora para ser adotada.

> **Confira a coluna `data_cadastro`:** ela aparece nesta consulta, mas não estava na lista de colunas do exercício anterior. Antes de executar, rode `DESCRIBE TABLE workspace.default.animais;` e confirme o nome exato. É exatamente esse tipo de detalhe que a IA pode inventar.

### Exercício 4 — Análise de tendências de visualização na Screen Match

Cenário: o streaming Screen Match tem a tabela `assistidos` com `id_assistido`, `titulo`, `genero`, `data_assistido` e `tempo_assistido_minutos`. O pedido é mostrar os **3 gêneros mais assistidos considerando o tempo total**.

A chave do raciocínio: "mais assistido em tempo" é **soma dos minutos**, não quantidade de registros.

<details>
<summary>Gabarito comentado (abra só depois de responder)</summary>

```sql
SELECT genero, SUM(tempo_assistido_minutos) AS tempo_total_minutos
FROM assistidos
GROUP BY genero
ORDER BY tempo_total_minutos DESC
LIMIT 3;
```

Contar registros mede quantas vezes algo foi assistido, o que favorece conteúdos curtos; somar por título responde quais títulos, não quais gêneros.

</details>

### Vídeo 5 — Filtros, agregações e joins

#### Objetivo

Combinar as três operações mais usadas no dia a dia: filtrar por período, agregar por grupo e juntar tabelas.

No notebook `03 Filtros, agregações e joins`, em modo SQL:

**Consulta 1 — admissões em um período, com `BETWEEN`:**

```sql
SELECT COUNT(*) AS total_admissoes
FROM workspace.default.funcionarios
WHERE data_ingresso BETWEEN '2020-01-01' AND '2023-12-31';
```

Resultado esperado: **315 admissões** entre 2020 e 2023. O `BETWEEN` inclui as duas datas das pontas.

**Consulta 2 — média salarial por departamento:**

```sql
SELECT departamento, AVG(salario) AS salario_medio
FROM workspace.default.funcionarios
GROUP BY departamento
ORDER BY salario_medio DESC;
```

Resultado esperado: **Operações** com a maior média salarial.

**Consulta 3 — demissões por departamento, com join:**

```sql
SELECT f.departamento, COUNT(*) AS total_demissoes
FROM workspace.default.funcionarios f
INNER JOIN workspace.default.demissoes d
    ON f.id_funcionario = d.id_funcionario
WHERE d.data_demissao BETWEEN '2020-01-01' AND '2023-12-31'
GROUP BY f.departamento
ORDER BY total_demissoes DESC;
```

Resultado esperado: **Operações** também no topo das demissões no período, com 15. Os apelidos `f` e `d` identificam de qual tabela vem cada coluna, o que é obrigatório quando as duas tabelas têm colunas com o mesmo nome.

> Antes de qualquer join, confirme com `DESCRIBE` e uma amostra (`LIMIT 5`) se a chave de ligação existe nas duas tabelas e tem o mesmo tipo. Join com chave errada não dá erro, só entrega número errado.

### Exercício 6 — Gerenciamento de inventário na loja Meu Pequeno Grimório

Cenário: a livraria tem a tabela `produtos` com `id_produto`, `nome_produto`, `categoria`, `preco`, `estoque_atual` e `estoque_minimo`. O pedido é listar nome, categoria e estoque atual dos produtos **abaixo do estoque mínimo**.

<details>
<summary>Gabarito comentado (abra só depois de responder)</summary>

```sql
SELECT nome_produto, categoria, estoque_atual
FROM produtos
WHERE estoque_atual < estoque_minimo;
```

O filtro compara duas colunas da mesma linha, sem valor fixo. Trocar o sinal lista justamente os produtos saudáveis, o contrário do pedido.

</details>

### Vídeo 7 — Criação e consulta de tabelas simples

#### Objetivo

Salvar o resultado de uma consulta como **tabela permanente**, para reutilizar nas próximas análises sem recalcular tudo.

```sql
CREATE OR REPLACE TABLE workspace.default.salario_medio_departamento AS
SELECT departamento, AVG(salario) AS salario_medio
FROM workspace.default.funcionarios
GROUP BY departamento;
```

Como funciona:

- O `SELECT` calcula o resultado normalmente.
- O `CREATE OR REPLACE TABLE ... AS` grava esse resultado como a tabela `salario_medio_departamento` em `workspace.default`.
- Se a tabela já existir, o `OR REPLACE` substitui o conteúdo. Sem ele, rodar de novo daria erro de tabela existente.
- Depois de executar, a nova tabela aparece no **Catalog** e pode ser consultada como qualquer outra: `SELECT * FROM workspace.default.salario_medio_departamento;`

**Resultado esperado:** tabela criada, com Operações liderando o salário médio.

> **Cuidado com o `OR REPLACE`:** ele apaga e recria a tabela. Em ambiente de trabalho, confirme que ninguém depende da versão atual antes de substituir.

### Exercício 8 — Gerenciando custos de serviços no Petpark

Cenário: o pet shop Petpark tem a tabela `servicos_petpark` com `id_servico`, `tipo_servico`, `data_servico`, `preco_servico` e `id_pet`. O pedido é o **custo total por tipo de serviço**, do maior para o menor.

<details>
<summary>Gabarito comentado (abra só depois de responder)</summary>

```sql
SELECT tipo_servico, SUM(preco_servico) AS custo_total
FROM servicos_petpark
GROUP BY tipo_servico
ORDER BY custo_total DESC;
```

Contar serviços mede volume, não custo; agrupar por `id_pet` responde quanto cada pet gastou, não quanto cada serviço fatura.

</details>

### Tarefa 9 — Faça como eu fiz: SQL no Databricks

Prática guiada para repetir o fluxo completo da aula:

1. Crie um notebook e confirme a conexão/warehouse.
2. Escreva uma consulta simples e execute.
3. Gere uma consulta mais complexa com o **AI Assistant** e confira tabelas, colunas e lógica antes de executar.
4. Se der erro, use o **Fix** da IA e compare o antes e o depois, como na lição do turnover.
5. Abra **Visualization** e escolha um gráfico adequado ao resultado.
6. Salve o resultado como tabela permanente com `CREATE OR REPLACE TABLE ... AS SELECT ...`.
7. Confira a nova tabela no **Catalog**.

### Tarefa 10 — Para saber mais: uso de joins em SQL

| Tipo de join | O que mantém |
|---|---|
| `INNER JOIN` | Só as linhas que têm correspondência nas duas tabelas |
| `LEFT JOIN` | Todas as linhas da tabela da esquerda; onde não há correspondência, as colunas da direita vêm `NULL` |
| `RIGHT JOIN` | O espelho do anterior: todas as linhas da tabela da direita |
| `FULL OUTER JOIN` | Todas as linhas dos dois lados, com `NULL` onde não há par |

Regras práticas:

- A ligação vai no `ON`, comparando as chaves: `ON f.id_funcionario = d.id_funcionario`.
- Use apelidos (`f`, `d`) e prefixe as colunas quando houver nomes repetidos.
- Depois do join, `GROUP BY` agrega e `ORDER BY ... DESC` ordena do maior para o menor.
- Pergunte-se sempre: quem fica de fora neste join? No exemplo dos animais, `INNER JOIN` exclui quem ainda não foi adotado. Se a pergunta fosse "quais animais nunca foram adotados", o caminho seria `LEFT JOIN` filtrando onde a adoção é `NULL`.

### O que a Aula 04 ensinou

- Spark SQL: mesma linguagem, execução distribuída no cluster.
- Gerar consultas com a IA como par de programação, conferindo colunas e lógica.
- Filtrar com `WHERE` e `BETWEEN`, agregar com `COUNT`, `SUM`, `AVG` e `GROUP BY`.
- Juntar tabelas com `INNER JOIN` e conhecer os outros tipos de join.
- Calcular diferença de datas com `DATEDIFF`.
- Salvar resultado como tabela permanente com `CREATE OR REPLACE TABLE ... AS SELECT`.
- Ordenar rankings com `ORDER BY ... DESC` e recortar com `LIMIT`.

### Checklist da Aula 04

- [ ] Consulta de salário médio executada e ordenada no notebook
- [ ] Tempo médio de adoção por espécie calculado com join e `DATEDIFF`
- [ ] Admissões e demissões por período conferidas (315 e Operações com 15)
- [ ] Tabela `salario_medio_departamento` criada e visível no Catalog
- [ ] Exercícios 2, 4, 6 e 8 respondidos por conta própria

---

## Aula 05 · Organização e boas práticas desde o início

> **Roteiro da aula:** 1) Organização de notebooks e pastas (vídeo) · 2) Padronização de produtos no Gatito Petshop · 3) Boas práticas de nomenclatura e erros comuns (vídeo) · 4) Melhorando a eficiência das consultas de dados de usuários · 5) Documentação básica com apoio de IA (vídeo) · 6) Gerenciamento inteligente de contatos com IA · 7) Faça como eu fiz: organização no Databricks · 8) Para saber mais: adicionando descrições em tabelas · 9) O que aprendemos? · 10) Conclusão (vídeo)

### Vídeo 1 — Organização de notebooks e pastas

#### Objetivo

Estruturar o workspace para qualquer pessoa da equipe encontrar o notebook certo em segundos.

Sem organização, notebooks e consultas ficam soltos, com nomes confusos, e ninguém sabe qual é a versão certa. A estrutura recomendada agrupa por **projeto ou tema**, com subpastas por **etapa do processo**:

```text
projeto_vendas/
├── 01_exploracao/
├── 02_preparacao/
└── 03_visualizacao/
```

Também funciona agrupar por área (vendas, marketing, operações), desde que o critério seja um só e todo mundo siga. É a mesma lógica da estrutura que você criou para a Tecnova na Aula 02: pasta do projeto, exploração, consultas, dashboards e arquivos originais separados.

### Exercício 2 — Padronização de produtos no Gatito Petshop

Cenário: a mesma ração aparece cadastrada como "Ração Premium", "Racao premium" e "RAÇÃO PREMIUM". O problema é só o cadastro inconsistente, e a pergunta é qual alternativa resolve com um padrão único.

<details>
<summary>Gabarito comentado (abra só depois de responder)</summary>

A alternativa esperada é padronizar sempre em **letras maiúsculas e sem acento**. O ponto não é a maiúscula em si: é ter **um padrão único**, porque para o banco "Ração", "Racao" e "RAÇÃO" são três produtos diferentes em qualquer `GROUP BY`. Sem acento e com caixa única, busca, filtro e agrupamento ficam previsíveis. Manter como está ou deixar cada vendedor cadastrar do seu jeito só multiplica o problema. Na prática, se a equipe definir outro padrão consistente e aplicar em tudo, também funciona; o que não funciona é cada um do seu jeito. E quando o dado já entrou bagunçado, a correção na consulta usa funções como `UPPER` e remoção de acentos, mas o ideal é padronizar na origem, na camada Silver.

</details>

### Vídeo 3 — Boas práticas de nomenclatura e erros comuns

Regras para nomear notebooks, tabelas e colunas:

- **Nome descritivo:** diga o que é. `funcionarios` e `salario_medio_departamento` se explicam; `Tabela1` e `dados` não dizem nada.
- **Um padrão só:** caixa baixa com underline (`vendas_2023`), aplicado em tudo. Misturar `Vendas2023` com `vendas_2023` quebra consulta e confunde a equipe.
- **Sem espaço e sem acento** em nome de tabela e coluna: espaço obriga a usar crase em toda consulta, e acento gera erro de digitação e de codificação.
- **Abreviação consistente:** se é `id_funcionario` em uma tabela, não vira `cod_func` em outra. A chave do join precisa ser reconhecível.
- **Documente o que não é óbvio:** significado de tabela e coluna complexa vai na descrição, não na memória de quem criou.

### Exercício 4 — Melhorando a eficiência das consultas de dados de usuários

Cenário: uma consulta em uma tabela grande de usuários demora muito. A pergunta é qual prática melhora a eficiência.

<details>
<summary>Gabarito comentado (abra só depois de responder)</summary>

A alternativa correta é **selecionar só as colunas necessárias e filtrar cedo**. `SELECT *` arrasta todas as colunas pela rede e pelo cluster; ordenar a tabela inteira antes de filtrar faz o trabalho mais caro primeiro; e evitar filtro é justamente a causa da lentidão. A ordem mental é: primeiro `WHERE` para reduzir linhas, depois só as colunas que a análise usa, e `ORDER BY`/`LIMIT` no fim, sobre o resultado já pequeno.

</details>

### Vídeo 5 — Documentação básica com apoio de IA

#### Passo a passo

1. Abra o notebook com a consulta SQL que você quer documentar.
2. Selecione a consulta e acione o ícone de IA.
3. Peça para explicar/documentar. Dá para pedir versão detalhada ou simplificada, por exemplo para alguém não técnico.
4. A IA gera um comentário no início da célula explicando o que a consulta faz.
5. **Revise e ajuste o texto antes de salvar.** Comentário errado é pior que nenhum, porque a próxima pessoa confia nele.

Um bom comentário de célula responde três coisas: o que a consulta calcula, de onde vêm os dados e qual filtro ou regra importante ela aplica.

### Exercício 6 — Gerenciamento inteligente de contatos com IA

Cenário: uma empresa com muitos contatos quer organizar e analisar as interações para melhorar o atendimento. A pergunta é como a IA generativa pode ajudar.

<details>
<summary>Gabarito comentado (abra só depois de responder)</summary>

A alternativa correta é usar a IA para **resumir conversas, identificar temas frequentes e sugerir próximos passos**. Só armazenar não gera análise; gerar contatos fictícios não resolve nada; e automatizar respostas sem revisão, mesmo com erros, coloca a empresa em risco. O padrão que se repete no curso inteiro: IA acelera, humano revisa.

</details>

### Tarefa 7 — Faça como eu fiz: organização no Databricks

Prática guiada:

1. Crie uma pasta `Análise de Vendas` no workspace.
2. Dentro dela, crie três notebooks: `extração_dados`, `limpeza_dados` e `análise_vendas`.
3. Renomeie um notebook antigo para o padrão consistente, por exemplo `vendas_2023` em vez de `Vendas 2023`: sem espaços e em caixa baixa.
4. Mova os notebooks soltos para as pastas correspondentes, arrastando ou pelo menu de contexto.
5. Confira se a estrutura ficou clara e fácil de navegar.

> **Ajuste meu sobre os nomes da prática:** a tarefa usa acento em `extração_dados` e `análise_vendas`, mas a própria aula recomenda evitar caracteres especiais. No seu workspace, prefira `extracao_dados`, `limpeza_dados` e `analise_vendas`. Nome de exibição pode ter acento; nome que entra em caminho, código e automação, não.

### Tarefa 8 — Para saber mais: adicionando descrições em tabelas

Documentação de verdade mora junto da tabela, com `COMMENT` na criação:

```sql
CREATE TABLE vendas (
  id_venda INT COMMENT 'Identificador único da venda',
  data_venda DATE COMMENT 'Data em que a venda foi realizada',
  valor DECIMAL(10,2) COMMENT 'Valor total da venda em reais',
  id_produto INT COMMENT 'Identificador do produto vendido',
  id_cliente INT COMMENT 'Identificador do cliente que realizou a compra'
)
COMMENT 'Tabela com registros de vendas realizadas pela empresa';
```

Para uma tabela que já existe, altere a descrição da coluna:

```sql
ALTER TABLE vendas ALTER COLUMN valor COMMENT 'Valor total da venda em reais';
```

E confira o resultado:

```sql
DESCRIBE TABLE vendas;
```

**Resultado esperado:** o `DESCRIBE` passa a mostrar a descrição de cada coluna ao lado do tipo. Quem abrir o catálogo entende a tabela sem precisar perguntar para quem criou. No seu ambiente, use o endereço completo quando for o caso, por exemplo `workspace.default.vendas`.

### Conclusão do curso

O curso fechou o ciclo da camada **Bronze**: criar a conta, organizar o workspace, importar o CSV, criar a tabela, explorar com SQL e IA, visualizar, calcular os primeiros insights (salário médio e turnover por departamento), salvar tabela permanente e organizar tudo com boas práticas de nome e documentação.

O que vem depois na trilha, conforme apresentado na Aula 01:

- **Camada Silver:** limpeza e padronização dos dados, que é onde problemas como "Ração Premium" em três grafias são corrigidos.
- **Camada Gold:** dados prontos para relatório e BI.
- **PySpark:** transformações com código, no próximo treinamento da rota.

### Checklist da Aula 05 e do curso

- [ ] Workspace organizado em pastas por projeto e etapa
- [ ] Nomes de notebooks, tabelas e colunas em um padrão único, sem espaço e sem acento
- [ ] Pelo menos uma consulta documentada com comentário revisado
- [ ] Tabela com `COMMENT` nas colunas, conferida no `DESCRIBE`
- [ ] Exercícios 2, 4 e 6 respondidos por conta própria
- [ ] Curso concluído na plataforma e avaliado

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
| **Spark SQL** | SQL do Databricks, executado de forma distribuída no cluster |
| **JOIN** | Combina linhas de duas tabelas por uma chave em comum |
| **CTAS** | `CREATE TABLE ... AS SELECT`: cria uma tabela a partir do resultado de uma consulta |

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
