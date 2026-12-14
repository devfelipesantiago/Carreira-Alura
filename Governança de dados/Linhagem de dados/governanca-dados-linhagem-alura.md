# Anotações de Estudo: Governança de dados: mapeando a origem e o destino com linhagem de dados (Alura)

> **Objetivo destas anotações:** ser um guia prático de consulta e aplicação. Quem ler deve conseguir entender os conceitos e aplicar as técnicas na prática mesmo sem ter assistido às aulas.

## Como usar este documento

Para cada aula, siga sempre esta ordem:

1. **Objetivo** — o que você vai conseguir fazer ao final.
2. **Antes de começar** — o que precisa estar pronto ou entendido.
3. **Passo a passo** — conceitos e ações na ordem em que devem ser executados.
4. **Código** — fórmulas, modelos e comandos prontos para copiar e adaptar, quando houver.
5. **Resultado esperado** — como confirmar que deu certo.
6. **Erros comuns** — o que verificar quando algo não funcionar ou não fizer sentido.
7. **Checklist** — marque somente depois de executar ou aplicar, não apenas de assistir.

> **Regra de ouro:** conceito sem prática vira só leitura. Ao terminar cada aula, aplique o conceito em uma base que você conhece (mesmo que seja uma planilha) e anote o resultado.

## Progresso do curso

| Aula | Tema | Status |
|---|---|---|
| 01 | O que é linhagem de dados | Anotada |
| 02 | Porque realizar linhagem de dados | Anotada |
| 03 | Linhagem de dados e Accountability | Anotada |
| 04 | Gestão da linhagem de dados | Anotada |
| 05 | Linhagem de dados na prática | Anotada |

## O contexto do curso

O curso não gira em torno de uma única empresa fictícia: ele usa **exemplos recorrentes** para mostrar a linhagem funcionando. Guarde estes três, porque eles voltam em várias aulas:

- **Fundos de Investimento Imobiliário (FIIs):** uma empresa avalia FIIs para recomendar ou não aos clientes, combinando 3 origens — preço por m² dos imóveis, compras e vendas registradas em cartórios e histórico de análises internas — até gerar a base final de recomendação por perfil de investimento.
- **Newsletter / assinantes:** uma tabela de assinantes cadastrados da newsletter gera bases derivadas (clientes ativos, inativos, ativos entre 1 e 3 meses) e camadas SOR → SOT → SPEC. É o exemplo usado para falar de camadas, benefícios, accountability e incidentes.
- **OpenMetadata (aula prática):** ferramenta open source de metadados/catálogo/linhagem, explorada no sandbox público com a tabela `customers_clean`.

**A pergunta central do curso:** para qualquer tabela, relatório ou número final, você consegue responder *de onde veio cada informação, quais transformações ela sofreu, quem é responsável por cada etapa e o que é impactado se algo mudar ou quebrar?* Se a resposta é "não sei", falta linhagem.

> ⚠️ Verificar na Alura: a numeração interna das anotações originais tem saltos (a Aula 01 começa no item 2 e pula do 3 para o 5; a Aula 02 pula do 1 para o 3), o que sugere vídeos/exercícios não anotados. Confirmar os títulos completos das tarefas de cada aula na plataforma.

---

## Aula 01 · O que é linhagem de dados

### Objetivo

Entender o que é linhagem de dados, representar origens e transformações com a equação `V = Q(D)`, reconhecer como novas bases nascem nas empresas e organizar os dados nas camadas SOR, SOT e SPEC.

### Antes de começar

- Ter em mente uma tabela ou relatório final qualquer (vale planilha) e tentar listar de onde os dados dele vieram. É esse exercício mental que a aula formaliza.

### Passo a passo

#### Passo 1 — Conhecer a linhagem de dados

**Linhagem de dados** é a **identificação e gestão das origens e das transformações** pelas quais os dados passam até gerar um novo ativo de dados (tabela, relatório, modelo ou base final).

> **Sinônimo comum no mercado:** você também verá esse conceito chamado de **Data Provenance** (proveniência dos dados).

**Exemplo prático (avaliação de ativos financeiros):** imagine uma empresa que avalia **Fundos de Investimento Imobiliário (FIIs)** para recomendar ou não aos clientes. Para gerar a base final de recomendações, ela combina **3 origens distintas** (internas e externas):

1. **Origem 1 (`precos_de_imoveis_por_m2`):** preço por m² dos imóveis em todas as cidades do Brasil.
2. **Origem 2 (`compras_e_vendas_de_imoveis`):** quantidade de compras e vendas registradas em cartórios de várias regiões.
3. **Origem 3 (`analises_anteriores`):** histórico de análises internas anteriores daquele ativo.

Essas 3 origens passam por **transformações e junções** até gerar a **base final de recomendação** por perfil de investimento.

**Por que mapear isso na prática?** Ao olhar o projeto pela ótica da linhagem de dados, você consegue rastrear exatamente **de onde veio cada informação** e **quais transformações foram aplicadas** para chegar ao resultado final — base essencial para auditoria, depuração de erros e governança.

#### Passo 2 — Representar com a equação da linhagem

Uma forma simples e genérica de representar origens e transformações é pela equação:

$$V = Q(D)$$

Onde:

- **`V` (View / Visão):** o ativo de dados resultante (tabela, *view* ou base final).
- **`Q` (Queries / Transformações):** o conjunto de operações aplicadas (como `JOIN`, `GROUP BY`, `ORDER BY`, `SELECT`).
- **`D` (Dados / Origem):** o conjunto de dados de entrada.

**Aplicando ao exemplo dos fundos imobiliários**, quando combinamos múltiplas fontes, a equação se expande para:

$$V = Q_1(D_1) + Q_2(D_2) + Q_3(D_3)$$

- **`V`:** base final com a recomendação de fundos imobiliários.
- **`Q1(D1)`:** transformações sobre a base de valor por m² dos imóveis.
- **`Q2(D2)`:** transformações sobre a base de compras e vendas dos cartórios.
- **`Q3(D3)`:** transformações sobre a base de análises anteriores.

> **Por que isso é útil na prática?** Essa notação permite mapear rapidamente **quais origens (`D`)** e **quais etapas de transformação (`Q`)** alimentam qualquer tabela ou relatório final (`V`), sem precisar entrar nos detalhes de cada linha de código logo de início.

#### Passo 3 — Entender como nascem novas bases

**O problema nas empresas *data-driven*:** novos produtos e relatórios costumam:

1. Usar dados existentes para gerar um novo relatório; ou
2. Gerar novas tabelas diretamente no *Data Lake* / *Data Warehouse*.

**O gargalo:** a velocidade com que novas bases são criadas é muito maior do que a capacidade de **documentar como elas nasceram**. O resultado é um *Data Lake* cheio de tabelas onde ninguém sabe ao certo a origem nem de quais outras bases elas dependem.

**Exemplo prático (Engenharia de Dados + Marketing):** a empresa possui uma única tabela de **assinantes cadastrados** da newsletter. O time de Marketing pede uma lista de clientes que ficaram ativos por pouco tempo para enviar uma oferta de reativação.

A Engenharia de Dados aproveita a demanda e cria **3 novas bases** a partir da tabela original:

- **Clientes ativos**
- **Clientes inativos**
- **Clientes ativos entre 1 e 3 meses** (que cancelaram depois)

> **Conexão com linhagem de dados:** cada nova tabela derivada atende a uma necessidade real de negócio e acelera análises futuras — mas, sem linhagem documentada, rapidamente se perde o rastreio de que todas elas dependem da tabela original de assinantes.

#### Passo 4 — Organizar em níveis de especialização (SOR → SOT → SPEC)

Para evitar que o *Data Lake* vire um caos de tabelas derivadas sem organização, estruturamos os dados em **3 camadas (níveis de especialização)**:

| Camada | O que contém | Exemplo (newsletter) |
|---|---|---|
| **SOR** (*Source of Records* / Fonte de Registros) | Dados **brutos/puros**, sem nenhuma transformação | Todos os registros de clientes exatamente como entraram (ativos, inativos, e-mails inválidos, cadastros incompletos, duplicados) |
| **SOT** (*Source of Truth* / Fonte da Verdade) | Dados limpos com **regras de qualidade** (sem regras de negócio específicas), removendo erros como linhas duplicadas ou totalmente nulas | Base confiável contendo apenas usuários ativos válidos |
| **SPEC** (Especializações) | Camadas com **regras de negócio específicas** aplicadas sobre a SOT; podem existir infinitos níveis de especialização | Clientes ativos há mais de 6 meses (SPEC 1) → clientes ativos há mais de 6 meses em São Paulo (SPEC 2) |

**Por que organizar em camadas (SOR → SOT → SPEC)?**

- **Reusabilidade e confiança:** outras áreas (como Vendas ou Marketing) consomem diretamente a **SOT** ou uma **SPEC** já pronta, sem precisar limpar duplicidades ou refazer regras de negócio do zero, economizando tempo e evitando erros de contagem.

### Código

Modelo para mapear qualquer base final (preencha com o seu caso; exemplo ilustrativo a partir do exemplo dos FIIs):

```text
V  = recomendacao_fiis                     -- base final
D1 = precos_de_imoveis_por_m2              -- origem 1
D2 = compras_e_vendas_de_imoveis           -- origem 2
D3 = analises_anteriores                   -- origem 3
Q1, Q2, Q3 = transformações/junções aplicadas em cada origem

V = Q1(D1) + Q2(D2) + Q3(D3)
```

### Resultado esperado

- Você consegue explicar linhagem de dados em uma frase e citar o sinônimo *Data Provenance*.
- Dada uma base final, você lista as origens (`D`) e as transformações (`Q`) sem abrir o código.
- Você classifica uma base como SOR, SOT ou SPEC e justifica.

### Erros comuns

- **Confundir SOT com SPEC:** a SOT aplica regras de *qualidade* (duplicados, nulos); regra de *negócio* (ativo há mais de 6 meses, só São Paulo) já é SPEC.
- **Achar que linhagem é só desenhar setas:** o valor está em registrar origem **e** transformações; sem o `Q`, você sabe de onde veio, mas não como o número foi calculado.
- **Criar base derivada sem registrar a dependência:** é exatamente o gargalo descrito na aula — a base nasce rápido, a documentação nunca vem.

### Checklist

- [ ] Expliquei o que é linhagem de dados com o exemplo dos FIIs.
- [ ] Escrevi a equação `V = Q(D)` para uma base real que conheço.
- [ ] Classifiquei bases conhecidas em SOR, SOT e SPEC.

---

## Aula 02 · Porque realizar linhagem de dados

### Objetivo

Diferenciar linhagem por tabela e por coluna, escolher o nível certo pela criticidade da base e conhecer os benefícios que justificam o investimento.

### Antes de começar

- Aula 01 concluída: equação `V = Q(D)` e camadas SOR/SOT/SPEC claras.

### Passo a passo

#### Passo 1 — Conhecer os tipos de linhagem de dados

Existem dois níveis principais de granularidade para mapear a linhagem de dados:

1. **Linhagem por nível de tabela (*Table-level lineage*):**
   - Foca apenas em **quais tabelas/fontes** originam uma tabela final.
   - *Exemplo:* saber que a tabela de recomendação de FIIs vem de 3 tabelas: preço por m², dados de cartórios e análises anteriores.
2. **Linhagem por nível de coluna (*Column-level lineage*):**
   - Muito mais específica: rastreia **de onde vem cada coluna individual** e **quais transformações** ela sofreu.
   - *Exemplo:* a coluna `variacao_transacoes_pct` depende especificamente da quantidade de compras/vendas da base de cartórios + o valor da análise do mês passado.

**Qual nível escolher na prática?** Não existe regra fixa, mas o critério é a **criticidade para o negócio**:

| Criticidade da base | Nível recomendado |
|---|---|
| Bases críticas / estratégicas | Linhagem **por coluna** (mais trabalhosa, porém dá rastreabilidade exata) |
| Bases menos críticas | Linhagem **por tabela** costuma ser suficiente |

#### Passo 2 — Reconhecer os benefícios da linhagem de dados

1. **Eficiência e reusabilidade:**
   - Times consumidores acessam bases já tratadas (como a **SOT** de clientes ativos) sem precisar refazer filtros de duplicidade ou regras de qualidade.
2. **Transparência e rastreabilidade (depuração de erros):**
   - *Exemplo prático:* a base especializada de marketing ("clientes ativos há mais de 6 meses") cai quase a zero, mesmo com alto acesso na newsletter. Com a linhagem mapeada, descobre-se rapidamente que o erro não está na tabela do marketing, mas em uma falha de processamento na **tabela de origem** (clientes ativos).
3. **Auditoria e conformidade:**
   - Auditorias internas/externas e órgãos reguladores exigem saber **como um número de relatório foi calculado**. A linhagem mostra todo o caminho de ponta a ponta (da SPEC até a SOR).
4. **Visibilidade sistêmica e atribuição de responsabilidades:**
   - Deixa claro quais áreas dependem de quais bases (ex.: Marketing depende da tabela de clientes ativos), facilitando definir quem é responsável pela qualidade de cada etapa.
5. **Accountability (responsabilidade):**
   - Tema aprofundado na próxima aula.

### Resultado esperado

- Você decide, para uma base dada, se o nível certo é tabela ou coluna, usando criticidade como critério.
- Você lista os 5 benefícios sem consultar e ilustra o de depuração com o exemplo do marketing.

### Erros comuns

- **Fazer linhagem por coluna em tudo:** custo alto sem retorno em bases pouco críticas; o critério é criticidade, não perfeccionismo.
- **Fazer só por tabela em base regulatória:** quando a auditoria pergunta como *aquele número* foi calculado, o nível de tabela não responde.
- **Investigar o erro na ponta errada:** sem linhagem, o time perde tempo na base derivada (marketing) quando a falha está na origem.

### Checklist

- [ ] Diferenciei linhagem por tabela × por coluna com um exemplo de cada.
- [ ] Classifiquei bases que conheço por criticidade e nível de linhagem adequado.
- [ ] Sei citar os 5 benefícios.

> ⚠️ Verificar na Alura: a numeração original pula do item 1 (tipos) para o 3 (benefícios) — confirmar se houve um item 2 (vídeo ou exercício) não anotado.

---

## Aula 03 · Linhagem de dados e Accountability

### Objetivo

Entender o que é *accountability*, aplicar o princípio de *accountability by design* (logs + documentação desde o início) e usar a linhagem para resolver incidentes de dados rápido.

### Antes de começar

- Aulas 01 e 02 concluídas, principalmente os benefícios de auditoria/conformidade e o exemplo da SOT de clientes ativos.

### Passo a passo

#### Passo 1 — Entender o que é accountability

**Accountability** (prestação de contas) é a **capacidade de uma organização responder pelas suas responsabilidades** de forma ética e correta — especialmente no uso de dados internos, externos e, acima de tudo, **dados pessoais** (ligados à privacidade).

**Por que investir em linhagem mesmo tendo custo?** Implementar linhagem exige capacitação das pessoas e ferramentas adequadas, mas as empresas investem nisso porque a linhagem é um dos principais instrumentos para **comprovar accountability**:

- Em **auditorias internas ou externas**, a linhagem (especialmente a de **nível de coluna**) permite demonstrar exatamente quais processos usam quais bases, de onde veio cada dado e como ele foi transformado.

#### Passo 2 — Projetar com accountability by design

**Accountability by design** é um princípio de arquitetura e design de soluções segundo o qual **toda solução deve ser projetada desde o início para responder sozinha** ("advogar por si mesma") a qualquer pergunta sobre a responsabilidade pelos dados que manipula — por meio de **logs** e **documentação**.

**O que sua solução precisa responder** (ex.: em uma auditoria da ANPD)? Usando documentação do código, linhagem de dados e logs de acesso, você deve conseguir responder rapidamente:

1. **Quais dados** estão sendo usados?
2. **A quem** os dados pertencem (titulares)?
3. **A quais grupos/áreas** dentro da organização os dados pertencem?
4. **Quais transformações** os dados sofreram até chegar à base final (ex.: clientes ativos há mais de 6 meses)?
5. **Quem tem acesso e quem acessou** essa base (ex.: diariamente ou no último mês)?

> **Aplicação prática:** ao construir pipelines de dados, não deixe logs de acesso e documentação de linhagem para depois — incorpore-os no design do pipeline desde o primeiro dia.

#### Passo 3 — Resolver incidentes de dados com linhagem

**O que é um incidente de dados?** Quando um problema nos dados (falha de processamento, dado corrompido, atraso) interrompe um processo que gera valor para a empresa ou atende a uma obrigação regulatória, temos um **incidente de dados** (que impacta diretamente o negócio).

**Como a linhagem + *accountability by design* resolvem incidentes rápido:**

- **Exemplo prático:** a área de prevenção à lavagem de dinheiro usa a base de *clientes ativos* (SOT) para enviar um relatório mensal obrigatório ao órgão regulador. O relatório falha.
- **Com linhagem mapeada:**
  1. Identifica-se rapidamente que o erro não está na SOT, mas na **SOR** (origem bruta).
  2. Aciona-se imediatamente o responsável pela SOR para reprocessar os dados.
  3. O pipeline se recupera a tempo de não atrasar a entrega regulatória.
- **Sem linhagem:** o time perderia horas ou dias tentando descobrir de onde vêm os dados e quem é o responsável pela correção.

### Resultado esperado

- Você responde às 5 perguntas de accountability para um pipeline ou base que conhece — ou identifica exatamente quais não consegue responder.
- Diante de um relatório que falhou, seu primeiro passo é subir a linhagem até a origem, não reprocessar a ponta.

### Erros comuns

- **Deixar logs e documentação "para depois":** depois não vem; accountability by design é desde o primeiro dia do pipeline.
- **Confundir accountability com culpa:** é capacidade de *responder* pelas responsabilidades com evidência (logs, linhagem), não caça a culpados.
- **Tratar incidente só como problema técnico:** se interrompe processo que gera valor ou obrigação regulatória, é incidente de dados e impacta o negócio.

### Checklist

- [ ] Sei definir accountability e accountability by design.
- [ ] Apliquei as 5 perguntas a uma base/pipeline real e anotei as lacunas.
- [ ] Sei explicar o incidente da SOT/SOR e por que a linhagem encurtou a resolução.

---

## Aula 04 · Gestão da linhagem de dados

### Objetivo

Saber como implementar linhagem de forma sustentável: criar uma Política de Linhagem de Dados, definir responsáveis e níveis de detalhe, e escolher uma ferramenta padronizada (OpenMetadata no curso).

### Antes de começar

- Aulas 01–03 concluídas: camadas SOR/SOT/SPEC, níveis tabela × coluna e accountability.

### Passo a passo

#### Passo 1 — Criar a Política de Linhagem de Dados e capacitar o time

Para implementar linhagem de dados de forma sustentável em uma empresa, o ponto de partida é criar uma **Política de Linhagem de Dados** + **capacitação do time**.

**O que a política deve definir:**

1. **O que deve ser feito** e **qual o objetivo** (evitar burocracia sem propósito).
2. **Quem são os responsáveis:** em geral, faz mais sentido que sejam as **pessoas engenheiras de dados** — mas é essencial capacitá-las antes de cobrar.
3. **Quais bases precisam de linhagem:**
   - **SOR (*Source of Records*):** como vem direto do sistema produtivo (primeiro registro), inicialmente **não** precisa de linhagem complexa.
   - **SOT e SPEC (camadas especializadas):** **precisam** apontar de quais bases derivam.
4. **Qual o nível de detalhe por criticidade:**
   - **Padrão geral:** linhagem **por nível de tabela** para bases comuns que entram no *Data Lake*.
   - **Bases críticas / regulatórias:** linhagem **por nível de coluna** (ex.: dados enviados a órgãos reguladores), garantindo maior resiliência e auditabilidade.

#### Passo 2 — Padronizar com uma ferramenta

**Por que padronizar com uma ferramenta?** Para que a linhagem converse entre diferentes áreas (fraude, vendas, investimentos), o processo precisa ser **padronizado**. No mercado, ferramentas de linhagem costumam vir integradas a ferramentas de **gestão de metadados** e **catálogo de dados**, pois a forma mais eficiente de registrar linhagem é nos próprios metadados das bases.

**OpenMetadata (ferramenta usada no curso):**

- **Open source e gratuita:** código aberto e sem custo de licença.
- **Unificada:** apesar do nome, não gerencia apenas metadados — também integra **catálogo de dados**, **times responsáveis (*ownership*)** e **linhagem de dados** no mesmo lugar.

### Resultado esperado

- Você esboça uma política mínima: objetivo, responsáveis, quais camadas precisam de linhagem e nível de detalhe por criticidade.
- Você justifica por que a SOR não precisa de linhagem complexa no início e por que SOT/SPEC precisam.

### Erros comuns

- **Cobrar linhagem antes de capacitar:** a política define responsáveis, mas a capacitação vem antes da cobrança.
- **Burocracia sem propósito:** política que não declara objetivo vira formulário que ninguém preenche direito.
- **Cada área com seu formato:** sem ferramenta/formato padrão, a linhagem de fraude não conversa com a de vendas.

### Checklist

- [ ] Sei os 4 pontos que a Política de Linhagem deve definir.
- [ ] Sei por que registrar linhagem nos metadados/catálogo é o caminho eficiente.
- [ ] Sei o que o OpenMetadata unifica além de metadados.

> ⚠️ Verificar na Alura: se o curso apresenta um modelo/template de Política de Linhagem de Dados ou critérios de escolha de ferramenta além do OpenMetadata.

---

## Aula 05 · Linhagem de dados na prática

### Objetivo

Explorar um ativo de dados no OpenMetadata (sandbox), conhecer as principais abas e ler o grafo de linhagem nos dois sentidos: origem (*upstream*, à esquerda) e impacto (*downstream*, à direita), inclusive no nível de coluna.

### Antes de começar

- Conta Google para login no sandbox (não precisa instalar nada).
- Conceitos das aulas anteriores: níveis tabela × coluna, SOR/SOT/SPEC, upstream/downstream ainda serão apresentados nesta aula.

### Passo a passo

#### Passo 1 — Acessar o ambiente de testes (sandbox)

1. Acesse o GitHub da OpenMetadata (`https://github.com/open-metadata/OpenMetadata`), role até **"Try Our Sandbox"** e entre em `https://sandbox.open-metadata.org/` (login com Google, sem precisar instalar nada).
2. No menu lateral esquerdo (**Explore**), busque qualquer tabela — no curso usamos a tabela `customers_clean` (`RedshiftProd / dev / demo_dbt_jaffle / customers_clean`, da área *Accounting*).

#### Passo 2 — Conhecer as principais abas de um ativo de dados

1. **Schema:**
   - Mostra colunas, tipos, descrições, **tags** (ex.: `Sensitive` em `first_name`) e termos de glossário.
2. **Activity Feeds & Tasks:**
   - Histórico de alterações na tabela/processo e tarefas atribuídas ao time responsável.
3. **Sample Data:**
   - Amostra dos dados. Colunas com tag `Sensitive` (como `first_name`) aparecem **mascaradas** (`********`), protegendo a privacidade mesmo na visualização de amostra.
4. **Queries:**
   - Trechos de SQL úteis/associados àquela tabela ou visão.
5. **Profiler & Data Quality:**
   - **Table Profile:** quantidade de linhas, colunas, tamanho.
   - **Column Profile:** estatísticas por coluna (`NULL %`, `UNIQUE %`, `DISTINCT %`, `VALUE COUNT`) — útil para validar, por exemplo, se `customer_id` tem 0% nulos e 100% únicos.
   - **Data Quality:** regras de qualidade configuradas para as colunas.
6. **Lineage:**
   - Onde visualizamos a linhagem de dados.
7. **Custom Properties (Propriedades Customizadas):**
   - Campos adicionais personalizados pela organização para registrar metadados específicos do negócio.

#### Passo 3 — Ler o grafo de linhagem (esquerda × direita)

Na aba **Lineage** de um ativo de dados (como a tabela `customers_clean`), o fluxo é representado visualmente por caixas/retângulos conectados por linhas de direção:

- **À esquerda (Upstream / Origens):** tudo aquilo de onde a base **vem** ou de que ela **depende** para existir (fontes brutas, tabelas intermediárias, eventos/tópicos).
- **À direita (Downstream / Descendência):** tudo aquilo que é **gerado** ou **depende** daquela base (outras tabelas, visões, *dashboards* de BI, relatórios, modelos de *machine learning*).

> **Dica de navegação:** use o *zoom* do navegador ou da tela para enxergar o panorama completo ou focar em um nó específico. Clique em **Columns** (ou **Fields**, no caso de *schemas* como Kafka) dentro de um retângulo para expandir ou recolher os campos.

#### Passo 4 — Rastrear a origem dos dados (olhando para a esquerda)

Na análise de `customers_clean`, a linhagem evidencia que uma base aparentemente simples depende de várias camadas e fontes anteriores:

1. **Origem direta via evento/streaming:** a base recebe dados ligados a um esquema de eventos no Kafka (`sample_kafka` / `json_schema_record`), que contém campos como primeiro nome, último nome e outros atributos (nem todos necessariamente mantidos na tabela final).
2. **Bases intermediárias e transformações:** clicando nas conexões e seguindo para a esquerda, aparecem tabelas intermediárias como `customers` (com métricas de compras, como primeira compra, compra mais recente e quantidade de compras) e `New Orders` (com detalhes de pedidos).
3. **Camadas anteriores (*raw* e *staging*):** afastando o *zoom*, é possível enxergar a cadeia desde bases mais brutas e de estágio — como `raw_customers`, `raw_orders`, `raw_payments`, além de `stg_orders`, `stg_payments` e `Company official footage` — passando por transformações, agregações e junções até compor as bases que alimentam `customers_clean`.

#### Passo 5 — Descer ao nível de coluna e ver os detalhes da conexão

- Ao expandir **Columns** em `customers_clean`, surgem linhas conectando colunas específicas às suas origens à esquerda (por exemplo, rastreando a coluna `First Name` até a base `customers`).
- Ao clicar na linha de conexão de uma coluna, o painel lateral direito exibe a aba **Edge information**, mostrando detalhes das transformações que originaram aquele dado.

#### Passo 6 — Rastrear a descendência / impacto (olhando para a direita)

Olhar para a direita responde à pergunta: *"Se esta base mudar ou quebrar, o que é impactado?"*

- A partir de `customers_clean`, o grafo mostra conexões com ferramentas e produtos de BI, como **Looker** (`Customers dashboard`) e **PowerBIRedshift** (`PowerBIRedshift`).
- Essas relações se desdobram em outras bases e painéis — incluindo painéis no **Tableau** (como *Superstore*, com colunas como *Order Details*, e *Sales Commission*, com métricas de vendas) e análises de engajamento.
- **Aplicação prática:** isso deixa visível como ativos analíticos, *dashboards* e outros produtos de dados são interconectados — tornando a linhagem indispensável para análise de impacto antes de alterar um esquema ou investigar a causa raiz de um número divergente.

### Resultado esperado

- Você entra no sandbox, encontra `customers_clean` pelo **Explore** e navega pelas 7 abas sabendo o que cada uma mostra.
- No grafo, você aponta origens à esquerda e impactos à direita sem se confundir.
- Você expande **Columns**, segue a coluna `First Name` até `customers` e abre o **Edge information**.

### Erros comuns

- **Inverter upstream e downstream:** esquerda = de onde vem (origem); direita = o que depende dela (impacto). Trocar os lados inverte a investigação.
- **Parar no primeiro nível:** a origem direta (Kafka) não é a história toda; afastando o zoom aparecem *raw* e *staging*.
- **Alterar esquema sem olhar à direita:** o impacto em dashboards (Looker, Power BI, Tableau) só aparece no downstream — confira antes de mudar.
- **Estranhar dado mascarado no Sample Data:** coluna com tag `Sensitive` aparece como `********` de propósito, é proteção de privacidade.

### Checklist

- [ ] Acessei o sandbox e abri `customers_clean`.
- [ ] Passei pelas abas Schema, Sample Data, Profiler & Data Quality e Lineage.
- [ ] Rastreie a origem até as camadas *raw*/*staging* e o impacto até os dashboards.
- [ ] Abri o **Edge information** de uma coluna.

> ⚠️ Verificar na Alura: as anotações originais diziam que a aba Lineage seria "tema das próximas aulas", mas o curso anotado termina na Aula 05 — confirmar se há tarefas finais (exercício, "faça como eu fiz", conclusão) não anotadas e se o sandbox/versão do OpenMetadata continua o mesmo.

---

## Glossário rápido

| Termo | Significado em uma frase |
|---|---|
| **Linhagem de dados** | Identificação e gestão das origens e transformações até o ativo final. |
| **Data Provenance** | Sinônimo de linhagem de dados (proveniência). |
| **V = Q(D)** | Visão final = transformações aplicadas sobre os dados de origem. |
| **SOR** | *Source of Records*: dados brutos, como entraram. |
| **SOT** | *Source of Truth*: dados limpos com regras de qualidade, sem regra de negócio. |
| **SPEC** | Especialização: regras de negócio sobre a SOT; pode ter vários níveis. |
| **Linhagem por tabela** | Quais tabelas/fontes originam a tabela final. |
| **Linhagem por coluna** | Origem e transformação de cada coluna individual. |
| **Accountability** | Capacidade de responder pelas responsabilidades, com evidência. |
| **Accountability by design** | Solução projetada desde o início para responder por si (logs + documentação). |
| **Incidente de dados** | Problema nos dados que interrompe processo de valor ou obrigação regulatória. |
| **Política de Linhagem de Dados** | Documento que define objetivo, responsáveis, bases e nível de detalhe. |
| **OpenMetadata** | Ferramenta open source que unifica metadados, catálogo, ownership e linhagem. |
| **Upstream** | Origens: tudo de que a base depende (à esquerda no grafo). |
| **Downstream** | Descendência: tudo que depende da base (à direita no grafo). |
| **Edge information** | Painel com detalhes da transformação de uma conexão/coluna no grafo. |
| **Ownership** | Time/pessoa responsável por um ativo de dados. |
| **Tag Sensitive** | Marca coluna sensível; no Sample Data ela aparece mascarada. |

## Modelo para as próximas aulas

```markdown
## Aula XX · Nome da aula

### Objetivo
O que você vai conseguir fazer ao final.

### Antes de começar
O que precisa estar pronto ou entendido.

### Passo a passo
#### Passo 1 — ...
Conceito, exemplo e ações na ordem.

### Código
Fórmulas/comandos prontos para copiar e adaptar (quando houver).

### Resultado esperado
Como confirmar que deu certo.

### Erros comuns
O que verificar quando algo não funcionar.

### Checklist
- [ ] Item executado, não só assistido.
```
