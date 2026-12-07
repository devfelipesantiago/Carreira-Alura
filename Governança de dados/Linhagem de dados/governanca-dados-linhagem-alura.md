# Anotações de Estudo: Governança de dados: mapeando a origem e o destino com linhagem de dados (Alura)

> **Objetivo destas anotações:** Servir como guia prático de consulta e aplicação. Quem ler este material deve conseguir entender os conceitos e aplicar as técnicas na prática mesmo sem ter assistido às aulas.

---

## Aula 01 · O que é linhagem de dados

### 2. Conhecendo a linhagem de dados

#### O que é Linhagem de Dados (*Data Lineage* / *Data Provenance*)?
**Linhagem de dados** é a **identificação e gestão das origens e das transformações** pelas quais os dados passam até gerar um novo ativo de dados (tabela, relatório, modelo ou base final).

> **Sinônimo comum no mercado:** Você também verá esse conceito chamado de **Data Provenance** (proveniência dos dados).

#### Exemplo prático de aplicação (Avaliação de Ativos Financeiros)
Imagine uma empresa que avalia **Fundos de Investimento Imobiliário (FIIs)** para recomendar ou não aos clientes. Para gerar a base final de recomendações, ela combina **3 origens distintas** (internas e externas):

1. **Origem 1 (`precos_de_imoveis_por_m2`):** Preço por $m^2$ dos imóveis em todas as cidades do Brasil.
2. **Origem 2 (`compras_e_vendas_de_imoveis`):** Quantidade de compras e vendas registradas em cartórios de várias regiões.
3. **Origem 3 (`analises_anteriores`):** Histórico de análises internas anteriores daquele ativo.

Essas 3 origens passam por **transformações e junções** até gerar a **base final de recomendação** por perfil de investimento.

#### Por que mapear isso na prática?
Ao olhar o projeto pela ótica da linhagem de dados, você consegue rastrear exatamente **de onde veio cada informação** e **quais transformações foram aplicadas** para chegar ao resultado final — base essencial para auditoria, depuração de erros e governança.

---

### 3. Exemplo matemático

#### A equação da linhagem de dados
Uma forma simples e genérica de representar origens e transformações é pela equação:

$$V = Q(D)$$

Onde:
- **`V` (View / Visão):** o ativo de dados resultante (tabela, *view* ou base final).
- **`Q` (Queries / Transformações):** o conjunto de operações aplicadas (como `JOIN`, `GROUP BY`, `ORDER BY`, `SELECT`).
- **`D` (Dados / Origem):** o conjunto de dados de entrada.

#### Aplicando ao exemplo dos Fundos Imobiliários
Quando combinamos múltiplas fontes, a equação se expande para:

$$V = Q_1(D_1) + Q_2(D_2) + Q_3(D_3)$$

- **`V`:** base final com a recomendação de fundos imobiliários.
- **`Q1(D1)`:** transformações sobre a base de valor por $m^2$ dos imóveis.
- **`Q2(D2)`:** transformações sobre a base de compras e vendas dos cartórios.
- **`Q3(D3)`:** transformações sobre a base de análises anteriores.

> **Por que isso é útil na prática?** Essa notação permite mapear rapidamente **quais origens (`D`)** e **quais etapas de transformação (`Q`)** alimentam qualquer tabela ou relatório final (`V`), sem precisar entrar nos detalhes de cada linha de código logo de início.

---

### 5. Como nascem novas bases

#### O problema nas empresas *data-driven*
Em empresas orientadas a dados, novos produtos e relatórios costumam:
1. Usar dados existentes para gerar um novo relatório; ou
2. Gerar novas tabelas diretamente no *Data Lake* / *Data Warehouse*.

**O gargalo:** A velocidade com que novas bases são criadas é muito maior do que a capacidade de **documentar como elas nasceram**. O resultado é um *Data Lake* cheio de tabelas onde ninguém sabe ao certo a origem nem de quais outras bases elas dependem.

#### Exemplo prático (Engenharia de Dados + Marketing)
A empresa possui uma única tabela de **assinantes cadastrados** da newsletter. O time de Marketing pede uma lista de clientes que ficaram ativos por pouco tempo para enviar uma oferta de reativação.

A Engenharia de Dados aproveita a demanda e cria **3 novas bases** a partir da tabela original:
- **Clientes ativos**
- **Clientes inativos**
- **Clientes ativos entre 1 e 3 meses** (que cancelaram depois)

> **Conexão com Linhagem de Dados:** Cada nova tabela derivada atende a uma necessidade real de negócio e acelera análises futuras — mas, sem linhagem documentada, rapidamente se perde o rastreio de que todas elas dependem da tabela original de assinantes.

---

### 6. Níveis de especialização da informação

Para evitar que o *Data Lake* vire um caos de tabelas derivadas sem organização, estruturamos os dados em **3 camadas (níveis de especialização)**:

1. **SOR (*Source of Records* / Fonte de Registros):**
   - Dados **brutos/puros**, sem nenhuma transformação.
   - *Exemplo:* Todos os registros de clientes da newsletter exatamente como entraram (ativos, inativos, e-mails inválidos, cadastros incompletos, duplicados).
2. **SOT (*Source of Truth* / Fonte da Verdade):**
   - Dados limpos com **regras de qualidade** (sem regras de negócio específicas), removendo erros como linhas duplicadas ou totalmente nulas.
   - *Exemplo:* Base confiável contendo apenas usuários ativos válidos.
3. **SPEC (Especializações):**
   - Camadas com **regras de negócio específicas** aplicadas sobre a SOT. Podem existir infinitos níveis de especialização.
   - *Exemplo:* Clientes ativos há mais de 6 meses (SPEC 1) → Clientes ativos há mais de 6 meses em São Paulo (SPEC 2).

#### Por que organizar em camadas (SOR → SOT → SPEC)?
- **Reusabilidade e confiança:** Outras áreas (como Vendas ou Marketing) consomem diretamente a **SOT** ou uma **SPEC** já pronta sem precisar limpar duplicidades ou refazer regras de negócio do zero, economizando tempo e evitando erros de contagem.

---

## Aula 02 · Porque realizar linhagem de dados

### 1. Tipos de linhagem de dados

Existem dois níveis principais de granularidade para mapear a linhagem de dados:

1. **Linhagem por nível de tabela (*Table-level lineage*):**
   - Foca apenas em **quais tabelas/fontes** originam uma tabela final.
   - *Exemplo:* Saber que a tabela de recomendação de FIIs vem de 3 tabelas: preço por $m^2$, dados de cartórios e análises anteriores.
2. **Linhagem por nível de coluna (*Column-level lineage*):**
   - Muito mais específica: rastreia **de onde vem cada coluna individual** e **quais transformações** ela sofreu.
   - *Exemplo:* A coluna `variacao_transacoes_pct` depende especificamente da quantidade de compras/vendas da base de cartórios + o valor da análise do mês passado.

#### Qual nível escolher na prática?
Não existe regra fixa, mas o critério é a **criticidade para o negócio**:
- **Bases críticas / estratégicas:** invista em linhagem **por coluna** (mais trabalhosa, porém dá rastreabilidade exata).
- **Bases menos críticas:** linhagem **por tabela** costuma ser suficiente.

---

### 3. Benefícios da linhagem de dados

1. **Eficiência e Reusabilidade:**
   - Times consumidores acessam bases já tratadas (como a **SOT** de clientes ativos) sem precisar refazer filtros de duplicidade ou regras de qualidade.
2. **Transparência e Rastreabilidade (Depuração de erros):**
   - *Exemplo prático:* A base especializada de marketing ("clientes ativos há mais de 6 meses") cai quase a zero, mesmo com alto acesso na newsletter. Com a linhagem mapeada, descobre-se rapidamente que o erro não está na tabela do marketing, mas em uma falha de processamento na **tabela de origem** (clientes ativos).
3. **Auditoria e Conformidade:**
   - Auditorias internas/externas e órgãos reguladores exigem saber **como um número de relatório foi calculado**. A linhagem mostra todo o caminho de ponta a ponta (da SPEC até a SOR).
4. **Visibilidade sistêmica e Atribuição de responsabilidades:**
   - Deixa claro quais áreas dependem de quais bases (ex.: Marketing depende da tabela de clientes ativos), facilitando definir quem é responsável pela qualidade de cada etapa.
5. **Accountability (Responsabilidade):**
   - Tema aprofundado na próxima aula.

---

## Aula 03 · Linhagem de dados e Accountability

### 1. Accountability

#### O que é *Accountability* na Governança de Dados?
**Accountability** (prestação de contas) é a **capacidade de uma organização responder pelas suas responsabilidades** de forma ética e correta — especialmente no uso de dados internos, externos e, acima de tudo, **dados pessoais** (ligados à privacidade).

#### Por que investir em linhagem mesmo tendo custo?
Implementar linhagem exige capacitação das pessoas e ferramentas adequadas, mas as empresas investem nisso porque a linhagem é um dos principais instrumentos para **comprovar accountability**:
- Em **auditorias internas ou externas**, a linhagem (especialmente a de **nível de coluna**) permite demonstrar exatamente quais processos usam quais bases, de onde veio cada dado e como ele foi transformado.

---

### 2. Accountability by design

#### O que é *Accountability by Design*?
É um princípio de arquitetura e design de soluções segundo o qual **toda solução deve ser projetada desde o início para responder sozinha** ("advogar por si mesma") a qualquer pergunta sobre a responsabilidade pelos dados que manipula — por meio de **logs** e **documentação**.

#### O que sua solução precisa responder (ex.: em uma auditoria da ANPD)?
Usando documentação do código, linhagem de dados e logs de acesso, você deve conseguir responder rapidamente:
1. **Quais dados** estão sendo usados?
2. **A quem** os dados pertencem (titulares)?
3. **A quais grupos/áreas** dentro da organização os dados pertencem?
4. **Quais transformações** os dados sofreram até chegar à base final (ex.: clientes ativos há mais de 6 meses)?
5. **Quem tem acesso e quem acessou** essa base (ex.: diariamente ou no último mês)?

> **Aplicação prática:** Ao construir pipelines de dados, não deixe logs de acesso e documentação de linhagem para depois — incorpore-os no design do pipeline desde o primeiro dia.

---

### 3. Incidentes de dados

#### O que é um Incidente de Dados?
Quando um problema nos dados (falha de processamento, dado corrompido, atraso) interrompe um processo que gera valor para a empresa ou atende a uma obrigação regulatória, temos um **incidente de dados** (que impacta diretamente o negócio).

#### Como a linhagem + *Accountability by Design* resolvem incidentes rápido
- **Exemplo prático:** A área de prevenção à lavagem de dinheiro usa a base de *clientes ativos* (SOT) para enviar um relatório mensal obrigatório ao órgão regulador. O relatório falha.
- **Com linhagem mapeada:**
  1. Identifica-se rapidamente que o erro não está na SOT, mas na **SOR** (origem bruta).
  2. Aciona-se imediatamente o responsável pela SOR para reprocessar os dados.
  3. O pipeline se recupera a tempo de não atrasar a entrega regulatória.
- **Sem linhagem:** O time perderia horas ou dias tentando descobrir de onde vêm os dados e quem é o responsável pela correção.

---

## Aula 04 · Gestão da linhagem de dados

### 1. Como implementar a linhagem de dados

Para implementar linhagem de dados de forma sustentável em uma empresa, o ponto de partida é criar uma **Política de Linhagem de Dados** + **capacitação do time**.

#### O que a Política deve definir?
1. **O que deve ser feito** e **qual o objetivo** (evitar burocracia sem propósito).
2. **Quem são os responsáveis:** Em geral, faz mais sentido que sejam as **pessoas engenheiras de dados** — mas é essencial capacitá-las antes de cobrar.
3. **Quais bases precisam de linhagem:**
   - **SOR (*Source of Records*):** Como vem direto do sistema produtivo (primeiro registro), inicialmente **não** precisa de linhagem complexa.
   - **SOT e SPEC (camadas especializadas):** **Precisam** apontar de quais bases derivam.
4. **Qual o nível de detalhe por criticidade:**
   - **Padrão geral:** linhagem **por nível de tabela** para bases comuns que entram no *Data Lake*.
   - **Bases críticas / regulatórias:** linhagem **por nível de coluna** (ex.: dados enviados a órgãos reguladores), garantindo maior resiliência e auditabilidade.

---

### 2. Ferramentas

#### Por que padronizar com uma ferramenta?
Para que a linhagem converse entre diferentes áreas (fraude, vendas, investimentos), o processo precisa ser **padronizado**. No mercado, ferramentas de linhagem costumam vir integradas a ferramentas de **gestão de metadados** e **catálogo de dados**, pois a forma mais eficiente de registrar linhagem é nos próprios metadados das bases.

#### OpenMetadata (ferramenta usada no curso)
- **Open source e gratuita:** código aberto e sem custo de licença.
- **Unificada:** apesar do nome, não gerencia apenas metadados — também integra **catálogo de dados**, **times responsáveis (*ownership*)** e **linhagem de dados** no mesmo lugar.

---

## Aula 05 · Linhagem de dados na prática

### 1. Funcionalidades da Open Metadata

#### Como acessar o ambiente de testes (Sandbox)
- Acesse o GitHub da OpenMetadata (`https://github.com/open-metadata/OpenMetadata`), role até **"Try Our Sandbox"** e entre em `https://sandbox.open-metadata.org/` (login com Google, sem precisar instalar nada).
- No menu lateral esquerdo (**Explore**), você pode buscar qualquer tabela — no curso usamos a tabela `customers_clean` (`RedshiftProd / dev / demo_dbt_jaffle / customers_clean`, da área *Accounting*).

#### Principais abas de um ativo de dados no OpenMetadata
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
   - Onde visualizamos a linhagem de dados (tema das próximas aulas).
7. **Custom Properties (Propriedades Customizadas):**
   - Campos adicionais personalizados pela organização para registrar metadados específicos do negócio.

---

### 2. Linhagem de dados na Open Metadata

#### Como ler o grafo de linhagem (Esquerda vs. Direita)
Na aba **Lineage** de um ativo de dados (como a tabela `customers_clean`), o fluxo é representado visualmente por caixas/retângulos conectados por linhas de direção:
- **À esquerda (Upstream / Origens):** tudo aquilo de onde a base **vem** ou de que ela **depende** para existir (fontes brutas, tabelas intermediárias, eventos/tópicos).
- **À direita (Downstream / Descendência):** tudo aquilo que é **gerado** ou **depende** daquela base (outras tabelas, visões, *dashboards* de BI, relatórios, modelos de *machine learning*).

> **Dica de navegação:** Use o *zoom* do navegador ou da tela para enxergar o panorama completo ou focar em um nó específico. Clique em **Columns** (ou **Fields**, no caso de *schemas* como Kafka) dentro de um retângulo para expandir ou recolher os campos.

#### Rastreando a origem dos dados (olhando para a esquerda)
Na análise de `customers_clean`, a linhagem evidencia que uma base aparentemente simples depende de várias camadas e fontes anteriores:
1. **Origem direta via evento/streaming:** A base recebe dados ligados a um esquema de eventos no Kafka (`sample_kafka` / `json_schema_record`), que contém campos como primeiro nome, último nome e outros atributos (nem todos necessariamente mantidos na tabela final).
2. **Bases intermediárias e transformações:** Clicando nas conexões e seguindo para a esquerda, aparecem tabelas intermediárias como `customers` (com métricas de compras, como primeira compra, compra mais recente e quantidade de compras) e `New Orders` (com detalhes de pedidos).
3. **Camadas anteriores (*raw* e *staging*):** Afastando o *zoom*, é possível enxergar a cadeia desde bases mais brutas e de estágio — como `raw_customers`, `raw_orders`, `raw_payments`, além de `stg_orders`, `stg_payments` e `Company official footage` — passando por transformações, agregações e junções até compor as bases que alimentam `customers_clean`.

#### Linhagem no nível de coluna e detalhes da conexão (*Edge information*)
- Ao expandir **Columns** em `customers_clean`, surgem linhas conectando colunas específicas às suas origens à esquerda (por exemplo, rastreando a coluna `First Name` até a base `customers`).
- Ao clicar na linha de conexão de uma coluna, o painel lateral direito exibe a aba **Edge information**, mostrando detalhes das transformações que originaram aquele dado.

#### Rastreando a descendência / impacto (olhando para a direita)
Olhar para a direita responde à pergunta: *"Se esta base mudar ou quebrar, o que é impactado?"*
- A partir de `customers_clean`, o grafo mostra conexões com ferramentas e produtos de BI, como **Looker** (`Customers dashboard`) e **PowerBIRedshift** (`PowerBIRedshift`).
- Essas relações se desdobram em outras bases e painéis — incluindo painéis no **Tableau** (como *Superstore*, com colunas como *Order Details*, e *Sales Commission*, com métricas de vendas) e análises de engajamento.
- **Aplicação prática:** Isso deixa visível como ativos analíticos, *dashboards* e outros produtos de dados são interconectados — tornando a linhagem indispensável para análise de impacto antes de alterar um esquema ou investigar a causa raiz de um número divergente.









