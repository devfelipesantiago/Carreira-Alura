# Governança de dados: garantindo privacidade e proteção de dados para um futuro seguro (Alura)

> **Objetivo destas anotações:** ser um guia prático de consulta e aplicação. Quem ler deve conseguir entender os conceitos e aplicar as técnicas mesmo sem ter assistido às aulas.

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

> ⚠️ **Privacidade nas próprias anotações:** os exemplos de valores (`samples`) neste documento são **fictícios**. Nunca copie nomes, telefones ou e-mails reais de uma base para anotações, prints ou repositórios — é exatamente o tipo de exposição que este curso ensina a evitar.

## Progresso do curso

| Aula | Tema | Status |
|---|---|---|
| 01 | Identificar para proteger | Anotada |
| 02 | Automatizando a identificação de dados pessoais | Anotada |
| 03 | Uso de dados pessoais e LGPD | Anotada |
| 04 | Analisando a conformidade | Anotada |
| 05 | Privacidade por princípio | Anotada |

## O projeto do curso

- **Cenário:** preparar o ambiente de dados de uma **clínica médica** para um novo sistema que dará aos médicos acesso ao histórico de exames dos pacientes.
- **Etapa 1 (Aulas 01–02):** identificar quais bases contêm dados pessoais — primeiro entendendo o que é dado pessoal, depois automatizando a detecção com Python.
- **Etapa 2 (Aulas 03–04):** garantir que o novo sistema esteja em conformidade com a **LGPD** (titularidade, bases legais e finalidade).
- **Etapa 3 (Aula 05):** aplicar **Privacy by Design** — privacidade desde a concepção, não como correção tardia.
- **Base de exemplo das aulas práticas:** uma base pública de autoridades navais (`autoridades_navais.csv`), usada porque dados reais de pacientes não devem ser expostos por questões de privacidade. Arquivos de apoio: `nomes_comuns.txt` e `sobrenomes_comuns.txt` (dicionários de nomes brasileiros).
- **Ferramentas:** Google Colab, Python, pandas e a biblioteca **Data Profiler** (da Capital One).

> **Numeração conferida no curso:** os saltos são tarefas e exercícios, não vídeos faltantes — Aula 01: preparando o ambiente, exercício de PII e “Faça como eu fiz” do profile; Aula 03: projeto da aula anterior, “Para saber mais” de dados sensíveis, exercício de conformidade e mão na massa de concessão de crédito; Aula 05: exercício dos princípios, “Para saber mais”, mão na massa além da LGPD, projeto final e “Para ir mais fundo”.

---

## Aula 01 · Identificar para proteger

### Objetivo

Entender o que são dados pessoais (PII direto e indireto) e dar os primeiros passos com a biblioteca Data Profiler no Google Colab: carregar uma base, gerar o perfil estatístico e ler o relatório de classificação.

### Antes de começar

- Conta Google para acessar o **Google Colab**.
- Arquivos do projeto em mãos: `autoridades_navais.csv`, `nomes_comuns.txt`, `sobrenomes_comuns.txt`.

### Passo a passo

#### Passo 1 — Preparar o ambiente no Colab

Em um cenário de governança de dados, precisamos identificar quais bases contêm dados pessoais. Fazer isso manualmente é inviável em escala, então usamos a biblioteca **Data Profiler** (da Capital One) em Python, dentro do **Google Colab**.

1. **Upload dos arquivos:** na aba **Arquivos** (menu lateral esquerdo), faça upload das bases usadas no projeto (`autoridades_navais.csv`, `nomes_comuns.txt`, `sobrenomes_comuns.txt`).
   - *Atenção:* arquivos enviados para a sessão do Colab são **temporários** e são apagados se o ambiente desconectar ou for encerrado.
2. **Instale a biblioteca** (código abaixo).
3. **Importe as bibliotecas.**

#### Passo 2 — Carregar e explorar os dados

Copie o caminho do arquivo CSV na aba Arquivos e carregue com `pandas`, informando o `encoding='windows-1252'`. Depois confira o formato (`shape`) e as primeiras linhas (`head()`).

#### Passo 3 — Gerar o Profile e o relatório

1. Crie o perfil estatístico dos dados com `Profiler(dados)`.
2. Gere o relatório em formato compacto (`"output_format": "compact"`) para facilitar a leitura.

#### Passo 4 — Ler a estrutura do relatório

- **`global_stats`:** visão geral do dataset (quantidade de linhas/colunas, proporção de nulos, linhas duplicadas, esquema de colunas).
- **`data_stats`:** detalhes por coluna, incluindo:
  - `column_name`: nome da coluna.
  - `data_type`: tipo de dado (ex.: `string`).
  - `data_label`: rótulo classificado pelo modelo de ML pré-treinado (ex.: `UNKNOWN` para `CARGO`, `PHONE_NUMBER` para `TELEFONE`).
  - `samples`: amostras dos valores da coluna (na prática, trate como dado pessoal — não copie para fora do ambiente).

#### Passo 5 — Entender o que são dados pessoais

**Dados pessoais** são quaisquer informações relacionadas a uma pessoa natural que **identificam** ou **permitem identificar** essa pessoa.

Na prática de governança e privacidade, classificamos os dados pessoais em duas categorias (**PII** — *Personal Identifiable Information* / IIP):

1. **PII Direto:** uma única informação já identifica a pessoa diretamente.
   - *Exemplos:* CPF, endereço de e-mail pessoal, número de telefone.
2. **PII Indireto:** informações que, isoladamente, não identificam ninguém, mas **combinadas com o contexto** apontam para uma única pessoa.
   - *Exemplo 1 (RH / pesquisa anônima):* em uma pesquisa interna "anônima" com sexo, raça e cargo, se houver apenas uma mulher de raça amarela em cargo de supervisão na empresa, a combinação desses atributos identifica exatamente quem respondeu.
   - *Exemplo 2 (navegação web):* endereço IP + padrão de navegação + velocidade do mouse + velocidade de digitação permitem reconhecer unicamente o mesmo usuário meses depois.

> **Regra prática — o contexto importa:** nunca avalie uma coluna apenas de forma isolada. Mesmo sem nome ou CPF, se a combinação de atributos de uma tabela permitir singularizar um indivíduo no contexto daquela base, esses dados **são dados pessoais** e precisam de proteção.

### Código

```python
# Passo 1 — instalar (célula do Colab)
!pip install DataProfiler[ml]
```

```python
# Passo 1 — importar
from dataprofiler import Data, Profiler
import pandas as pd
import json
```

```python
# Passo 2 — carregar e explorar
dados = pd.read_csv('/content/autoridades_navais.csv', encoding='windows-1252')
dados.shape  # Retorna (9, 8) -> 9 linhas e 8 colunas
dados.head() # Visualiza as primeiras linhas
```

```python
# Passo 3 — gerar o profile e o relatório compacto
profile = Profiler(dados)

report = profile.report(
    report_options={"output_format": "compact"}
)
report
```

### Resultado esperado

- `dados.shape` retorna `(9, 8)` — 9 linhas e 8 colunas.
- O `report` é um dicionário com `global_stats` e `data_stats`; em `data_stats`, colunas como `TELEFONE` já vêm rotuladas como `PHONE_NUMBER`.

### Erros comuns

- **`ValueError: JAX requires ml_dtypes version 0.5 or newer; installed version is 0.4.1`** — execute `!pip install --upgrade ml_dtypes` antes de criar o `Profiler(dados)`, reinicie o ambiente de execução e rode as células novamente.
- **Arquivo não encontrado ao reler o CSV** — o upload do Colab é temporário; se a sessão desconectou, refaça o upload.
- **Caracteres estranhos nos textos** — faltou o `encoding='windows-1252'` na leitura do CSV.
- **Achar que só CPF/nome é dado pessoal** — PII indireto também é: combinação de atributos que singulariza a pessoa conta como dado pessoal.

### Checklist

- [ ] Subi os 3 arquivos no Colab e instalei o Data Profiler sem erro.
- [ ] Carreguei o CSV e confirmei `shape` = `(9, 8)`.
- [ ] Gerei o `report` compacto e localize `global_stats` e `data_stats`.
- [ ] Sei diferenciar PII direto de PII indireto com um exemplo de cada.

---

## Aula 02 · Automatizando a identificação de dados pessoais

### Objetivo

Automatizar a auditoria de privacidade: extrair a classificação do Data Profiler para um DataFrame, entender por que o modelo falha com nomes em português e complementar com um detector próprio de nomes brasileiros (dicionários + remoção de stopwords + limiar de corte).

### Antes de começar

- Aula 01 concluída: `dados` carregado e `report` gerado no Colab.
- Arquivos `nomes_comuns.txt` e `sobrenomes_comuns.txt` na sessão do Colab.

### Passo a passo

#### Passo 1 — Isolar a classificação em um DataFrame

A biblioteca **Data Profiler** gera estatísticas descritivas e, mais importante para governança e privacidade (como na adequação à LGPD), **classifica automaticamente colunas entre dados pessoais e não pessoais** usando um modelo de Machine Learning pré-treinado.

Em vez de inspecionar manualmente tabela por tabela, extraímos apenas a classificação (`data_label`) e alguns exemplos (`samples`) de cada coluna, a partir de `report['data_stats']`, com uma função auxiliar em pandas (código abaixo) e executamos `results = verifica_dados_pessoais(report)`.

O que cada campo retorna:

- `Coluna` (`column_name`): nome da coluna analisada.
- `Predicao` (`data_label`): rótulo atribuído pelo modelo (ex.: `PHONE_NUMBER`, `EMAIL_ADDRESS`, `UNKNOWN`).
- `Exemplos` (`samples`): amostras dos valores daquela coluna, essenciais para validar se a predição faz sentido.

#### Passo 2 — Interpretar os resultados (e não confiar 100% no modelo)

Ao rodar a função na base de exemplo (cargos, nomes, endereços, telefones e e-mails), o resultado obtido foi — exemplos abaixo são **fictícios**, no mesmo formato dos reais:

| # | Coluna | Predicao | Exemplos (fictícios) | Análise prática |
|---|---|---|---|---|
| 0 | `CARGO` | `UNKNOWN` | `['Chefe do Estado-Maior da Armada', ...]` | Não é dado pessoal. Classificação coerente. |
| 1 | `NOME` | `UNKNOWN` | `['Almirante de Esquadra FULANO DE TAL', ...]` | **Falso negativo!** Contém nome pessoal, mas o modelo errou (provavelmente por causa da patente/título antes do nome). |
| 2 | `OM` | `UNKNOWN` | `['ESTADO-MAIOR DA ARMADA (EMA)', ...]` | Organização Militar (não é dado pessoal). |
| 3 | `ATRIBUIÇÕES DA OM` | `UNKNOWN` | `['O GCM tem o propósito de assistir ao Comanda...']` | Texto descritivo institucional (não é dado pessoal). |
| 4 | `ENDEREÇO` | `UNKNOWN` | `['Ilha das Cobras, s/nº, Centro, Rio de Janeir...']` | Endereço institucional da OM, não de pessoa física. |
| 5 | `TELEFONE` | `PHONE_NUMBER` | `['(21) 0000-0000', ...]` | **Dado pessoal detectado corretamente.** |
| 6 | `ASSISTENTE` | `UNKNOWN` | `['CC (AA) Silva', 'CC Santos', ...]` | **Atenção:** contém nomes/identificações de pessoas com patentes abreviadas, mas passou como `UNKNOWN`. |
| 7 | `E-MAIL ...` | `EMAIL_ADDRESS` | `['fulano.silva@exemplo.mil.br', ...]` | **Dado pessoal detectado corretamente.** |

**Lição-chave para aplicar no dia a dia:**

1. **Automação acelera, mas não substitui a revisão humana:** modelos pré-treinados acertam bem padrões estruturados (como `PHONE_NUMBER` e `EMAIL_ADDRESS`), mas podem falhar em nomes próprios acompanhados de títulos, patentes ou abreviações.
2. **Sempre traga `samples` junto com a predição:** olhar apenas para o rótulo `UNKNOWN` esconderia que `NOME` e `ASSISTENTE` contêm dados pessoais. A coluna de exemplos permite auditar falsos negativos rapidamente.

#### Passo 3 — Entender como o Data Profiler decide

O modelo pré-treinado se baseia em **dois sinais principais**:

1. **Nome da coluna:**
   - A biblioteca verifica se o nome da coluna corresponde a termos conhecidos de dados pessoais.
   - **Limitação importante (idioma):** o modelo foi treinado principalmente em **inglês**. Por isso, ele reconheceu `E-MAIL` (igual ao inglês), mas falhou em reconhecer `NOME` (em português, diferente de `name`).
2. **Comportamento / padrão dos dados (regex):**
   - A biblioteca analisa o formato dos valores usando **expressões regulares (regex)**.
   - *Exemplos:* e-mail segue o padrão `texto@texto.texto`; telefone segue o padrão `(DDD) número`.

**Como melhorar a classificação na prática:**

- **Criar regras customizadas no Data Profiler:** você pode ensinar novos padrões à biblioteca descrevendo o comportamento do dado. Por exemplo, para identificar **CPF**, basta definir a regra de 11 dígitos numéricos com validação dos dois dígitos verificadores.
- **Combinar técnicas complementares:** para casos em que o padrão de texto não é rígido (como nomes próprios em português na coluna `NOME`), combinamos o Data Profiler com listas de referência ou outras técnicas de NLP/validação (próximo passo).

#### Passo 4 — Criar o detector de nomes em português

Para resolver a limitação com nomes em português, criamos um detector próprio baseado em **dicionários de nomes e sobrenomes brasileiros comuns** + **remoção de stopwords**:

1. **Carregue os dicionários:** leia `nomes_comuns.txt` e `sobrenomes_comuns.txt` e una tudo em uma única lista em maiúsculas.
2. **Remova stopwords em português:** nomes brasileiros costumam ter conectores como `de`, `da`, `do`, `dos` (ex.: *Pedro Moura **da** Silva*). Como essas palavras não são nomes próprios, removê-las evita diluir o percentual de acerto.
3. **Rode `busca_nomes(df, nomes_comuns)`:** a função percorre apenas colunas de texto (`dtype == 'object'`), concatena os valores, remove *stopwords*, converte para maiúsculo e usa `collections.Counter` para contar quantas palavras batem com a lista de nomes comuns.

#### Passo 5 — Avaliar com limiar de corte (threshold)

Resultado obtido na base `autoridades_navais.csv` ao executar `busca_nomes(dados, nomes)`:

| Coluna | Contagem_Nomes_Comuns | Percentual_ocorrencias_ |
|---|---|---|
| `NOME` | 27 | **50.94%** |
| `ASSISTENTE` | 8 | **36.36%** |
| `ENDEREÇO` | 3 | 2.46% |
| `ATRIBUIÇÕES DA OM` | 4 | 0.43% |
| Demais colunas | 0 | 0.00% |

> **Aplicação prática:** a diferença percentual deixa evidente quais colunas contêm nomes próprios (`NOME` com ~51% e `ASSISTENTE` com ~36%), resolvendo os falsos negativos que o Data Profiler havia deixado passar como `UNKNOWN`.

**Por que não basta verificar se a contagem é maior que zero?** Colunas que **não** são de nomes de pessoas também podem ter algumas ocorrências:

- **`ENDEREÇO` (2.46%):** no Brasil, ruas e avenidas frequentemente têm nomes de pessoas (ex.: *Praça Barão de Ladário*).
- **`ATRIBUIÇÕES DA OM` (0.43%):** textos descritivos longos podem citar algum nome próprio ocasionalmente.

Classificar qualquer coluna com ocorrência > 0 como "nome pessoal" geraria **falsos positivos**. Por isso definimos um **ponto de corte** — por exemplo, **acima de 30%** de nomes comuns encontrados após remoção de *stopwords*:

- `NOME` (50.94%) e `ASSISTENTE` (36.36%) → **acima de 30%** → classificadas como colunas de nomes (dados pessoais).
- `ENDEREÇO` (2.46%) e `ATRIBUIÇÕES DA OM` (0.43%) → **abaixo de 30%** → descartadas como colunas de nomes.

#### Passo 6 — Combinar as duas ferramentas

Na prática, a estratégia de auditoria combina as duas funções criadas:

1. **`verifica_dados_pessoais(report)` (Data Profiler):** identifica padrões estruturados (`PHONE_NUMBER`, `EMAIL_ADDRESS`, etc.).
2. **`busca_nomes(dados, nomes)` (detector customizado):** identifica nomes próprios em português usando dicionários locais e limiar de corte (> 30%).

Com as duas juntas, conseguimos varrer várias tabelas automaticamente e saber **quais bases têm dados pessoais** e **qual a natureza de cada dado** (nome, telefone, e-mail, etc.).

### Código

```python
# Passo 1 — extrair a classificação do report
import pandas as pd

def verifica_dados_pessoais(results):
    colunas = []
    predicao = []
    exemplos = []

    for col in results['data_stats']:
        colunas.append(col['column_name'])
        predicao.append(col['data_label'])
        exemplos.append(col['samples'])

    df_results = pd.DataFrame({
        'Coluna': colunas,
        'Predicao': predicao,
        'Exemplos': exemplos
    })

    return df_results

results = verifica_dados_pessoais(report)
results
```

```python
# Passo 4.1 — carregar os dicionários de nomes brasileiros
with open('nomes_comuns.txt', 'r') as arquivo:
    nomes_comuns = arquivo.readlines()

with open('sobrenomes_comuns.txt', 'r') as arquivo:
    sobrenomes_comuns = arquivo.readlines()

nomes = (sobrenomes_comuns[0] + nomes_comuns[0]).split(' ')
```

```python
# Passo 4.2 — remover stopwords em português
def remove_stopwords(texto):
    stop_words = set([
        'a', 'o', 'e', 'é', 'ao', 'aos', 'à', 'às', 'de', 'do', 'da', 'dos', 'das',
        'em', 'no', 'na', 'nos', 'nas', 'para', 'por', 'com', 'um', 'uma', 'uns', 'umas',
        'que', 'eu', 'tu', 'ele', 'ela', 'nós', 'vós', 'eles', 'elas', 'me', 'te',
        'se', 'nos', 'vos', 'lhe', 'lhes', 'meu', 'teu', 'seu', 'nosso', 'vosso',
        'minha', 'tua', 'sua', 'nossa', 'vossa', 'meus', 'teus', 'seus', 'nossos',
        'vossos', 'minhas', 'tuas', 'suas', 'nossas', 'vossas', 'este', 'esse', 'aquele',
        'esta', 'essa', 'aquela', 'estes', 'esses', 'aqueles', 'estas', 'essas',
        'aquelas', 'isto', 'isso', 'aquilo', 'ou'
    ])

    palavras_filtradas = [palavra for palavra in texto.split() if palavra.lower() not in stop_words]
    return ' '.join(palavras_filtradas)
```

```python
# Passo 4.3 — buscar nomes comuns por coluna
from collections import Counter

def busca_nomes(df, nomes_comuns):
    resultados = []
    colunas_string = df.select_dtypes(include=['object']).columns

    for coluna in colunas_string:
        valores_a_comparar = df[coluna].str.cat(sep=' ')
        valores_a_comparar = remove_stopwords(valores_a_comparar)
        valores_a_comparar = valores_a_comparar.upper().split()

        contagem_nomes = Counter(nome for nome in valores_a_comparar)
        contagem_nomes_comuns = sum(
            contagem for nome, contagem in contagem_nomes.items() if nome in nomes_comuns
        )

        resultado = {
            'Coluna': coluna,
            'Contagem_Nomes_Comuns': contagem_nomes_comuns,
            'Percentual_ocorrencias_': round(contagem_nomes_comuns / len(valores_a_comparar) * 100, 2)
        }
        resultados.append(resultado)

    return pd.DataFrame.from_dict(resultados)

busca_nomes(dados, nomes)
```

### Resultado esperado

- `verifica_dados_pessoais(report)` retorna um DataFrame com `Coluna`, `Predicao` e `Exemplos`; `TELEFONE` → `PHONE_NUMBER` e `E-MAIL` → `EMAIL_ADDRESS`, mas `NOME` e `ASSISTENTE` vêm como `UNKNOWN` (falsos negativos).
- `busca_nomes(dados, nomes)` mostra `NOME` ≈ 50,94% e `ASSISTENTE` ≈ 36,36% — acima do corte de 30% — e as demais colunas abaixo de 3%.

### Erros comuns

- **Confiar no `UNKNOWN` sem olhar os `samples`** — é assim que nome pessoal passa despercebido na auditoria.
- **Esperar que o modelo entenda português** — ele foi treinado em inglês; `NOME` não é reconhecido como `name`.
- **Classificar por contagem > 0** — gera falsos positivos (ruas com nome de pessoa, textos que citam um nome). Use o limiar percentual.
- **Não remover stopwords** — conectores (`de`, `da`, `dos`) diluem o percentual e podem empurrar uma coluna de nomes para baixo do corte.
- **Copiar `samples` reais para fora do ambiente** — amostras são dados pessoais; em relatórios e anotações, use exemplos fictícios ou mascarados.

### Checklist

- [ ] Extraí a classificação para um DataFrame e identifiquei os falsos negativos olhando os exemplos.
- [ ] Sei explicar os dois sinais do modelo (nome da coluna + regex) e a limitação de idioma.
- [ ] Rodei `busca_nomes` e reproduzi os percentuais de `NOME` e `ASSISTENTE`.
- [ ] Apliquei o limiar de 30% e justifiquei por que contagem > 0 não serve.

---

## Aula 03 · Uso de dados pessoais e LGPD

### Objetivo

Sair da identificação para a conformidade: entender o que a LGPD considera tratamento e dominar seus três pilares — **titularidade**, **bases legais** e **finalidade** — incluindo a diferença entre dados pessoais e dados pessoais sensíveis.

### Antes de começar

- Aulas 01–02 concluídas: você já sabe mapear quais bases da clínica possuem dados pessoais (Etapa 1).
- Agora entramos na **Etapa 2**: garantir que o novo sistema (que dará aos médicos acesso ao histórico de exames dos pacientes) esteja em **conformidade com as regulamentações**.

### Passo a passo

#### Passo 1 — Situar a LGPD entre as regulamentações

- **Regulamentações setoriais:** cada setor tem órgãos específicos (ex.: no mercado de crédito, o **COAF** monitora movimentações suspeitas de lavagem de dinheiro).
- **LGPD (Lei Geral de Proteção de Dados):** é a principal legislação brasileira para tratamento de dados pessoais, criada para estabelecer regras claras e evitar abusos (como o caso emblemático da *Cambridge Analytica* no Brexit).

#### Passo 2 — Entender o que conta como "tratamento"

Um ponto crítico para quem trabalha com engenharia e ciência de dados: a LGPD se aplica a **qualquer organização que trate dados pessoais**, e o conceito de tratamento/transformação é amplo:

- Não se limita a alterar ou processar dados.
- **Inclui:** migrar dados de um sistema antigo para um novo, acessar, copiar, movimentar ou até mesmo **simplesmente visualizar** dados pessoais.

> Ou seja: a própria migração para o novo sistema da clínica já é tratamento e precisa estar em conformidade.

#### Passo 3 — Pilar 1: titularidade

Para garantir conformidade com a LGPD, precisamos dominar **três pilares centrais**: **Titularidade**, **Bases Legais** e **Finalidade**.

**O que é titularidade?** Na LGPD, **a empresa não é dona dos dados** — quem tem o direito de decidir sobre o uso das informações é a própria pessoa a quem os dados se referem.

**Os 3 atores principais da LGPD:**

1. **Titular dos dados:** a pessoa natural a quem os dados pertencem. Ela está no centro da lei e possui direitos garantidos, como:
   - **Corrigir** dados incorretos ou desatualizados (ex.: corrigir o nome da mãe no cadastro do CPF para conseguir criar um currículo Lattes, ou corrigir nome errado no banco).
   - **Conceder permissão** para acesso/tratamento e **revogar** essa permissão a qualquer momento.
2. **Controladora dos dados:** a empresa/organização que recebe permissão temporária para tratar os dados com um objetivo específico.
3. **ANPD (Agência Nacional de Proteção de Dados):** o órgão regulador que fiscaliza se as empresas estão respeitando os direitos dos titulares e atendendo às suas solicitações.

#### Passo 4 — Pilar 2: bases legais

**O que são bases legais?** São os **fundamentos jurídicos** que autorizam uma organização a tratar dados pessoais.

> **Regra de ouro:** só é permitido tratar dados pessoais se houver uma base legal aplicável prevista na lei.

**Principais bases legais vistas na aula:**

1. **Consentimento:** a mais conhecida — a pessoa titular autoriza explicitamente o uso dos dados para uma ação (e pode revogar essa permissão).
2. **Necessidade em processos jurídicos:** permite manter e tratar dados mesmo que o titular peça a exclusão.
   - *Exemplo prático:* em um e-commerce, um fraudador tenta comprar com vários cartões clonados e depois pede exclusão dos dados. A loja não é obrigada a apagar, pois precisa dessas evidências para eventual processo judicial.
3. **Legítimo interesse:** permite tratar dados mesmo sem consentimento direto quando eles são necessários para viabilizar o serviço ou operação legítima.
   - *Exemplo prático:* coletar nome e endereço do comprador para conseguir entregar o produto pelos Correios.

> **Bases citadas no curso:** além das três acima, a proteção ao crédito aparece no exercício de concessão de crédito. Para **dados sensíveis**, os exemplos citados são consentimento explícito, obrigação legal ou regulatória, proteção da vida/incolumidade física e exercício regular de direitos em processos judiciais, administrativos ou arbitrais. O curso **não enumera a lista completa** de bases da LGPD — trabalha com exemplos e remete às demais bases específicas.

#### Passo 5 — Pilar 3: finalidade

**O que é finalidade?** Todo dado pessoal coletado precisa ter um **objetivo específico e claro**. Finalidades vagas ou indeterminadas ("coletar para uso futuro") **não estão em conformidade com a LGPD**, e os dados não podem ser reaproveitados para outros fins sem nova base legal/consentimento.

**Tempo de retenção e relevância:**

- A empresa só deve manter os dados **pelo tempo necessário para cumprir a finalidade** para a qual foram coletados.
- *Exemplo prático (clínica médica):* se um paciente não faz exames há 5 anos, é preciso avaliar se a finalidade original já foi cumprida ou se ainda existe relevância legítima (ex.: o paciente solicitar histórico de exame antigo). Armazenar dados sem necessidade gera risco e custo.

#### Passo 6 — Distinguir dados pessoais de dados pessoais sensíveis

Além de PII direto e indireto, a LGPD exige atenção redobrada aos **dados pessoais sensíveis**, que são aqueles que podem gerar discriminação:

- **Exemplos:** raça/etnia, orientação sexual, convicção religiosa, opinião política e **histórico médico/de saúde**.
- **Regra prática:** dados sensíveis exigem nível de proteção ainda mais rigoroso na arquitetura, acesso e governança.

> No projeto da clínica, o histórico de exames é dado sensível de saúde — é o nível máximo de cuidado do curso.

### Código

Esta aula é conceitual (sem código novo). O "código" aqui é a pergunta de auditoria que você faz para cada base mapeada nas Aulas 01–02:

```text
Para cada coluna/base com dado pessoal:
1. Quem é o titular e quais direitos ele pode exercer sobre esse dado?
2. Qual é a base legal que autoriza o tratamento?
3. Qual é a finalidade específica declarada na coleta?
4. O dado é sensível? Se sim, a proteção é reforçada?
```

### Resultado esperado

Você consegue olhar para o projeto da clínica e responder, sem consultar a aula: quem é titular/controladora/ANPD, qual base legal sustenta o acesso dos médicos ao histórico e por que a finalidade precisa estar bem escrita desde a coleta.

### Erros comuns

- **Achar que a empresa é dona dos dados** — na LGPD, o titular decide; a empresa tem permissão temporária e finalística.
- **Tratar sem base legal** — "sempre fizemos assim" não é base legal.
- **Finalidade vaga** ("para melhorar nossos serviços", "para uso futuro") — não está em conformidade.
- **Guardar para sempre** — retenção além da finalidade gera risco e custo sem benefício.
- **Esquecer que visualizar/migrar é tratamento** — acesso e cópia também estão sob a lei.

### Checklist

- [ ] Sei explicar por que migrar/visualizar dados pessoais é tratamento na LGPD.
- [ ] Diferencio titular, controladora e ANPD com um exemplo de cada.
- [ ] Sei citar consentimento, processos jurídicos e legítimo interesse com os exemplos da aula.
- [ ] Sei por que finalidade vaga e retenção infinita violam a LGPD.
- [ ] Identifiquei que histórico de saúde é dado pessoal sensível.

---

## Aula 04 · Analisando a conformidade

### Objetivo

Aplicar os três pilares da LGPD ao caso concreto: validar se a implantação do novo sistema da clínica (migração do histórico de exames) está em conformidade — com atenção especial ao pilar da finalidade.

### Antes de começar

- Aula 03 concluída: titularidade, bases legais e finalidade dominados.
- Caso em mãos: novo sistema que cruza o histórico de exames/doenças para apoiar o diagnóstico médico.

### Passo a passo

#### Passo 1 — Validar a titularidade no projeto

- Mudar onde os dados ficam armazenados ou migrar de sistema **não fere** os direitos do titular, **desde que** o processo seja governado, supervisionado e com **acesso restrito** apenas às pessoas estritamente necessárias para a migração/manutenção.

#### Passo 2 — Validar as bases legais no projeto

- Podemos **combinar mais de uma base legal**. No caso da clínica, há o **consentimento** obtido na coleta e também o **legítimo interesse** (fornecer o histórico completo para os médicos fazerem diagnósticos e tratamentos melhores).
- **Boa prática de negócio:** não transforme a LGPD em burocracia excessiva (ex.: entregar formulários gigantes de 4–6 páginas para o paciente assinar na recepção antes de um exame urgente). Entenda o contexto do negócio e use a base legal adequada.

#### Passo 3 — Validar a finalidade no projeto

É o terceiro ponto a validar: garantir que a finalidade original da coleta está alinhada com o que o novo sistema vai fazer. A forma como a finalidade foi definida na coleta determina se podemos ou não usar esses dados em um novo sistema:

- **Cenário 1 (finalidade restrita — gera bloqueio):**
  - *Finalidade definida na coleta:* "Coletar dados apenas para garantir que o exame chegue ao médico correto."
  - *Problema:* o novo sistema quer cruzar todo o **histórico de doenças prévias e familiares** para apoiar diagnósticos. Como a finalidade original era apenas o encaminhamento do exame, **não podemos** reaproveitar os dados históricos para esse novo fim.
- **Cenário 2 (finalidade bem desenhada — em conformidade):**
  - *Finalidade definida na coleta:* "Fornecer à pessoa médica as melhores informações para decisões mais fundamentadas durante o diagnóstico."
  - *Por que funciona:* é **específica**, **clara** e cobre o tratamento necessário para entregar o histórico completo ao médico.

**Lição prática:**

- **Pense na finalidade desde a coleta:** definir uma finalidade muito estreita pode inviabilizar evoluções futuras do produto/sistema; definir uma finalidade vaga viola a LGPD. O equilíbrio é ser **claro, específico e alinhado ao objetivo real do negócio**.

### Código

Sem código novo — o artefato desta aula é a análise de conformidade. Modelo reutilizável (exemplo de preenchimento com o caso da clínica):

```text
ANÁLISE DE CONFORMIDADE — [nome do sistema/projeto]
1. Titularidade: a mudança fere direitos do titular?
   -> Não, se migração governada/supervisionada e acesso restrito ao necessário.
2. Bases legais: quais sustentam o tratamento?
   -> Consentimento (coleta) + legítimo interesse (diagnóstico melhor).
3. Finalidade: a finalidade da coleta cobre o novo uso?
   -> Sim, se escrita como "melhores informações para o diagnóstico";
      Não, se escrita só como "entregar o exame ao médico correto".
```

### Resultado esperado

Você consegue julgar um novo uso de dados pessoais respondendo aos três pilares — e, principalmente, percebe que a decisão de conformidade muitas vezes foi tomada lá atrás, na redação da finalidade durante a coleta.

### Erros comuns

- **Achar que migrar de sistema é "só TI"** — sem governança e acesso restrito, a migração fere a titularidade.
- **Usar consentimento para tudo** — gera burocracia (formulário de 6 páginas na emergência) onde outra base legal seria a adequada.
- **Finalidade estreita demais** — bloqueia evoluções legítimas do produto.
- **Finalidade vaga demais** — viola a LGPD; "específica e clara" é o meio-termo.

### Checklist

- [ ] Validei os 3 pilares no caso da clínica, um por um.
- [ ] Sei explicar por que consentimento + legítimo interesse podem coexistir.
- [ ] Sei diferenciar os dois cenários de finalidade e por que um bloqueia e o outro não.
- [ ] Tenho um modelo de análise de conformidade reutilizável.

---

## Aula 05 · Privacidade por princípio

### Objetivo

Fechar o curso com **Privacy by Design**: os 7 princípios para embutir privacidade em todas as fases do ciclo de vida dos dados, com a engenharia da minimização (anonimização × pseudonimização) e o estudo de caso do sistema de *ePetition*.

### Antes de começar

- Aulas 01–04 concluídas: identificar dados pessoais, automatizar a detecção e analisar conformidade com a LGPD.
- Mudança de mentalidade desta aula: sair do "corrigir depois" para o "nascer certo".

### Passo a passo

#### Passo 1 — Entender o que é Privacy by Design

É um conjunto de **princípios, práticas e padrões** aplicados em **todas as fases do ciclo de vida dos dados** (da coleta ao descarte) para garantir privacidade e proteção desde a concepção dos sistemas — não apenas como correção tardia.

**Os 7 princípios do Privacy by Design (visão geral):**

1. **Proativo, não reativo**
2. **Preventivo, não remediativo**
3. **Privacidade como padrão (*Privacy by Default*)**
4. **Privacidade incorporada ao design**
5. **Funcionalidade completa (soma positiva, não soma zero)**
6. **Segurança de ponta a ponta (ciclo de vida completo)**
7. **Visibilidade, transparência e respeito à privacidade do usuário**

#### Passo 2 — Proativo, preventivo e minimização

- **Proativo e preventivo (não reativo/remediativo):**
  - Não espere um vazamento ou invasão (ex.: um invasor acessar o histórico médico de uma pessoa politicamente exposta para chantagem) para só então agir.
  - Adote controles de segurança e proteção desde o início, especialmente para **dados pessoais sensíveis**.
- **Minimização de dados (ligada à privacidade por padrão):**
  - Colete **apenas a menor quantidade de dados necessária** para cumprir uma finalidade clara e específica.
  - Trate e copie esses dados o mínimo de vezes possível para reduzir a superfície de risco e manter controle.

#### Passo 3 — Privacidade incorporada, soma positiva, transparência e respeito

1. **Privacidade incorporada ao design:**
   - A proteção dos dados (criptografia, controle de acesso, armazenamento seguro) deve fazer parte do **desenho inicial** da solução, nunca ser adicionada "depois que o sistema já está pronto".
   - *Exemplo:* ao criar uma tela que destaca condições críticas (como diabetes) para o médico, o controle de acesso e a criptografia já devem nascer junto com a funcionalidade.
2. **Funcionalidade completa — soma positiva, não soma zero:**
   - Na teoria dos jogos, "soma zero" significa que alguém precisa perder para outro ganhar.
   - Em privacidade, **proteger dados não significa perder eficiência ou funcionalidade**: segurança e eficiência devem andar juntas. Ignorar proteção para "ganhar velocidade" gera vazamentos e perda total de confiança no futuro.
3. **Visibilidade e transparência:**
   - As práticas de proteção e privacidade não devem ser uma "caixa preta".
   - Ser transparente sobre quais medidas protegem os dados fortalece a **confiança** entre o controlador (empresa) e o titular (cliente).
4. **Respeito pela privacidade da pessoa usuária:**
   - É o princípio ético que guia todos os demais: tratar os dados de forma minimalista, coletando apenas o necessário e usando exclusivamente para os fins pertinentes ao negócio — o que naturalmente mantém a empresa alinhada à LGPD.

> **Visibilidade e transparência aprofundadas no curso:** tudo deve ser aberto à fiscalização — gestão, práticas e tecnologia, incluindo código, controles e decisões. A pessoa usuária deve poder saber **quem acessa seus dados, quando, como e por quê**; na prática, isso pede controle de acesso e logs, auditorias periódicas, políticas de privacidade claras, prestação de contas e, quando possível, código aberto auditável. O caso ePetition (Escócia) ilustra transparência sem exposição: opção de ocultar nome/endereço, assinatura anônima e divulgação prévia do uso dos dados.

#### Passo 4 — Engenharia da minimização na prática

- **Definição dos dados necessários:** pergunte se cada campo é realmente essencial para a funcionalidade.
  - *Exemplo (pedágio):* o sistema precisa identificar o veículo para cobrança, mas **não** precisa registrar continuamente a localização exata dele.
- **Anonimização vs. pseudonimização:**
  - **Anonimização:** remove completamente a capacidade de identificar o indivíduo.
  - **Pseudonimização:** substitui identificadores pessoais por pseudônimos (mantendo a possibilidade de reidentificação controlada quando necessário).
- **Revisão contínua:** audite periodicamente as práticas de coleta e retenção para evitar acúmulo de dados desnecessários ao longo do tempo.

#### Passo 5 — Estudo de caso: sistema de *ePetition*

- **Objetivo:** permitir que cidadãos assinem petições online sem revelar sua identidade ao provedor do sistema, mas garantindo que os votos sejam verificáveis e sem duplicidade.
- **Como aplicaram PbD:**
  - *Minimização:* coleta apenas do estritamente necessário para validar autenticidade e evitar votos duplicados.
  - *Anonimização:* identidades protegidas para não serem reveladas ao provedor.
  - *Transparência:* arquitetura documentada de forma clara para os usuários.

#### Passo 6 — Desafios comuns na implementação

- **Equilíbrio entre funcionalidade e privacidade:** aplicar proteção rigorosa sem quebrar a experiência ou utilidade do sistema.
- **Educação e sensibilização:** engajar todo o time de desenvolvimento, segurança e privacidade.
- **Compliance vs. efetividade:** não tratar PbD como mero *checklist* burocrático, mas como prática genuína de engenharia.

### Código

Sem código novo — o artefato é a revisão de design. Perguntas para aplicar em qualquer funcionalidade nova (exemplo ilustrativo):

```text
REVISÃO PRIVACY BY DESIGN — [funcionalidade]
1. Cada campo coletado é essencial para a finalidade? (minimização)
2. Dá para anonimizar ou pseudonimizar em vez de guardar o identificador?
3. Criptografia e controle de acesso nasceram com a funcionalidade?
4. O padrão (default) é o mais privado, sem o usuário precisar configurar?
5. A prática está documentada e transparente para o titular?
```

### Resultado esperado

Você sai do curso com o ciclo completo: **identificar** (Aulas 01–02) → **conformidade com a LGPD** (Aulas 03–04) → **privacidade desde a concepção** (Aula 05), e sabe citar os 7 princípios e a diferença entre anonimização e pseudonimização.

### Erros comuns

- **Deixar privacidade para o fim do projeto** — vira remendo caro; PbD é desde a concepção.
- **Coletar "por via das dúvidas"** — cada campo extra é risco e custo; minimize.
- **Confundir pseudonimização com anonimização** — pseudônimo ainda permite reidentificação controlada; anonimizado, não.
- **Tratar PbD como checklist burocrático** — compliance de papel não protege ninguém.
- **Achar que segurança e eficiência são soma zero** — o princípio é soma positiva: as duas juntas.

### Checklist

- [ ] Sei citar os 7 princípios do Privacy by Design.
- [ ] Sei aplicar minimização com o exemplo do pedágio.
- [ ] Diferencio anonimização de pseudonimização.
- [ ] Sei resumir como o *ePetition* aplicou minimização, anonimização e transparência.

---

## Glossário rápido

| Termo | Significado |
|---|---|
| **Dado pessoal** | Informação relacionada a pessoa natural que a identifica ou permite identificá-la. |
| **PII direto** | Identifica sozinho (CPF, e-mail pessoal, telefone). |
| **PII indireto** | Identifica só combinado com o contexto (sexo + raça + cargo em equipe pequena). |
| **Dado pessoal sensível** | Pode gerar discriminação: raça/etnia, orientação sexual, religião, opinião política, saúde. Proteção reforçada. |
| **Titular** | A pessoa a quem os dados pertencem; decide sobre o uso. |
| **Controladora** | Empresa/organização com permissão temporária e finalística para tratar os dados. |
| **ANPD** | Agência Nacional de Proteção de Dados, órgão regulador/fiscalizador. |
| **Tratamento** | Qualquer operação com dados pessoais — inclusive migrar, copiar, acessar e visualizar. |
| **Base legal** | Fundamento jurídico que autoriza o tratamento (consentimento, legítimo interesse, processos jurídicos...). |
| **Finalidade** | Objetivo específico e claro da coleta; limita uso e tempo de retenção. |
| **Data Profiler** | Biblioteca Python (Capital One) que perfila dados e classifica colunas com ML pré-treinado. |
| **`data_label`** | Rótulo de classificação da coluna (ex.: `PHONE_NUMBER`, `EMAIL_ADDRESS`, `UNKNOWN`). |
| **Falso negativo** | Dado pessoal classificado como `UNKNOWN` (ex.: coluna `NOME` em português). |
| **Stopwords** | Palavras de ligação (`de`, `da`, `dos`) removidas antes de contar nomes próprios. |
| **Threshold (limiar)** | Ponto de corte percentual que separa coluna de nomes de ocorrência acidental (aula: > 30%). |
| **Privacy by Design (PbD)** | Privacidade embutida desde a concepção, em todo o ciclo de vida dos dados. |
| **Privacy by Default** | O padrão do sistema já é o mais privado, sem exigir ação do usuário. |
| **Minimização** | Coletar/tratar só o mínimo necessário para a finalidade. |
| **Anonimização** | Remove completamente a capacidade de identificar o indivíduo. |
| **Pseudonimização** | Troca identificadores por pseudônimos; reidentificação controlada ainda é possível. |

## Modelo para as próximas aulas

```markdown
## Aula XX · Nome da aula

### Objetivo
O que você vai conseguir fazer ao final.

### Antes de começar
Pré-requisitos, arquivos e ambiente.

### Passo a passo
#### Passo 1 — ...
Ações na ordem de execução, com o conceito explicado junto.

### Código
Comandos prontos para copiar e adaptar.

### Resultado esperado
Como confirmar que deu certo (valores, telas, percentuais).

### Erros comuns
O que verificar quando algo não funcionar.

### Checklist
- [ ] Executei e confirmei o resultado.
```
