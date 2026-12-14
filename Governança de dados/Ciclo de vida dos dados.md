# Governança de dados: ciclo de vida dos dados (Alura)

> **Objetivo destas anotações:** ser um guia prático de consulta. Quem ler deve conseguir entender os conceitos e aplicar as decisões de cada fase mesmo sem ter assistido às aulas.

## Como usar este documento

Para cada tema, siga sempre esta ordem:

1. **Objetivo** — o que você vai conseguir fazer ao final.
2. **Antes de começar** — o que precisa estar claro antes da fase.
3. **Passo a passo** — o procedimento/decisão na prática, na ordem em que deve acontecer (este é um curso conceitual: onde não há código, o passo a passo é o processo).
4. **Código** — comandos prontos para copiar e adaptar, quando houver.
5. **Resultado esperado** — como confirmar que a fase foi bem feita.
6. **Erros comuns** — o que verificar quando algo não funcionar.
7. **Checklist** — marque somente depois de aplicar, não apenas de assistir.

> **Regra de ouro:** conceito sem prática vira só leitura. Ao terminar cada tema, pegue uma base de dados real (do trabalho ou de estudo) e responda às perguntas daquela fase para ela.

## Progresso do curso

O guia está organizado por tema, na ordem das aulas oficiais do curso (listadas abaixo da tabela).

| Tema | Assunto | Status |
|---|---|---|
| 01 | Por que estudar o ciclo de vida + características fundamentais dos dados | Anotado |
| 02 | Coleta de dados | Anotado |
| 03 | Armazenamento de dados | Anotado |
| 04 | Recuperação de dados | Anotado |
| 05 | Uso dos dados | Anotado |
| 06 | Descarte de dados | Anotado |
| 07 | Exemplo de ponta a ponta: uma compra online | Anotado |
| 08 | Benefícios: qualidade, custos, usabilidade, conformidade e accountability | Anotado |
| 09 | Objetivo final: do Big Data ao Good/Smart Data | Anotado |

> **Aulas oficiais do curso:** 01 Estudando ciclo de vida; 02 O ciclo de vida dos dados; 03 Exemplo de ponta a ponta; 04 Porque gerir dados com ciclo de vida?; 05 Objetivos do ciclo de vida dos dados (Good/Smart Data). Os temas acima seguem essa ordem.

## O contexto do curso

- **Área:** governança de dados — as regras, responsabilidades e processos para gerir os dados de uma organização.
- **Ideia central:** todo dado passa por fases — **coleta → armazenamento → recuperação → uso → descarte** — e em cada fase mudam as características, as preocupações, os atores e as competências necessárias.
- **Exemplo que acompanha as fases:** um professor/pesquisador universitário coletando dados sobre intenção de compra de uma garrafa (preço ideal, pechincha, valor caro).
- **Exemplo de ponta a ponta (Tema 07):** uma compra online de um tênis de corrida, do clique até o descarte dos dados de comportamento.
- **Meta final:** sair do **Big Data** (muito dado, difícil de achar e de confiar) para o **Good/Smart Data** (dado de qualidade, fácil de encontrar, acessar, interpretar e combinar).

### As cinco fases, em uma frase cada

| Fase | O que acontece | Pergunta-guia |
|---|---|---|
| **Coleta** | A organização começa a interagir com a informação | Quais dados são necessários — e temos o direito de coletá-los? |
| **Armazenamento** | Os dados são guardados com segurança e estrutura | Onde e como guardar, com qual custo e risco? |
| **Recuperação** | Quem precisa do dado localiza e obtém acesso | O dado existe? Quem autoriza o acesso, para qual finalidade? |
| **Uso** | O dado é transformado e gera valor | Qual é o objetivo — e é ético usar para esse fim? |
| **Descarte** | O dado é expurgado ou o ciclo recomeça | A finalidade acabou? Dá para excluir todas as cópias sem quebrar nada? |

---

## Tema 01 · Por que estudar o ciclo de vida + características fundamentais dos dados

### Objetivo

Entender por que os dados têm fases, e reconhecer as três características que explicam quase todas as decisões de governança: dados são **ativos**, **contextuais** e **temporais**.

### Antes de começar

- Nenhuma ferramenta é necessária. Só a disposição de olhar para um dado e perguntar: "em que fase da vida ele está, e quem se preocupa com ele agora?"

### Passo a passo

**Passo 1 — Liste as preocupações que surgem ao lidar com dados numa organização**

1. Quais dados são importantes?
2. Como serão armazenados?
3. Quem pode acessá-los?
4. Como e para que serão usados?

Essas preocupações exigem **profissionais e competências variadas** — nenhuma pessoa resolve todas. Estudar o ciclo de vida ajuda a identificar todas essas necessidades e características, fase a fase.

**Passo 2 — Use a analogia da biologia**

O ciclo de vida da borboleta é o exemplo da aula:

- **Larva:** foco em consumir folhas e angariar nutrientes.
- **Casulo:** foco na metamorfose.
- **Borboleta:** foco em buscar néctar e acasalamento.

Em cada fase, **características e preocupações são diferentes**. Com dados é igual: o que importa na coleta (legalidade, necessidade) não é o que importa no descarte (expurgo completo, LGPD).

**Passo 3 — Entenda a importância estratégica e operacional**

- **Estratégica:** facilita identificar os **atores e capacidades** envolvidos em cada etapa.
- **Operacional:** desenvolve uma **visão sistêmica** em quem foca em apenas uma etapa, e melhora a percepção de como o trabalho individual contribui para a gestão completa dos dados, da coleta ao descarte.

**Passo 4 — Fixe o que são dados e suas três características**

Dados são uma **coletânea de registros**, físicos (como revistas) ou digitais (como bases de dados do IBGE).

1. **Dados são ativos.** São um ativo valioso porque permitem extrair valor. Diferente de dinheiro ou petróleo, **dados não são consumidos após o uso**: podem ser utilizados múltiplas vezes — é isso que permite um ciclo de vida contínuo.
2. **Dados são contextuais.** O significado depende do contexto. Exemplo: "1958, 1962, 1970, 1994, 2002" não significa muito isoladamente; com o contexto "anos em que a seleção brasileira ganhou a Copa do Mundo", ganha significado.
3. **Dados são temporais**, de duas formas:
   - **Disponibilidade:** só geram valor se estiverem disponíveis quando necessários. Se dados do IBGE sobre a população não forem divulgados por meses, perdem valor para um relatório mensal.
   - **Relevância:** a utilidade pode ser limitada por um recorte temporal. Dados de times da Copa do Mundo de 1966 para trás podem não ser relevantes se o interesse é apenas a partir de 1966.

### Resultado esperado

Você consegue olhar para qualquer base e dizer em que fase ela está, quem são os atores daquela fase e quais das três características (ativo, contextual, temporal) mais pesam nas decisões sobre ela.

### Erros comuns

- **Tratar dado como se fosse consumível** (como dinheiro): ele pode ser reusado muitas vezes — o problema costuma ser o contrário, acumular sem descartar.
- **Usar o número sem o contexto:** o mesmo valor muda de significado conforme a definição, a fonte e o recorte. Sem contexto registrado, o dado vira ruído.
- **Ignorar a temporalidade:** dado certo na hora errada (atrasado) ou fora do recorte relevante não gera valor, mesmo estando "correto".

### Checklist

- [ ] Sei listar as cinco fases na ordem: coleta, armazenamento, recuperação, uso e descarte.
- [ ] Sei explicar a analogia da borboleta e o que muda entre fases.
- [ ] Sei dar um exemplo próprio de dado como ativo, como contextual e como temporal.

---

## Tema 02 · Coleta de dados: o início do ciclo de vida

### Objetivo

Conduzir a primeira fase do ciclo: decidir **o que** coletar, **como** coletar e se existe **direito** de coletar — antes de qualquer pipeline existir.

### Antes de começar

- Uma demanda real: alguém (pessoa ou sistema) que precisa dos dados.
- Clareza sobre a finalidade: para que os dados serão usados depois (isso volta na recuperação, no uso e no descarte).

### Passo a passo

**Passo 1 — Entenda o ponto de partida com o exemplo do curso**

A coleta é a **primeira fase**, onde as organizações começam a interagir com as informações. Exemplo prático: pesquisadores de universidade coletam dados sobre **intenção de compra de um produto (uma garrafa)**, perguntando sobre preço ideal, pechincha e valor caro.

**Passo 2 — Identifique os atores**

- **Demandante:** pessoa ou sistema que solicita e necessita dos dados (o professor na pesquisa, ou um sistema que precisa ser alimentado).
- **Governança de dados:** garante que a coleta esteja em conformidade com regulamentações e políticas.

**Passo 3 — Identifique os departamentos envolvidos**

- **Engenharia de dados:** cria os pipelines (fluxos) para coletar os dados.
- **Modelagem de dados:** define como os dados serão representados (visual ou em sistemas).

**Passo 4 — Escolha a forma de coleta (competências)**

- **ETL** (Extract, Transform, Load): extrair, transformar e carregar.
- **ELT** (Extract, Load, Transform): extrair, carregar e transformar.

São métodos, principalmente automatizados, para extrair dados e armazená-los na organização. A diferença é **onde** a transformação acontece: antes de carregar (ETL) ou depois, já dentro do destino (ELT).

**Passo 5 — Responda às perguntas essenciais da coleta**

1. Quais dados são **realmente necessários**?
2. Como esses dados serão coletados (métodos, ferramentas)?
3. Existe o **direito** de coletar esses dados (legalidade, regulamentação)?

### Resultado esperado

Uma coleta justificada: só o dado necessário, com método definido, finalidade clara e base legal/conformidade verificada pela governança — não um "coleta tudo, depois a gente vê".

### Erros comuns

- **Coletar por precaução** ("um dia pode servir"): cada dado coletado gera custo de armazenamento, risco de privacidade e obrigação de descarte.
- **Pular a pergunta do direito de coletar:** coletar dado pessoal sem finalidade e base legal cria problema de LGPD que nenhuma etapa posterior conserta.
- **Começar pelo pipeline** antes de definir o que é necessário e como será representado (modelagem).

### Checklist

- [ ] Sei quem é o demandante e qual é a finalidade da coleta.
- [ ] Respondi às três perguntas essenciais (necessidade, método, direito).
- [ ] Sei diferenciar ETL de ELT e dizer onde a transformação acontece em cada um.

> **ETL × ELT no curso:** ETL transforma antes de carregar, indicado quando o destino exige o dado já formatado/modelado; ELT carrega primeiro e transforma no destino, mais flexível para exploração e novos usos. O curso não nomeia ferramentas de coleta/ETL/ELT.

---

## Tema 03 · Armazenamento de dados

### Objetivo

Depois de coletar, guardar os dados na infraestrutura correta, com segurança, estrutura e custo sob controle — de um jeito que eles possam ser **encontrados e acessados depois**.

### Antes de começar

- Dados coletados (Tema 02) e o tipo de cada dado conhecido.
- Noção de sensibilidade: quais dados têm maior nível de privacidade (e, portanto, maior risco).

### Passo a passo

**Passo 1 — Identifique quem responde pelo armazenamento**

- Pessoas da organização que garantem **segurança e integridade** dos dados.
- **Governança de dados.**
- **Responsabilidade compartilhada:** provedores de nuvem (parcial) ou time de infraestrutura (on-premises).
- Times de **modelagem, engenharia de dados** e responsáveis por **data lake**.

**Passo 2 — Reúna os departamentos-chave**

Engenharia de dados, modelagem de dados, **segurança da informação** e **arquitetura de dados** colaboram para criar um ambiente de armazenamento **seguro, eficiente e confiável**.

**Passo 3 — Aplique as competências essenciais**

1. Manter os dados armazenados **seguros**.
2. Armazenar na **infraestrutura correta e confiável para o tipo de dado** (nem todo dado pede o mesmo tipo de armazenamento).

**Passo 4 — Responda às perguntas importantes do armazenamento**

1. Qual é o **tipo** de dado a ser armazenado?
2. Quais são os tipos possíveis de armazenamento para esse dado (banco relacional, não relacional, arquivo)?
3. Como será a **estrutura física e lógica** dos dados?
4. Qual é o **custo** de armazenamento?
5. Quais são os **riscos** associados? (Todos os dados apresentam riscos; alguns, com maior nível de privacidade, têm risco maior.)
6. Os dados serão **facilmente buscados e acessados** no futuro?

### Resultado esperado

Dados guardados em estrutura pensada para o tipo e para o uso futuro, com responsáveis definidos, custo conhecido e risco avaliado — não um depósito onde ninguém acha nada depois.

### Erros comuns

- **Guardar sem pensar na busca futura:** armazenamento que não permite localizar/recuperar o dado transforma a fase seguinte (recuperação) num garimpo.
- **Um tipo de armazenamento para tudo:** dado estruturado, semiestruturado e arquivo têm infraestruturas adequadas diferentes.
- **Esquecer custo e risco na decisão:** armazenamento "barato" de dado sensível, sem segurança, sai caro no vazamento; e dado guardado para sempre acumula custo (Tema 08).

### Checklist

- [ ] Sei quem são os responsáveis (incluindo a parte do provedor de nuvem, se houver).
- [ ] Respondi às seis perguntas do armazenamento para a base em questão.
- [ ] O tipo de armazenamento escolhido combina com o tipo de dado.

> **Escolha do armazenamento no curso:** as categorias citadas são arquivo/pasta, banco relacional, banco não relacional/documentos e data lake, sem produtos comerciais específicos. Critérios: volume, estrutura, velocidade de acesso, complexidade das relações, custo, escalabilidade, segurança/conformidade, uso transacional × analítico e nuvem × on-premises.

---

## Tema 04 · Recuperação de dados

### Objetivo

Localizar um dado que já existe e obter acesso a ele do jeito certo: com permissão do owner, finalidade definida e prazo — a fase onde a governança mais aparece como mediadora.

### Antes de começar

- Saber **o que** você procura (quais dados específicos).
- Uma finalidade declarada para o acesso (importante para conformidade com a LGPD).

### Passo a passo

A recuperação é a **terceira etapa**, após coleta e armazenamento. Ela é complexa e exige considerar muitos fatores — por isso é uma etapa muito relevante do ciclo.

**Passo 1 — Reconheça os dois cenários**

- **Simples:** um professor acessando dados de pesquisa no próprio computador. A recuperação é direta: ele é o proprietário e os dados estão no dispositivo dele.
- **Complexo (empresarial):** uma equipe de marketing buscando a **média de idade de clientes** da marca. Desafio: os dados pertencem ao departamento de vendas. Ação necessária: **solicitar acesso** à base de clientes do departamento de vendas.

**Passo 2 — Verifique os dois aspectos cruciais**

1. **Localização:** o dado que se deseja recuperar realmente existe? Onde?
2. **Acesso/direito:** há permissão para acessá-lo? Se o dado não for seu, o acesso precisa ser concedido.

**Passo 3 — Identifique os atores**

- **Pessoa interessada:** quem precisa do dado (ex.: departamento de marketing).
- **Pessoa anuente (owner do dado):** o responsável por permitir ou negar o acesso (ex.: departamento de vendas).
- **Governança de dados:** mediadora entre a interessada e a dona do dado, garantindo que o processo ocorra de forma adequada.

Departamentos envolvidos: o departamento ao qual o dado pertence (Vendas) e o que solicita (Marketing).

**Passo 4 — Domine as competências da fase**

- **Extração de dados:** habilidades técnicas para extrair usando **APIs, SQL** ou outras linguagens de programação.
- **Duplicação de dados:** criar cópias quando o acesso direto não é permitido e é necessário trabalhar com uma réplica.

**Passo 5 — Responda às perguntas essenciais da recuperação**

1. Quais dados específicos serão recuperados?
2. O acesso será **direto ou indireto** (ex.: via API)?
3. Há necessidade de **replicar** os dados (criar cópias)?
4. Quem terá permissão (apenas o solicitante ou toda a equipe)?
5. O acesso será **pontual** (estudo único) ou **contínuo** (mensal, por exemplo)?
6. Qual é a **finalidade** do acesso (conformidade com a LGPD)?
7. **Por quanto tempo** o acesso será permitido?
8. Quais são os **riscos** envolvidos na recuperação?

### Resultado esperado

Acesso concedido (ou negado) pelo owner, com finalidade, escopo de pessoas e prazo registrados — e a extração feita pelo caminho combinado (direto, API ou cópia), sem atalhos por fora do processo.

### Erros comuns

- **Pedir "a base inteira"** sem especificar quais dados: aumenta risco e chance de negativa.
- **Acesso sem prazo:** permissão concedida para um estudo único que continua valendo para sempre.
- **Cópia esquecida:** replicar o dado para trabalhar e nunca descartar a réplica — ela vira uma base sombra fora da governança (e o descarte do Tema 06 precisa caçá-la).
- **Finalidade vaga:** "para análises" não sustenta conformidade com a LGPD; a finalidade precisa ser concreta.

### Checklist

- [ ] Confirmei que o dado existe e quem é o owner.
- [ ] Respondi às oito perguntas essenciais antes de solicitar.
- [ ] Finalidade, pessoas autorizadas e prazo do acesso estão registrados.

> **Solicitação formal de acesso no curso:** localizar o conjunto no catálogo de dados (exemplos citados: OpenMetadata e Apache Atlas), solicitar ao Data Owner preenchendo formulário com finalidade/uso e perfil/nível necessário, obter a aprovação do owner e usar acesso limitado, temporário e revogável. O curso não define SLA/prazo de resposta.

---

## Tema 05 · Uso dos dados

### Objetivo

Transformar o dado recuperado em resposta para uma questão de negócio — com técnica, em tempo hábil e com ética.

### Antes de começar

- Acesso obtido na recuperação (Tema 04), com finalidade definida.
- Uma pergunta de negócio clara para responder.

### Passo a passo

**Passo 1 — Veja o exemplo do professor**

Com os dados da pesquisa da garrafa já coletados, armazenados e recuperados:

- **Transformação:** áudios transcritos para texto.
- **Análise:** sumarização em Excel e aplicação de algoritmo de **análise de sentimento** (positivo/negativo) sobre os comentários da garrafa.

**Passo 2 — Identifique atores e departamentos**

- **Atores:** analistas de dados, cientistas de dados, analistas de negócio, pesquisadores — qualquer pessoa que extraia valor dos dados.
- **Departamentos:** todos os que envolvem os atores mencionados.

**Passo 3 — Aplique as competências essenciais**

1. **Conhecimento técnico:** transformar dados e torná-los usáveis.
2. **Capacidade de resposta:** usar dados para responder a questões de negócio.
3. **Temporalidade:** realizar as tarefas em tempo hábil — o relatório do mês anterior não pode ser entregue daqui a seis meses (lembre: dado é temporal, Tema 01).

**Passo 4 — Responda às perguntas cruciais do uso**

1. Qual é o **objetivo**?
2. O que se espera **extrair** dos dados?
3. Os dados atuais são **suficientes** ou é preciso combiná-los com outras bases?
4. É **ético** usar os dados para o fim desejado?

### Resultado esperado

Uma resposta (relatório, análise, decisão) entregue no prazo, a partir de dados suficientes — combinando bases quando necessário — e com uso compatível com a finalidade e com a ética.

### Erros comuns

- **Começar pela ferramenta, não pela pergunta:** transformar e analisar sem objetivo definido gera trabalho que não responde nada.
- **Usar para fim diferente do autorizado:** o acesso foi concedido para uma finalidade (Tema 04); reaproveitar para outra sem nova anuência quebra a conformidade.
- **Entregar tarde:** análise correta fora do prazo de decisão tem valor próximo de zero.
- **Não reportar problema de qualidade encontrado no uso:** quem usa é quem mais detecta erro específico do negócio (Tema 08) — reporte à governança ou ao owner.

### Checklist

- [ ] Objetivo e pergunta de negócio escritos antes de transformar qualquer dado.
- [ ] Avaliei se preciso combinar outras bases (e, se sim, voltei à recuperação para pedir acesso).
- [ ] O uso é ético e compatível com a finalidade autorizada.
- [ ] Prazo de entrega compatível com a decisão que o dado apoia.

---

## Tema 06 · Descarte de dados

### Objetivo

Encerrar o ciclo (ou reiniciá-lo) expurgando de fato os dados cuja finalidade acabou — todas as cópias, sem quebrar processos que dependem deles.

### Antes de começar

- Saber qual finalidade justificava a existência do dado e se ela já foi cumprida.
- Mapa de onde o dado vive: base principal **e cópias** (réplicas da recuperação, planilhas baixadas, backups).

### Passo a passo

Após coleta, armazenamento, recuperação e uso, os dados podem ser **descartados ou reiniciar o ciclo**. O descarte parece simples, mas envolve considerações importantes — é uma fase delicada, que exige processo bem definido para expurgar, notificar usuários e liberar os owners da responsabilidade.

**Passo 1 — Verifique a obrigação legal e de governança**

- **Privacidade de dados:** a **LGPD** exige que os dados sejam mantidos apenas pelo tempo necessário para sua finalidade. Cumprida a finalidade, o descarte é **mandatório**.
- **Governança de dados:** define os processos padronizados para o descarte definitivo e o expurgo dos dados da organização.

**Passo 2 — Envolva os departamentos certos**

- **Infraestrutura de TI:** sabe como realizar o expurgo efetivo.
- **Área de armazenamento:** precisa ser notificada sobre o descarte, pois a responsabilidade pelos dados cessa quando eles são expurgados.

**Passo 3 — Garanta a competência-chave: exclusão efetiva**

Excluir de fato todos os dados necessários é crucial — e mais complexa do que parece.

> **Descarte × lixeira:** jogar dados na lixeira **não garante** a exclusão definitiva, nem em computadores pessoais nem em ambientes organizacionais.

**Passo 4 — Responda às questões de reflexão antes de excluir**

1. Quais dados serão excluídos: **todos** ou apenas um período específico?
2. Como garantir que **todas as cópias** dos dados na instituição sejam excluídas?
3. Existem **processos que dependem** desses dados e podem ser impactados ou "quebrar" com a exclusão?

### Resultado esperado

Dado expurgado de todas as cópias conhecidas, usuários e área de armazenamento notificados, owner liberado da responsabilidade — e nenhum processo quebrado sem aviso.

### Erros comuns

- **Confundir lixeira com expurgo:** o dado continua existindo (e continua sendo responsabilidade da organização).
- **Excluir a base principal e esquecer as cópias:** réplicas, downloads em .csv e backups mantêm o dado vivo fora do radar.
- **Excluir sem checar dependências:** relatórios e ferramentas de BI quebram de surpresa (o Tema 07 mostra a conversa prévia com a área dona).
- **Guardar "por garantia" dado pessoal sem finalidade:** viola a LGPD e ainda custa armazenamento.

### Checklist

- [ ] Finalidade cumprida ou obrigação de descarte confirmada.
- [ ] Todas as cópias mapeadas (principal, réplicas, arquivos, backups).
- [ ] Dependências verificadas com as áreas que usam o dado.
- [ ] Expurgo efetivo executado e áreas notificadas.

> **Retenção e expurgo no curso:** não há prazos numéricos nem tabela de retenção legal — decide-se por valor do dado, exigência legal/regulatória/contratual, custo de manter e risco. Métodos: excluir, arquivar, anonimizar/pseudonimizar e destruir a mídia. Atenção: cópias/backups podem continuar existindo após a exclusão principal; havendo investigação ou litígio, a exclusão deve ser suspensa (retenção legal).

---

## Tema 07 · Exemplo de ponta a ponta: uma compra online

### Objetivo

Acompanhar um mesmo dado atravessando as cinco fases — coleta, armazenamento, recuperação, uso e descarte — no cenário de uma **compra online de um tênis de corrida**, para enxergar o ciclo inteiro funcionando junto.

### Antes de começar

- Os Temas 02 a 06 lidos: aqui cada fase reaparece aplicada ao mesmo caso.
- Noções básicas de SQL para acompanhar as tabelas (o código é o das anotações originais).

### Passo a passo

**Passo 1 — Coleta: a compra dispara a geração de dados**

Uma compra online origina duas categorias de dados:

*Dados diretamente relacionados à transação* (fundamentais para a operação, da separação do produto à entrega):

- Item adquirido
- Tamanho
- Nome do produto
- Marca
- Endereço de entrega
- Valor do frete
- Quantidade em estoque após a compra

*Dados de comportamento do consumidor* (valiosos para marketing e análise de comportamento, tendências e recomendações):

- Intervalo de tempo entre adicionar um item ao carrinho e finalizar a compra.
- Padrões de navegação após colocar um item no carrinho (visualização de outros produtos, saída da página).

A compra é o evento que dispara a geração; o ponto em que os dados são coletados é a **etapa inicial do ciclo de vida**.

**Passo 2 — Armazenamento: escolher a forma e modelar as tabelas**

Formas de armazenamento consideradas:

- **Arquivo CSV:** formato simples para dados tabulares.
- **Banco de dados relacional:** ideal para dados com estrutura bem definida, como os de compra.
- **Banco de dados não relacional:** para dados com estrutura mais flexível.

A estrutura proposta usa banco relacional, com três tabelas principais:

- **PEDIDOS** — `Id_pedido` (identificador único), `Id_item1`, `Id_item2`, `Id_item3` (itens comprados), `endereco` (entrega), `data_compra`, `Id_cliente`.
- **CLIENTES** — `Id_cliente` (identificador único, ex.: CPF), `nome`, `e-mail`, `endereco` (padrão cadastrado), `data_nascimento`.
- **COMPORTAMENTO** — `Id_comp`, `tempo_do_item_no_carrinho`, `itens_abertos_antes_da_compra`, `cliente_saiu_do_site_durante_navegacao`, `cliques_para_compra`, `Id_item`, `Id_cliente`.

**Passo 3 — Definir os owners de cada base**

Cada base deve ter um proprietário responsável pela qualidade e pelo acesso:

- **Time de Operações:** proprietário de PEDIDOS e CLIENTES.
- **Equipe de Marketing:** proprietária de COMPORTAMENTO.

Isso conclui a etapa de armazenamento.

**Passo 4 — Recuperação: localizar, pedir acesso, extrair**

*Localizando e obtendo acesso:*

1. **Catálogo de dados:** repositório central de metadados com informações sobre os ativos de dados da empresa — é a primeira ferramenta para localizar bases. Para um estudo de comportamento de compras, busca-se por bases de "clientes" e "comportamento de compras" no catálogo.
2. **Identificação de responsáveis:** localizado o dado, identificar o **owner**, pois só ele pode conceder acesso.
3. **Conformidade com a LGPD:** para dados pessoais (compra e clientes), definir a finalidade — no exemplo, "realizar um estudo do comportamento dos clientes".

*Obtendo a posse:*

1. **Solicitação de acesso:** após a anuência do owner, o acesso é solicitado e liberado.
2. **Extração:** com a permissão, extrair via **API** ou **duplicando os dados e baixando uma planilha .csv** — no exemplo, download de planilhas .csv com informações de compra e de comportamento, após a anuência.

**Passo 5 — Uso: perfil de compra por faixa etária**

Objetivo principal: entender o perfil de compra de pessoas **entre 20 e 40 anos**, usando COMPORTAMENTO e CLIENTES.

1. **Junção de tabelas:** unir COMPORTAMENTO com CLIENTES pela coluna comum `Id_cliente`.
2. **Seleção de colunas:** focar no relevante — quantidade de cliques (do carrinho à finalização) e idade.
3. **Transformação:** a idade não está disponível diretamente; ela é calculada a partir de `data_nascimento`. Processo: selecionar colunas, criar cálculos (idade) e unir as tabelas numa única base de estudo.
4. **Visualização:** comparar cliques × idade em ferramenta de BI, como o **Power BI**, em relatórios interativos.
5. **Valor extraído:** a análise revelou que a quantidade de cliques **depende da idade, sendo maior em pessoas mais velhas**. Aplicação prática: moldar o site e as estratégias de vendas para reduzir os cliques após adicionar ao carrinho — fazer as pessoas comprarem mais rapidamente, gerando valor para a empresa.

**Passo 6 — Descarte: decidir entre manter ou expurgar**

Após o uso, duas possibilidades: **retornar o dado** (manter armazenado por mais tempo) ou **descartar** (remover permanentemente).

Motivos para descartar:

- Os dados não fazem mais sentido para a organização.
- Regulações exigem (LGPD, para dados pessoais).
- Os dados não são mais usados e o armazenamento gera custos.

Aplicando ao caso: dados de comportamento de compra são **dados pessoais** e, pela LGPD, só devem existir enquanto a finalidade é cumprida. Se a finalidade foi cumprida e os dados perderam relevância (ex.: o site mudou e os dados antigos não refletem o comportamento atual), devem ser descartados. O processo:

1. **Conversar com o time de marketing** (dono dos dados de comportamento): verificar se eles ou outras áreas ainda usam os dados em relatórios ou ferramentas de BI.
2. **Fase de expurgo:** sem dependências, excluir. Com dependências, identificar se as ferramentas ainda são relevantes ou se podem usar outra fonte.
3. **Excluir os dados**, garantindo conformidade com a LGPD sem quebrar processos internos.

O descarte conclui o ciclo completo: coleta, armazenamento, recuperação, uso e descarte.

### Código

As três tabelas do armazenamento, como anotadas (corrigida a vírgula sobrando antes do `)` em PEDIDOS e CLIENTES, que quebraria a execução):

```sql
CREATE TABLE PEDIDOS (
    Id_pedido int PRIMARY KEY,
    Id_item1 int,
    Id_item2 int,
    Id_item3 int,
    endereco varchar(255),
    data_compra date,
    Id_cliente int
);

CREATE TABLE CLIENTES (
    Id_cliente int PRIMARY KEY,
    nome varchar(255),
    email varchar(255),
    endereco varchar(255),
    data_nascimento date
);

CREATE TABLE COMPORTAMENTO (
    Id_comp int PRIMARY KEY,
    tempo_do_item_no_carrinho int,
    itens_abertos_antes_da_compra int,
    cliente_saiu_do_site_durante_navegacao int,
    cliques_para_compra int,
    Id_item int,
    Id_cliente int
);
```

Os IDs (`Id_pedido`, `Id_cliente`, `Id_item`) permitem as ligações entre as tabelas, mantendo a integridade dos dados — é o `Id_cliente` comum que viabiliza a junção do Passo 5.

### Resultado esperado

Você consegue narrar o ciclo inteiro de um dado real: onde ele nasce, onde mora, quem é o owner, como alguém pede acesso, que valor ele gera e quando/como ele morre.

### Erros comuns

- **Modelar sem owner:** tabela sem proprietário vira terra de ninguém — ninguém autoriza acesso nem responde pela qualidade.
- **Pular o catálogo e sair perguntando de setor em setor:** é exatamente o cenário "Big Data" do Tema 09.
- **Extrair dado pessoal sem finalidade registrada:** o estudo de comportamento só é legítimo porque a finalidade foi definida e o owner anuiu.
- **Descartar sem conversar com a área dona:** o expurgo quebra relatório/BI de outra equipe.

### Checklist

- [ ] Sei separar dados de transação de dados de comportamento no exemplo.
- [ ] Sei dizer o owner de cada uma das três tabelas e por quê.
- [ ] Sei reproduzir o caminho de recuperação: catálogo → owner → finalidade → anuência → extração.
- [ ] Sei explicar o achado do uso (cliques × idade) e a decisão de descarte.

> **Junção/idade no curso:** o exemplo é conceitual, sem código SQL — juntar comportamento e cadastro pelo identificador do cliente, derivar a idade da data de nascimento, filtrar a faixa de 20 a 40 anos, contar cliques até a finalização e montar o relatório.

---

## Tema 08 · Benefícios do ciclo de vida: qualidade, custos, usabilidade, conformidade e accountability

### Objetivo

Entender o que a organização ganha ao gerir dados pelo ciclo de vida — quatro benefícios que justificam o esforço de governança.

### Antes de começar

- As cinco fases claras (Temas 02 a 06): cada benefício nasce de uma ou mais fases bem feitas.

### Passo a passo

**Benefício 1 — Qualidade trabalhada em todas as etapas**

- **Consciência e interligação:** ações individuais no ciclo estão interligadas a diversas etapas, departamentos e pessoas; o objetivo é sempre gerar valor a partir dos dados.
- **Melhoria de processos:** a qualidade é preocupação constante em **todas** as etapas, não só numa fase.
- **Qualidade na coleta:** verificações iniciais — identificar valores nulos, detectar valores fora do padrão esperado, gerar gatilhos para **interromper a coleta e corrigir** antes de prosseguir.
- **Qualidade no armazenamento:** ao mover dados para diferentes tecnologias ou bancos, verificar a qualidade na movimentação.
- **Qualidade no uso:** usuários são atores importantes na detecção de problemas, especialmente os específicos do negócio. Exemplo: dados de comportamento indicando **10 mil cliques** entre adicionar ao carrinho e finalizar a compra sinalizam baixa qualidade — não correspondem à ordem de grandeza esperada. Problemas devem ser reportados à governança ou ao owner.

> A qualidade é trabalhada em diversas etapas do ciclo de vida, o que contribui para a melhoria contínua dos processos de gestão de dados.

**Benefício 2 — Controle de custos**

- **Ineficiência do armazenamento:** muitos ativos ficam **inativos**, sem acesso ou atualização por longos períodos (ex.: dados de 3–4 anos atrás, sem atualização há 2–3 anos). Manter dado que não é consumido nem traz valor gera custo desnecessário, mesmo com armazenamento "barato".
- **Papel do descarte:** a etapa de descarte é fundamental para eficiência e redução de custos. Duas alavancas de otimização:
  1. **Mudar o tipo de armazenamento:** dado em nuvem com acesso imediato é mais caro; mover para armazenamento com maior latência/tempo de recuperação reduz custo.
  2. **Descartar dado sem uso:** dados não atualizados nem utilizados são bons candidatos ao descarte.
- **Impacto a longo prazo:** em empresas com muitos anos de mercado, a criação constante de novas bases acumula bases antigas e não utilizadas, com custos significativos — um problema de eficiência. Gerenciar custos é um benefício importante da metodologia do ciclo de vida.

**Benefício 3 — Melhor usabilidade dos dados**

Melhoria de processos (qualidade) e eficiência de custos se somam ao terceiro benefício: **usabilidade**.

- **Menos tempo de preparação:** cientistas de dados gastam menos tempo corrigindo qualidade, porque ela já foi abordada nas etapas anteriores — os dados chegam com nível de qualidade maior.
- **Facilidade de encontrar:** descrições claras e informativas e **tags** (palavras-chave que categorizam e localizam). As tags podem ser geradas **automaticamente na coleta** (buscando palavras frequentes) ou **propostas por usuários** na fase de uso, por quem já conhece a base. Exemplo: para "sapatilhas de atletismo", tags como `Equipamentos esportivos`, `Equipamentos de atletismo`, `Equipamentos específicos`.
- **Ganhos finais:** menos tempo para encontrar os dados + qualidade que permite extrair valor rapidamente = usabilidade geral melhor.

**Benefício 4 — Conformidade e accountability**

- **Conexão com a governança:** o objetivo principal da governança é atingir a **conformidade** — seguir legislações (LGPD para dados pessoais) ou regulamentações de setor (ex.: Banco Central para bancos). O ciclo de vida ajuda ao estabelecer etapas e responsabilidades claras.
- **Segurança na recuperação:** a fase crucial é a recuperação, e o responsável é o **owner**, que garante ou nega acesso de terceiros. Exemplo: um hacker invade o sistema, mas não tem acesso direto a uma base sensível (endereço, CPF, e-mail); precisa pedir acesso ao owner, que nega por finalidade suspeita e usuário não reconhecido — **evita-se o vazamento**.
- **Accountability:** entender por que um erro aconteceu, como mitigá-lo e como evitar que se repita. **Não é sobre apontar culpados** — o foco é melhorar o processo. A **rastreabilidade** do histórico de anuência permite identificar a brecha. Se o acesso fosse concedido indevidamente, as ações possíveis seriam: treinamento melhor para o responsável, substituição do responsável, ou aumento das medidas de segurança de acesso.

**Resumo:** o ciclo de vida é uma ferramenta guia na gestão de dados — garante conformidade e permite accountability.

### Resultado esperado

Você consegue defender a governança com argumentos concretos: qualidade desde a coleta, custo de dado inativo, tempo economizado na preparação e rastreabilidade de quem autorizou o quê.

### Erros comuns

- **Tratar qualidade como tarefa de uma fase só** (geralmente "limpar no final"): o custo de corrigir cresce a cada etapa que o erro atravessa.
- **Achar que armazenamento barato dispensa descarte:** base inativa em volume, por anos, vira custo relevante — e risco, se for dado pessoal.
- **Confundir accountability com caça às bruxas:** sem foco em processo, as pessoas escondem erros em vez de reportá-los.
- **Não registrar a anuência:** sem histórico de quem autorizou, não há rastreabilidade nem accountability.

### Checklist

- [ ] Sei dar um exemplo de verificação de qualidade na coleta, no armazenamento e no uso.
- [ ] Sei explicar as duas alavancas de custo (mudar tipo de armazenamento; descartar sem uso).
- [ ] Sei como tags e descrições melhoram a usabilidade e quando são geradas.
- [ ] Sei diferenciar conformidade de accountability e dar o exemplo do hacker.

---

## Tema 09 · Objetivo do ciclo de vida: do Big Data ao Good/Smart Data

### Objetivo

Fechar o curso com a meta que amarra tudo: transformar o uso de dados na organização, saindo do **Big Data** (grande volume e variedade, pouca confiança) para o **Good/Smart Data** (dados de qualidade e inteligentes).

### Antes de começar

- Os benefícios do Tema 08: o Good Data é o estado em que todos eles aparecem juntos.

### Passo a passo

**Passo 1 — Compare os dois cenários**

*Sem o ciclo de vida (Big Data):*

- Dificuldade para localizar os dados, exigindo conversas com várias pessoas e setores.
- Necessidade de conferir diversas bases para encontrar a correta.
- Gasto de tempo significativo corrigindo problemas de qualidade.
- Fluxo: **localizar dados → olhar base a base → corrigir problemas**.

*Com o ciclo de vida (Good/Smart Data):*

- Facilidade para encontrar os dados, usando recursos como tags.
- Garantia de nível de qualidade, pois a base foi tratada desde a coleta e o armazenamento.
- Fluxo: **localizar com facilidade (tags) → base com nível de qualidade**.

**Passo 2 — Entenda o impacto**

O Good Data torna o uso e a extração de valor muito mais rápidos e eficientes: sai o ambiente desorganizado e abundante, entra o dado fácil de encontrar e com garantias de qualidade. A palavra-chave é **eficiência na extração de valor**.

Alcançar esse estado exige investimento em **pessoas qualificadas, ferramentas e, principalmente, mudança cultural** envolvendo todos na organização — de quem coleta e armazena até proprietários e usuários.

**Passo 3 — Verifique as cinco características do Good/Smart Data**

Para saber se o estado foi alcançado, observe:

1. **Qualidade dos dados:** precisos e refletindo a realidade — fundamental para uso eficiente e rápido.
2. **Facilmente encontrados:** não é difícil localizar a base necessária; ligado à qualidade dos **metadados** (descrição da base, tags etc.).
3. **Facilmente acessados:** é possível identificar responsáveis (owner) e solicitar acesso, concedido para finalidades corretas.
4. **Facilmente interpretáveis:** compreensão clara, com apoio de ferramentas e pessoas:
   - **Profiles (perfis estatísticos):** ajudam a entender comportamento, tipos de dados e colunas.
   - **Data stewards (guardiões de dados):** pessoas com conhecimento profundo das bases, que auxiliam na interpretação técnica ou de negócio.
   - **Pessoas usuárias de dados:** colegas que já trabalham com a base validam usos e interpretações.
5. **Interoperabilidade:** dados facilmente combináveis entre bases. Exemplo: comportamento de compra, clientes e vendas conectados por IDs únicos (ID de comportamento, ID do cliente, ID da compra). Requer boa qualidade de dados e metadados, além de **padronização da arquitetura** (nomes de IDs, referências, modelagem).

**Objetivo final:** alcançar o Good Data — dados mais próximos do negócio e da geração de valor.

### Resultado esperado

Você consegue diagnosticar uma organização (ou uma base) pelas cinco características e dizer o que falta para ela sair do Big Data para o Good Data.

### Erros comuns

- **Confundir volume com valor:** ter muito dado sem qualidade, metadado e owner é o problema, não a solução.
- **Comprar ferramenta sem mudar cultura:** catálogo e tags só funcionam se quem coleta, armazena e usa alimentar o processo.
- **IDs sem padrão entre bases:** sem identificadores consistentes, a interoperabilidade morre e cada junção vira trabalho manual.

### Checklist

- [ ] Sei contrastar o fluxo Big Data com o fluxo Good Data.
- [ ] Sei listar as cinco características do Good/Smart Data de memória.
- [ ] Sei explicar o papel de profiles, data stewards e usuários na interpretabilidade.

> **Fechamento do curso:** não há framework formal nem roteiro de implantação faseado. A orientação é provar o valor comparando antes/depois em custo, eficiência, qualidade, risco/conformidade e geração de valor.

---

## Glossário rápido

| Termo | Significado |
|---|---|
| **Ciclo de vida dos dados** | As fases que um dado atravessa: coleta, armazenamento, recuperação, uso e descarte. |
| **Governança de dados** | Regras, responsabilidades e processos para gerir dados; objetivo principal: conformidade. |
| **Demandante** | Pessoa ou sistema que solicita e necessita dos dados na coleta. |
| **Owner (dono do dado)** | Responsável por uma base: autoriza ou nega acesso e responde pela qualidade. |
| **Pessoa anuente** | Quem concede (anui) o acesso ao dado — na prática, o owner. |
| **ETL / ELT** | Extrair-transformar-carregar / extrair-carregar-transformar; muda onde a transformação acontece. |
| **Catálogo de dados** | Repositório central de metadados para localizar ativos de dados e seus owners. |
| **Metadados** | Dados sobre os dados: descrição, tags, responsável — base da "facilidade de encontrar". |
| **Tags** | Palavras-chave de categorização/localização; geradas na coleta ou propostas por usuários. |
| **Expurgo** | Exclusão definitiva e completa do dado, incluindo cópias — diferente de jogar na lixeira. |
| **LGPD** | Lei Geral de Proteção de Dados: dado pessoal só pelo tempo necessário à finalidade. |
| **Finalidade** | Para que o dado é coletado/acessado; precisa ser concreta para conformidade. |
| **Conformidade** | Seguir legislações e regulamentações aplicáveis (LGPD, Banco Central etc.). |
| **Accountability** | Entender e mitigar erros com rastreabilidade, focando no processo, não em culpados. |
| **Data steward** | Guardião de dados: conhece a base a fundo e ajuda na interpretação. |
| **Profile** | Perfil estatístico que ajuda a entender comportamento, tipos e colunas de uma base. |
| **Interoperabilidade** | Capacidade de combinar bases diferentes, via IDs únicos e padrões. |
| **Big Data** | Grande volume/variedade de dados, difícil de localizar e de confiar. |
| **Good/Smart Data** | Dado de qualidade, fácil de encontrar, acessar, interpretar e combinar. |

## Modelo para as próximas aulas

```markdown
## Tema XX · Nome do tema

### Objetivo
O que você vai conseguir fazer ao final.

### Antes de começar
O que precisa estar claro/pronto antes desta fase.

### Passo a passo
Procedimento/decisão na prática, na ordem em que acontece, com os exemplos da aula.

### Código
Comandos prontos para copiar e adaptar (quando houver).

### Resultado esperado
Como confirmar que a fase foi bem feita.

### Erros comuns
O que verificar quando algo não funcionar.

### Checklist
- [ ] Item verificável 1
- [ ] Item verificável 2
```
