# Pipeline de dados: ETL com Python, JSON, CSV e API do GitHub (Alura)

> **Objetivo destas anotações:** ser um guia prático de consulta. Quem ler deve conseguir entender os conceitos e executar os passos mesmo sem ter assistido às aulas.
>
> **Origem deste documento:** esta pasta não tinha anotações escritas. Este guia foi reconstruído a partir do código, dos notebooks e dos dados que já estão no repositório e conferido com os cursos oficiais da Alura: **"Pipeline de dados: combinando Python e orientação a objeto"** (6 aulas: Desenvolvimento do projeto, Extraindo os dados, Transformando os dados, Salvando os dados, Criando funções e Criando classe) e **"Python e APIs: conhecendo a biblioteca Requests"** (5 aulas: Conhecendo a Requests, Extraindo os dados, Transformando os dados, Armazenando os dados e Estruturando o código). A organização continua **por tema**, não por número de aula.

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

## Progresso dos temas

| Tema | Conteúdo | Fonte no repositório | Status |
|---|---|---|---|
| 01 | Explorando JSON e CSV na mão | `pipeline_dados/notebooks/exploracao.ipynb` | Anotado |
| 02 | A classe `Dados`: encapsular leitura e transformação | `pipeline_dados/scripts/processamento_dados.py` | Anotado |
| 03 | Fusão das empresas A e B: o ETL completo | `pipeline_dados/scripts/fusao_mercado_fev.py` | Anotado |
| 04 | APIs HTTP com Requests: GET, headers e paginação | `projeto_Requests/linguagem_repos.ipynb` | Anotado |
| 05 | De JSON da API para DataFrame e CSV | `projeto_Requests/dados_repos.py` | Anotado |
| 06 | Escrevendo na API: POST, PUT e Base64 | `projeto_Requests/manipula_repos.py` | Anotado |

## Os projetos da pasta

São **dois projetos independentes**, que ensinam as duas pontas de um pipeline: ler arquivos locais e ler uma API.

### Projeto 1 — Fusão de dados de duas empresas (`pipeline_dados/`)

- **Problema:** duas empresas (A e B) vendem produtos parecidos, mas guardam os dados em formatos e nomes de coluna diferentes. É preciso juntar tudo em um arquivo só.
- **Empresa A:** `data_raw/dados_empresaA.json` — **3.123 registros**, colunas `Nome do Produto`, `Categoria do Produto`, `Preço do Produto (R$)`, `Quantidade em Estoque`, `Filial`. Preço já vem como número (`79.41`) e estoque como inteiro (`7`).
- **Empresa B:** `data_raw/dados_empresaB.csv` — **1.323 registros**, colunas `Nome do Item`, `Classificação do Produto`, `Valor em Reais (R$)`, `Quantidade em Estoque`, `Nome da Loja`, `Data da Venda`. Tudo vem como **texto**, inclusive preço e estoque.
- **Saída:** `data_processed/dados_fusao.csv` (e `dados_combinados.csv`, gerado pelo notebook) — **4.446 linhas** = 3.123 + 1.323, com as colunas da empresa A mais `Data da Venda`.
- **Detalhe importante:** a empresa A **não tem** `Data da Venda`. Nas 3.123 linhas dela, essa coluna é preenchida com o texto `Indisponível`.

### Projeto 2 — Linguagens dos repositórios de empresas (`projeto_Requests/`)

- **Problema:** descobrir quais linguagens de programação empresas como Amazon (`amzn`), Netflix (`netflix`) e Spotify (`spotify`) mais usam nos repositórios públicos do GitHub.
- **Fonte:** API REST do GitHub (`https://api.github.com`), consumida com a biblioteca **Requests**.
- **Transformação:** extrair `name` e `language` de cada repositório e montar um **DataFrame do pandas**.
- **Saída:** um CSV por empresa em `dados/` — no repositório só existe `dados/amazon.csv`, com **150 linhas** (5 páginas × 30 repositórios).
- **Etapa final prevista:** criar um repositório novo no GitHub via API e subir os CSVs nele (`manipula_repos.py`).

### Estrutura de pastas

```text
Pipeline de dados/
├── requirements.txt              # dependências (ver aviso abaixo)
├── pipeline_dados/
│   ├── data_raw/                 # dados brutos, como chegaram
│   │   ├── dados_empresaA.json
│   │   └── dados_empresaB.csv
│   ├── data_processed/           # dados depois do ETL
│   │   ├── dados_combinados.csv  # saída do notebook de exploração
│   │   └── dados_fusao.csv       # saída do script de fusão
│   ├── notebooks/
│   │   └── exploracao.ipynb      # Tema 01
│   └── scripts/
│       ├── processamento_dados.py  # Tema 02 — a classe Dados
│       └── fusao_mercado_fev.py    # Tema 03 — o ETL que usa a classe
└── projeto_Requests/
    ├── linguagem_repos.ipynb     # Temas 04 e 05 — exploração da API
    ├── dados_repos.py            # Tema 05 — classe DadosRepositorios
    ├── manipula_repos.py         # Tema 06 — classe ManipulaRepositorios
    └── dados/
        └── amazon.csv            # resultado salvo
```

> **Conceito — `data_raw` × `data_processed`:** separar dado bruto de dado tratado é a versão simples das camadas Bronze/Silver de um data lake. O bruto nunca é editado na mão: se o pipeline quebrar, você sempre pode recomeçar dele.

### Ambiente e dependências

- O Projeto 1 usa **só a biblioteca padrão** do Python (`json`, `csv`). Nada para instalar.
- O Projeto 2 precisa de **`requests`** e **`pandas`**.
- ⚠️ **Aviso sobre o `requirements.txt`:** o arquivo atual parece ser um `pip freeze` de uma máquina Ubuntu inteira — tem dezenas de pacotes do sistema (`python-apt`, `cloud-init`, `dbus-python` etc.), traz `requests==2.31.0`, mas **não traz o pandas**. Não tente instalar ele inteiro em outra máquina. Para reproduzir o projeto, instale só o necessário:

```bash
pip install requests pandas
```

> **Ambiente oficial dos dois cursos:** WSL2 com Ubuntu 22.04, VS Code, Python 3.10.6, ambiente virtual (`python3 -m venv venv`), `requests==2.28.2` e `pandas==2.0.0`. Nos notebooks, o kernel registrado se chama `.venv`, coerente com esse ambiente.

---

## Tema 01 · Explorando JSON e CSV na mão

**Fonte:** `pipeline_dados/notebooks/exploracao.ipynb` (39 células)

### Objetivo

Ler um JSON e um CSV com a biblioteca padrão, entender a estrutura que cada um vira em Python, padronizar os nomes das colunas e juntar as duas listas em um CSV único — tudo no notebook, antes de virar script.

### Antes de começar

- Estar na pasta `pipeline_dados/notebooks/` (os caminhos do notebook são relativos: `../data_raw/...`).
- Saber o básico de listas e dicionários em Python.

### Passo a passo

**Passo 1 — Ler o arquivo como texto e perceber que isso não basta**

```python
path_json = '../data_raw/dados_empresaA.json'

with open(path_json, 'r') as file:
    dados = file.readline()

type(dados)   # str  ← é só texto, não dá para acessar campos
len(dados)    # 169  ← tamanho da primeira linha, não de registros
```

**Passo 2 — Converter o JSON para objetos Python com `json.load`**

```python
import json

with open(path_json, 'r') as file:
    dados_json = json.load(file)

type(dados_json)     # list
type(dados_json[0])  # dict
dados_json[0]
# {'Nome do Produto': 'Blush em pó', 'Categoria do Produto': 'Eletrodomésticos',
#  'Preço do Produto (R$)': 79.41, 'Quantidade em Estoque': 7, 'Filial': 'Filial 7'}
len(dados_json)      # 3123
```

> **Conceito:** JSON e Python têm estruturas quase espelhadas — lista JSON vira `list`, objeto JSON vira `dict`, número vira `int`/`float`. Por isso o preço da empresa A já chega como número.

**Passo 3 — Ler o CSV: primeiro como linhas de texto, depois como dicionários**

```python
path_csv = '../data_raw/dados_empresaB.csv'

# Jeito cru: cada linha é uma string, cabeçalho incluído
with open(path_csv, 'r', encoding='utf-8') as file:
    dados_csv = file.readlines()
dados_csv[1]
# 'Lápis de sobrancelha,Roupas,55.17,62,Filial 1,2023-04-13 18:58:06.794203\n'

# Jeito estruturado: csv.DictReader usa a 1ª linha como nome das colunas
import csv

dados_csv = []
with open(path_csv, 'r', encoding='utf-8') as file:
    spamreader = csv.DictReader(file, delimiter=',')
    for row in spamreader:
        dados_csv.append(row)

dados_csv[0]
# {'Nome do Item': 'Lápis de sobrancelha', 'Classificação do Produto': 'Roupas',
#  'Valor em Reais (R$)': '55.17', 'Quantidade em Estoque': '62',
#  'Nome da Loja': 'Filial 1', 'Data da Venda': '2023-04-13 18:58:06.794203'}
```

Repare: no CSV **tudo é texto** — `'55.17'` e `'62'` estão entre aspas. CSV não guarda tipo; quem lê precisa converter se quiser calcular.

**Passo 4 — Comparar as colunas das duas fontes**

```python
nome_colunas_json = list(dados_json[0].keys())
# ['Nome do Produto', 'Categoria do Produto', 'Preço do Produto (R$)',
#  'Quantidade em Estoque', 'Filial']

nome_colunas_csv = list(dados_csv[0].keys())
# ['Nome do Item', 'Classificação do Produto', 'Valor em Reais (R$)',
#  'Quantidade em Estoque', 'Nome da Loja', 'Data da Venda']
```

As colunas representam a mesma coisa com nomes diferentes — e o CSV tem uma coluna a mais (`Data da Venda`). Sem padronizar, a fusão vira bagunça.

**Passo 5 — Renomear as colunas do CSV com um mapa de tradução**

```python
key_mapping = {
    'Nome do Item': 'Nome do Produto',
    'Classificação do Produto': 'Categoria do Produto',
    'Valor em Reais (R$)': 'Preço do Produto (R$)',
    'Quantidade em Estoque': 'Quantidade em Estoque',
    'Nome da Loja': 'Filial',
    'Data da Venda': 'Data da Venda'
}

new_dados_csv = [
    {key_mapping.get(old_key, old_key): value for old_key, value in old_dict.items()}
    for old_dict in dados_csv
]
```

> **Conceito — `dict.get(chave, padrão)`:** se a coluna estiver no mapa, usa o nome novo; se não estiver, mantém o nome original. Isso protege o código de colunas novas que apareçam na fonte.

**Passo 6 — Juntar as duas listas (a "fusão")**

```python
len(dados_json)      # 3123
len(new_dados_csv)   # 1323

combined_list = []
combined_list.extend(dados_json)
combined_list.extend(new_dados_csv)
len(combined_list)   # 4446
```

> **Conceito — fusão aqui é empilhar, não cruzar:** é o equivalente a um `UNION ALL` em SQL ou `pd.concat` no pandas. Não há chave de junção nem remoção de duplicados: as linhas de A vêm primeiro, as de B depois. É diferente de um `JOIN`, que combina colunas de tabelas diferentes pela mesma linha.

**Passo 7 — Salvar em CSV tratando a coluna que falta**

A primeira tentativa do notebook usa `csv.DictWriter` com as colunas do **primeiro** registro (empresa A, 5 colunas). Isso falha porque os registros da empresa B têm uma sexta coluna (`Data da Venda`) que não está no cabeçalho. A correção feita no próprio notebook:

```python
# Colunas a partir do ÚLTIMO registro (empresa B, que tem todas as 6)
nomes_colunas = list(combined_list[-1].keys())

# Monta uma tabela (lista de listas) preenchendo o que falta
dados_combinados_tabela = [nomes_colunas]
dados_combinados_tabela.extend(
    [row.get(coluna, 'Indisponível') for coluna in nomes_colunas]
    for row in combined_list
)

path_dados_combinados = '../data_processed/dados_combinados.csv'
with open(path_dados_combinados, 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerows(dados_combinados_tabela)
```

### Resultado esperado

- `data_processed/dados_combinados.csv` com **4.446 linhas de dados** + cabeçalho de 6 colunas.
- Primeira linha: `Blush em pó,Eletrodomésticos,79.41,7,Filial 7,Indisponível`.
- As 3.123 linhas da empresa A com `Data da Venda = Indisponível`; as 1.323 da empresa B com a data preenchida.

### Erros comuns

- **`KeyError: 'Data da Venda'`** ao acessar `combined_list[0]['Data da Venda']` — o registro da empresa A não tem essa chave. Use `.get('Data da Venda', 'Indisponível')`, que devolve o padrão em vez de quebrar.
- **`ValueError: dict contains fields not in fieldnames`** no `DictWriter` — alguma linha tem coluna fora do cabeçalho declarado. Foi o erro que levou à solução do Passo 7.
- **Acentos quebrados** ao abrir o CSV — faltou `encoding='utf-8'` no `open()`.
- **Linha em branco entre registros** ao salvar no Windows — faltou `newline=''` no `open()` de escrita.
- **Somar preços e dar erro ou resultado estranho** — os valores vindos do CSV são texto (`'55.17'`). Converta com `float()` antes de calcular.

### Checklist

- [ ] Li o JSON com `json.load` e confirmei `list` de `dict`
- [ ] Li o CSV com `csv.DictReader` e confirmei que os valores são texto
- [ ] Renomeei as colunas com `key_mapping` usando `.get()`
- [ ] Juntei as listas com `extend` e conferi 3.123 + 1.323 = 4.446
- [ ] Salvei o CSV com `Indisponível` onde a coluna não existe

---

## Tema 02 · A classe `Dados`: encapsular leitura e transformação

**Fonte:** `pipeline_dados/scripts/processamento_dados.py`

### Objetivo

Transformar o passo a passo do notebook em uma **classe reutilizável**, para que ler, renomear, juntar e salvar virem métodos — e o próximo pipeline não precise copiar e colar código.

### Antes de começar

- Tema 01 executado (a classe é a versão organizada dele).
- Noções de classes: `__init__`, métodos, `@classmethod` e `@staticmethod`.

### Passo a passo

**Passo 1 — Entender o que a classe guarda**

```python
class Dados:
    def __init__(self, dados):
        self.dados = dados                 # lista de dicionários
        self.colunas = self.__get_colunas()
        self.qtde_linhas = self.__size_dados()
```

Tudo gira em torno de uma estrutura só: **lista de dicionários**, um dicionário por linha, chaves = nomes das colunas. JSON e CSV são convertidos para essa mesma forma — é isso que permite tratar os dois igual depois.

**Passo 2 — Leitura como método de fábrica (`@classmethod`)**

```python
@classmethod
def leitura_dados(cls, path=None, tipo_arquivo=None):
    dados = []
    if tipo_arquivo == "json":
        dados = cls.__leitura_json(path)
    elif tipo_arquivo == "csv":
        dados = cls.__leitura_csv(path)
    return cls(dados)
```

Quem usa não precisa saber como cada formato é lido:

```python
dados_a = Dados.leitura_dados("data_raw/dados_empresaA.json", "json")
dados_b = Dados.leitura_dados("data_raw/dados_empresaB.csv", "csv")
```

Os métodos `__leitura_json` e `__leitura_csv` (dois underscores) são "privados": detalhe interno da classe. Por dentro, fazem exatamente o `json.load` e o `csv.DictReader` do Tema 01.

**Passo 3 — Renomear colunas**

```python
def rename_columns(self, key_mapping):
    self.dados = [
        {key_mapping.get(old_key, old_key): value
         for old_key, value in old_dict.items()}
        for old_dict in self.dados
    ]
    self.colunas = self.__get_colunas()
```

Mesma dict comprehension do notebook, agora como método que também atualiza `self.colunas`.

**Passo 4 — Juntar duas fontes (`@staticmethod`)**

```python
@staticmethod
def join_dados(dadosA, dadosB):
    combined_list = []
    combined_list.extend(dadosA.dados)
    combined_list.extend(dadosB.dados)
    return Dados(combined_list)
```

É `staticmethod` porque não usa um objeto específico: recebe dois objetos `Dados` e devolve um terceiro. Repare no nome: apesar de se chamar `join_dados`, é **empilhamento** (union), não join por chave.

**Passo 5 — Salvar em CSV**

```python
def transformar_dados_tabela(self, dados):
    dados_combinados_tabela = [self.colunas]
    dados_combinados_tabela.extend(
        [row.get(coluna, "Indisponível") for coluna in self.colunas]
        for row in dados
    )
    return dados_combinados_tabela

def salvar_dados_csv(self, path):
    dados_combinados_tabela = self.transformar_dados_tabela(self.dados)
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(dados_combinados_tabela)
```

### Resultado esperado

A classe sozinha **não imprime nem salva nada** — ela é uma biblioteca. Quem executa o pipeline é o script do Tema 03. Para testar a classe isolada, rode um trecho curto no terminal Python a partir da pasta `Pipeline de dados/`:

```python
import sys
sys.path.insert(0, "pipeline_dados/scripts")
from processamento_dados import Dados

a = Dados.leitura_dados("pipeline_dados/data_raw/dados_empresaA.json", "json")
print(a.colunas)        # 5 colunas da empresa A
print(a.dados[0])       # primeiro registro
```

### Erros comuns

- **`qtde_linhas` sempre `None`:** bug real do código atual. O método `__size_dados` faz `self.qtde_linhas = len(self.dados)`, mas não tem `return`; no `__init__`, a linha `self.qtde_linhas = self.__size_dados()` sobrescreve o valor com o retorno (`None`). Correção: ou o método retorna `len(self.dados)`, ou o `__init__` chama sem atribuir. Enquanto não corrigir, use `len(objeto.dados)`.
- **Colunas tiradas do último registro:** `__get_colunas` usa `self.dados[-1].keys()`. Funciona aqui porque o último registro é da empresa B (a que tem todas as colunas), mas é frágil: se a ordem mudar, `Data da Venda` some do arquivo final sem erro nenhum. O jeito robusto é unir as chaves de todos os registros.
- **`IndexError` com lista vazia:** se `leitura_dados` receber um `tipo_arquivo` diferente de `"json"`/`"csv"`, devolve `Dados([])` e o `__get_colunas` quebra em `dados[-1]`. Não há validação de entrada.
- **Tipos não harmonizados:** a classe não converte nada. Preço da empresa A continua número, o da B continua texto; no CSV final os dois viram texto do mesmo jeito, mas qualquer cálculo antes de salvar precisa tratar isso.

### Checklist

- [ ] Entendi que a estrutura central é lista de dicionários
- [ ] Usei `Dados.leitura_dados` para JSON e CSV sem chamar os métodos privados
- [ ] Sei a diferença entre `@classmethod` (fábrica) e `@staticmethod` (utilitário) neste código
- [ ] Identifiquei o bug do `qtde_linhas` e sei corrigir

---

## Tema 03 · Fusão das empresas A e B: o ETL completo

**Fonte:** `pipeline_dados/scripts/fusao_mercado_fev.py`

### Objetivo

Executar o pipeline inteiro em um script só, organizado nas três fases clássicas de **ETL: Extract (extrair), Transform (transformar), Load (carregar)**.

### Antes de começar

- Temas 01 e 02 feitos.
- Rodar a partir da pasta **`Pipeline de dados/`** — os caminhos do script são relativos a ela (`pipeline_dados/data_raw/...`). O `from processamento_dados import Dados` funciona porque o Python inclui a pasta do script (`pipeline_dados/scripts/`) no caminho de busca.

### Passo a passo

**Passo 1 — Extract: ler as duas fontes**

```python
from processamento_dados import Dados

path_json = "pipeline_dados/data_raw/dados_empresaA.json"
path_csv = "pipeline_dados/data_raw/dados_empresaB.csv"

dados_empresaA = Dados.leitura_dados(path_json, "json")
print(f"Dados JSON: {dados_empresaA.dados[0]}")

dados_empresaB = Dados.leitura_dados(path_csv, "csv")
print(f"Dados CSV: {dados_empresaB.dados[0]}")
print(f"Colunas CSV: {dados_empresaB.colunas}")
```

Os `print` de primeiro registro e colunas são a **inspeção rápida** do pipeline: confirmar que leu o que devia antes de transformar.

**Passo 2 — Transform: padronizar e juntar**

```python
key_mapping = {
    "Nome do Item": "Nome do Produto",
    "Classificação do Produto": "Categoria do Produto",
    "Valor em Reais (R$)": "Preço do Produto (R$)",
    "Quantidade em Estoque": "Quantidade em Estoque",
    "Nome da Loja": "Filial",
    "Data da Venda": "Data da Venda",
}

dados_empresaB.rename_columns(key_mapping)
dados_fusao = Dados.join_dados(dados_empresaA, dados_empresaB)
```

Só a empresa B é renomeada, porque o padrão de nomes escolhido foi o da empresa A. A transformação aqui é **só de esquema** (nomes de coluna) — valores, tipos e duplicados não são tratados.

**Passo 3 — Load: salvar o resultado**

```python
output_path = "pipeline_dados/data_processed/dados_fusao.csv"
dados_fusao.salvar_dados_csv(output_path)
print(f"Dados salvos em: {output_path}")
```

**Passo 4 — Executar**

```bash
cd "Pipeline de dados"
python pipeline_dados/scripts/fusao_mercado_fev.py
```

> O final do arquivo guarda, comentada, a versão anterior do mesmo pipeline escrita com funções soltas. É um bom registro da evolução: primeiro funções, depois a classe `Dados`. Não execute esse trecho — ele chama funções que não existem mais.

### Resultado esperado

- Console mostrando o primeiro registro de cada fonte, as colunas antes/depois do rename e `Dados salvos em: pipeline_dados/data_processed/dados_fusao.csv`.
- `dados_fusao.csv` com **4.446 linhas** e 6 colunas — hoje ele é **idêntico** ao `dados_combinados.csv` do notebook, o que confirma que script e exploração fazem a mesma coisa.
- ⚠️ Os prints de tamanho (`Tamanho dos dados...`) mostram **`None`** por causa do bug do `qtde_linhas` explicado no Tema 02. O arquivo sai certo mesmo assim.

### Erros comuns

- **`FileNotFoundError`** — executou de dentro de `pipeline_dados/scripts/` ou de outra pasta. Os caminhos só fecham a partir de `Pipeline de dados/`.
- **`ModuleNotFoundError: processamento_dados`** — tentou importar a classe de um notebook/terminal fora da estrutura; adicione `pipeline_dados/scripts` ao `sys.path` (ver Tema 02) ou rode o script pelo caminho completo.
- **Esperar deduplicação ou cruzamento** — não há. Se o mesmo produto existir nas duas empresas, ele aparece duas vezes. Fusão aqui = empilhar.
- **Reexecutar sobrescreve a saída** — o `open(path, "w")` apaga o CSV anterior. Isso é o comportamento esperado de um pipeline reexecutável (idempotente para a mesma entrada), mas significa que edição manual no arquivo processado se perde.

### Checklist

- [ ] Rodei o script da pasta certa e vi os prints de Extract/Transform/Load
- [ ] Conferi 4.446 linhas e as 3.123 datas `Indisponível` no CSV final
- [ ] Sei explicar onde termina o Extract, o Transform e o Load neste script
- [ ] Sei o que este ETL **não** faz (tipos, duplicados, validação)

---

## Tema 04 · APIs HTTP com Requests: GET, headers e paginação

**Fonte:** `projeto_Requests/linguagem_repos.ipynb` (45 células)

### Objetivo

Consumir a API REST do GitHub com a biblioteca **Requests**: fazer GET, ler status e JSON da resposta, autenticar com token no header e paginar resultados que não cabem em uma resposta só.

### Antes de começar

- `pip install requests pandas` (ver aviso do `requirements.txt` no início).
- Internet liberada para `api.github.com`.
- Um token pessoal do GitHub para as chamadas autenticadas (sem token o limite é bem menor — ver Erros comuns). **Nunca escreva o token direto no código**; o jeito certo está no Passo 4.

### Passo a passo

**Passo 1 — Primeiro GET e a anatomia da resposta**

```python
import requests

r = requests.get('https://api.github.com/events')
r              # <Response [200]>
r.url          # 'https://api.github.com/events'
r.status_code  # 200 = sucesso
r.text         # corpo da resposta como texto (JSON em forma de string)
r.json()       # corpo já convertido para list/dict do Python
r.headers      # cabeçalhos da resposta (limites, paginação etc.)
```

> **Conceito — API REST:** você pede um recurso por URL (`/users/{usuario}/repos`) com um método HTTP. **GET** lê, **POST** cria, **PUT** envia/atualiza. A resposta vem com um **status code** (200 sucesso, 201 criado, 403 proibido/limite, 404 não encontrado) e geralmente um corpo em JSON.

**Passo 2 — Consultar um usuário e ler campos do JSON**

```python
perfil = requests.get('https://api.github.com/users/devfelipesantiago')
print(perfil.status_code)                 # 200
print(perfil.json()['login'])             # devfelipesantiago
print(perfil.json()['public_repos'])      # nº de repositórios públicos
print(perfil.json()['created_at'])        # data de criação da conta
```

`public_repos` é a informação-chave para a paginação do Passo 5.

**Passo 3 — Listar repositórios e descobrir o limite de 30**

```python
api_base_url = 'https://api.github.com'
owner = 'amzn'  # organização da Amazon no GitHub
url = f'{api_base_url}/users/{owner}/repos'

response = requests.get(url)
response.status_code      # 200
len(response.json())      # 30  ← só os 30 primeiros!
```

A API devolve **30 itens por página** por padrão. Quem não pagina, analisa só a primeira página achando que pegou tudo — erro clássico de pipeline com API.

**Passo 4 — Autenticar com token no header**

```python
import os

access_token = os.environ['GITHUB_TOKEN']  # token fora do código
headers = {'Authorization': 'Bearer ' + access_token}
```

> ⚠️ **Dois cuidados aqui.** Primeiro: no notebook e no `dados_repos.py` o header foi montado como `'Bearer' + access_token`, **sem o espaço** depois de `Bearer` — assim o GitHub não reconhece a autenticação e a chamada conta como anônima. O formato correto é `'Bearer ' + token`. Segundo: token escrito direto no código vai parar no repositório e fica exposto para sempre no histórico do Git. Use variável de ambiente e, se um token já foi commitado, revogue e gere outro.

**Passo 5 — Paginar até acabar**

No notebook, a primeira versão pede um número fixo de páginas:

```python
repos_list = []
for page_num in range(1, 6):  # páginas 1 a 5
    try:
        url_page = f'{url}?page={page_num}'
        response = requests.get(url_page, headers=headers)
        repos_list.append(response.json())
    except:
        repos_list.append(None)
```

Resultado: `repos_list` é uma **lista de páginas**, e cada página é uma lista de repositórios. O `amazon.csv` salvo tem 150 linhas = 5 páginas × 30.

Para seguidores, o notebook usa a outra estratégia — repetir até vir página vazia:

```python
followers_list = []
page = 1
while True:
    url_page = f'{followers.url}?page={page}'
    response = requests.get(url_page, headers=headers)
    if len(response.json()) == 0:
        break
    followers_list.append(response.json())
    page += 1
```

> **Conceito — duas estratégias de paginação:** (1) calcular quantas páginas existem antes (total ÷ tamanho da página) e pedir todas; (2) pedir até a API devolver lista vazia. A primeira é a que o script do Tema 05 usa; a segunda dispensa saber o total, mas gasta uma chamada extra no fim.

### Resultado esperado

- GETs retornando `200` e JSON legível com `.json()`.
- `len(response.json()) == 30` na listagem sem paginação.
- Depois de paginar, uma lista de páginas pronta para o Tema 05 transformar.

### Erros comuns

- **`403` com "API rate limit exceeded"** — aconteceu no próprio notebook: as chamadas sem autenticação válida estouraram o limite por IP. Causas prováveis aqui: header `Bearer` sem espaço (Passo 4) ou token inválido. Confira `r.headers` para ver o limite restante e autentique corretamente.
- **Achar que pegou tudo com 30 itens** — faltou paginar (Passo 3).
- **`except:` genérico escondendo o erro** — o código captura qualquer exceção e guarda `None` na lista; o problema só aparece depois, ao tentar usar esse `None`. Em pipeline de verdade, registre o erro e o status code.
- **Resposta de erro tratada como dado** — quando a API devolve erro, o JSON é um `dict` com `message`, não uma lista de repositórios. Sem checar `status_code`, o código seguinte quebra de forma confusa (ver Tema 05).
- **Sem `timeout`** — `requests.get(url)` sem timeout pode travar o pipeline para sempre se a rede pendurar. Use `requests.get(url, headers=headers, timeout=30)`.

### Checklist

- [ ] Fiz GET e li `status_code`, `url`, `text`, `json()` e `headers`
- [ ] Vi o limite de 30 itens por página na prática
- [ ] Montei o header `Authorization` com espaço e token fora do código
- [ ] Paginei com `?page=N` e entendi a estrutura lista-de-páginas

---

## Tema 05 · De JSON da API para DataFrame e CSV

**Fonte:** `projeto_Requests/dados_repos.py` (classe `DadosRepositorios`) + trecho final do notebook

### Objetivo

Encapsular a extração da API em uma classe, achatar a lista de páginas em duas colunas (`name`, `language`), montar um **DataFrame do pandas** e salvar um CSV por empresa.

### Antes de começar

- Tema 04 feito, com token válido em variável de ambiente.
- `pandas` instalado.

### Passo a passo

**Passo 1 — A classe guarda dono, URL base e headers**

```python
import os
import pandas as pd
import requests
from math import ceil

class DadosRepositorios:
    def __init__(self, owner):
        self.owner = owner
        self.api_base_url = "https://api.github.com"
        self.access_token = os.environ["GITHUB_TOKEN"]
        self.headers = {"Authorization": "Bearer " + self.access_token}
```

> No arquivo original o token está escrito direto no `__init__` e o header sem o espaço depois de `Bearer`. O trecho acima é a forma corrigida — não copie o token para as anotações nem para código novo.

**Passo 2 — Descobrir quantas páginas pedir**

```python
def lista_repositorio(self):
    repos_list = []
    response = requests.get(f"https://api.github.com/users/{self.owner}")
    num_pages = ceil(response.json()["public_repos"] / 30)

    for page_num in range(1, num_pages + 1):
        try:
            url_page = f"{self.api_base_url}/users/{self.owner}/repos?page={page_num}"
            response = requests.get(url_page, headers=self.headers)
            repos_list.append(response.json())
        except:
            repos_list.append(None)
    return repos_list
```

`ceil(total / 30)` arredonda para cima: 31 repositórios = 2 páginas. É a estratégia (1) de paginação do Tema 04.

**Passo 3 — Achatar páginas em listas simples**

```python
def nomes_repos(self, repos_list):
    return [repositorio["name"]
            for repositorios in repos_list
            for repositorio in repositorios]

def nomes_linguagens(self, repos_list):
    return [repositorio["language"]
            for repositorios in repos_list
            for repositorio in repositorios]
```

> **Conceito — list comprehension aninhada:** o primeiro `for` percorre as páginas, o segundo percorre os repositórios de cada página. É o "achatar" (flatten) da lista-de-páginas em uma lista só. Repare que `language` pode vir `None` (repositório sem linguagem detectada) — no `amazon.csv`, 16 das 150 linhas estão com linguagem vazia.

**Passo 4 — Montar o DataFrame e salvar**

```python
def cria_dataframe(self):
    dados_repositorios = pd.DataFrame(columns=["repoditory_name", "language"])
    dados_repositorios["repoditory_name"] = self.nomes_repos(self.lista_repositorio())
    dados_repositorios["language"] = self.nomes_linguagens(self.lista_repositorio())
    return dados_repositorios
```

E o uso, no fim do arquivo:

```python
amazon_rep = DadosRepositorios("amzn")
ling_mais_usadas = amazon_rep.cria_dataframe()

netflix_rep = DadosRepositorios("netflix")
ling_mais_usadas_netflix = netflix_rep.cria_dataframe()
print(ling_mais_usadas_netflix)

spotify_rep = DadosRepositorios("spotify")
ling_mais_usadas_spotify = spotify_rep.cria_dataframe()
print(ling_mais_usadas_spotify)

ling_mais_usadas.to_csv("dados/amazon.csv", index=False)
ling_mais_usadas_netflix.to_csv("dados/netflix.csv", index=False)
ling_mais_usadas_spotify.to_csv("dados/spotify.csv", index=False)
```

Execute a partir de `projeto_Requests/` (os caminhos `dados/...` são relativos a ela):

```bash
cd projeto_Requests
python dados_repos.py
```

> **Conceito — DataFrame:** tabela em memória com colunas nomeadas, o equivalente programável de uma planilha. `to_csv(..., index=False)` salva sem a coluna de índice numérico. No notebook, o salvamento foi `dados_amz.to_csv('amazon.csv')` **sem** `index=False` — é por isso que o `dados/amazon.csv` do repositório tem uma primeira coluna sem nome com 0, 1, 2... e colunas chamadas `repositoty_name`/`repositoty_language` (grafia do notebook), diferentes das do script (`repoditory_name`/`language`). Ou seja: o CSV salvo veio do notebook, não do script.

### Resultado esperado

- DataFrames impressos para Netflix e Spotify; CSVs em `dados/`.
- No `amazon.csv` atual (150 repositórios): **Python lidera com 45**, seguida de Java (19), 16 sem linguagem, Swift (9), JavaScript/PHP/TypeScript (8 cada).
- ⚠️ Só o `amazon.csv` está no repositório. `netflix.csv` e `spotify.csv` não foram salvos/commitados — ou o script não rodou até o fim, ou os arquivos ficaram de fora.

### Erros comuns

- **Chamar a API duas vezes para o mesmo dado:** `cria_dataframe` chama `lista_repositorio()` uma vez para os nomes e outra para as linguagens. Além de gastar o dobro do limite de chamadas, se um repositório for criado entre as duas chamadas, nomes e linguagens desalinham. Correção: guardar `repos = self.lista_repositorio()` uma vez e passar para os dois métodos.
- **`TypeError` ao iterar página de erro ou `None`:** se uma página falhar, entra `None` (pelo `except`) ou um `dict` de erro (rate limit) na lista; `nomes_repos` então quebra ao tentar `repositorio["name"]`. Cheque `status_code` antes de guardar a página.
- **Header sem espaço / token no código** — ver Tema 04, Passo 4.
- **Coluna de índice indesejada no CSV** — faltou `index=False` no `to_csv`.
- **Grafia das colunas** (`repoditory`, `repositoty`) — não quebra nada, mas vira o nome oficial da coluna para quem consumir o CSV. Padronize para `repository_name` e `language` se for evoluir o projeto.

### Checklist

- [ ] Calculei páginas com `ceil(public_repos / 30)`
- [ ] Achatei a lista de páginas com comprehension aninhada
- [ ] Montei o DataFrame e salvei com `index=False`
- [ ] Sei por que chamar `lista_repositorio()` duas vezes é problema

---

## Tema 06 · Escrevendo na API: POST, PUT e Base64

**Fonte:** `projeto_Requests/manipula_repos.py` (classe `ManipulaRepositorios`) + células finais do notebook

### Objetivo

Usar a API do GitHub para **escrever**: criar um repositório com **POST** e subir arquivos com **PUT**, codificando o conteúdo em **Base64** como a API exige.

### Antes de começar

- Token com permissão de escrita nos repositórios (o mesmo do Tema 04, em variável de ambiente).
- Os CSVs do Tema 05 gerados localmente.
- ⚠️ **Este script cria repositório de verdade na conta do token.** Leia o Passo 3 antes de executar qualquer coisa.

### Passo a passo

**Passo 1 — A classe e os headers de escrita**

```python
import base64
import os
import requests

class ManipulaRepositorios:
    def __init__(self, username):
        self.username = username
        self.api_base_url = "https://api.github.com"
        self.access_token = os.environ["GITHUB_TOKEN"]
        self.headers = {
            "Authorization": "Bearer " + self.access_token,
            "X-GitHub-Api-Version": "2022-11-28",
        }
```

Aqui o header já está com o espaço certo depois de `Bearer` e inclui a versão da API. No arquivo original o token é o placeholder `"seu_token"` — ou seja, do jeito que está commitado, o script **não autentica**.

**Passo 2 — Criar repositório com POST**

```python
def cria_repo(self, nome_repo):
    data = {
        "name": nome_repo,
        "description": "Dados dos repositórios de algumas empresas",
        "private": False,
    }
    response = requests.post(
        f"{self.api_base_url}/user/repos", json=data, headers=self.headers
    )
    print(f"status_code criação do repositório: {response.status_code}")
```

> **Conceito:** POST envia um corpo JSON (`json=data`) descrevendo o que criar. Sucesso na criação é **201 Created** — diferente do 200 de leitura. `private: False` cria repositório **público**.

**Passo 3 — Subir arquivo com PUT + Base64**

```python
def add_arquivo(self, nome_repo, nome_arquivo, caminho_arquivo):
    with open(caminho_arquivo, "rb") as file:
        file_content = file.read()
    encoded_content = base64.b64encode(file_content)

    url = f"{self.api_base_url}/repos/{self.username}/{nome_repo}/contents/{nome_arquivo}"
    data = {
        "message": "Adicionando um novo arquivo",
        "content": encoded_content.decode("utf-8"),
    }
    response = requests.put(url, json=data, headers=self.headers)
    print(f"status_code upload do arquivo: {response.status_code}")
```

> **Conceito — por que Base64:** a API recebe o arquivo dentro de um JSON, e JSON é texto. Base64 converte os bytes do arquivo em texto seguro para viajar no corpo da requisição; o GitHub decodifica do outro lado. A `message` vira a mensagem do commit que a API cria.

**Passo 4 — O uso previsto no fim do arquivo (não execute sem ajustar)**

```python
novo_repo = ManipulaRepositorios("millenagena")  # ← usuário do exemplo, não é o seu
nome_repo = "linguagens-repositorios-empresas"
novo_repo.cria_repo(nome_repo)
novo_repo.add_arquivo(nome_repo, "linguagens_amzn.csv", "dados/linguagens_amzn.csv")
novo_repo.add_arquivo(nome_repo, "linguagens_netflix.csv", "dados/linguagens_netflix.csv")
novo_repo.add_arquivo(nome_repo, "linguagens_spotify.csv", "dados/linguagens_spotify.csv")
```

Antes de rodar, três ajustes obrigatórios:

1. Trocar `"millenagena"` pelo seu usuário (`devfelipesantiago`) — esse nome é do exemplo da aula.
2. Conferir os nomes dos arquivos: o Tema 05 gera `dados/amazon.csv`, `dados/netflix.csv`, `dados/spotify.csv`, mas aqui o script procura `dados/linguagens_*.csv`, que **não existem** na pasta. Do jeito que está, o `open()` quebra com `FileNotFoundError`.
3. Colocar um token válido em variável de ambiente (Passo 1).

### Resultado esperado

- `status_code criação do repositório: 201`
- `status_code upload do arquivo: 201` para cada CSV (arquivo novo).
- Repositório `linguagens-repositorios-empresas` criado na conta, com os três CSVs e commits "Adicionando um novo arquivo".

> **Como é no curso:** a escrita é ensinada na Aula 04 do curso de Requests (POST em `/user/repos`, CSV codificado em Base64 sem quebra de linha, PUT em `/repos/{username}/{repo}/contents/{arquivo}` com `message` e `content`, sucesso = 201) e estruturada na Aula 05 na classe `ManipulaRepositorios` (`cria_repo`/`add_arquivo`, executada com `python3 manipula_repos.py`); há também aula de requisição DELETE. O repositório `linguagens-repositorios-empresas`, com `linguagens_amzn.csv`, `linguagens_netflix.csv` e `linguagens_spotify.csv`, faz parte do curso de Requests.
>
> **Pendência pessoal (a Alura não responde):** se você concluiu essa etapa na sua conta e onde os arquivos foram parar. No estado atual do repositório, não há evidência de execução bem-sucedida (token placeholder, usuário de exemplo, arquivos de entrada inexistentes). As células finais do notebook (POST/PUT) também são esqueleto: usam variáveis não definidas (`name_repo`, `description`, `username`, `file_name` etc.) e não têm saída registrada.

### Erros comuns

- **`401 Unauthorized`** — token placeholder, expirado ou sem permissão de escrita.
- **`422 Unprocessable Entity` ao criar** — repositório com esse nome já existe na conta. O código só imprime o status; trate esse caso se for reexecutar.
- **PUT em arquivo que já existe** — para **atualizar**, a API exige o `sha` da versão atual no corpo da requisição; sem ele, retorna erro. Este código só cria arquivo novo.
- **`FileNotFoundError`** — nomes `linguagens_*.csv` não batem com os gerados no Tema 05 (Passo 4).
- **Criar repositório público sem querer** — `private: False` está fixo no código. Se os dados forem sensíveis, mude para `True` antes de executar.

### Checklist

- [ ] Entendi GET (ler) × POST (criar) × PUT (enviar/atualizar)
- [ ] Sei por que o conteúdo vai em Base64 e o que a `message` vira
- [ ] Ajustei usuário, nomes de arquivo e token antes de executar
- [ ] Conferi 201 na criação e nos uploads

---

## Glossário rápido

| Termo | Significado |
|---|---|
| **ETL** | Extract, Transform, Load: extrair da fonte, transformar/padronizar e carregar no destino |
| **Pipeline** | Sequência automatizada de etapas que leva o dado da fonte até o destino |
| **Data raw / processed** | Dado bruto como chegou / dado depois do tratamento |
| **Fusão (neste projeto)** | Empilhar registros de fontes diferentes após padronizar colunas (union), sem chave de cruzamento |
| **Key mapping** | Dicionário que traduz nomes de coluna de uma fonte para o padrão escolhido |
| **DictReader** | Leitor de CSV que devolve cada linha como dicionário usando o cabeçalho |
| **API REST** | Interface HTTP em que recursos são acessados por URL e método (GET, POST, PUT...) |
| **Status code** | Código numérico da resposta HTTP: 200 ok, 201 criado, 403 proibido/limite, 404 não encontrado |
| **Header** | Cabeçalho da requisição/resposta; é onde vai o token de autenticação |
| **Bearer token** | Formato de autenticação `Authorization: Bearer <token>` |
| **Paginação** | Pedir resultados em páginas (`?page=N`) quando a API limita itens por resposta |
| **Rate limit** | Limite de chamadas por período; estourar gera 403 |
| **DataFrame** | Tabela em memória do pandas, com colunas nomeadas |
| **Base64** | Codificação que transforma bytes em texto, usada para enviar arquivo dentro de JSON |
| **Idempotente** | Pipeline que, reexecutado com a mesma entrada, produz o mesmo resultado sem duplicar |

## Conferido com os cursos da Alura

- **Cursos e aulas:** "Pipeline de dados: combinando Python e orientação a objeto" (6 aulas) e "Python e APIs: conhecendo a biblioteca Requests" (5 aulas), listadas no início deste documento.
- **Fusão das empresas:** é conteúdo de aula em vídeo ("Combinando os dados" na Aula 05 e "Unindo os dados" na Aula 06 do curso de OO), não um desafio único de fusão; os desafios são de encapsulamento e refatoração, e o "Faça como eu fiz" pede identificar as etapas do pipeline, transformá-las em funções e utilizar o pipeline (extrair, transformar e salvar).
- **Netflix/Spotify e repositório final:** fazem parte do curso de Requests — o repositório `linguagens-repositorios-empresas` recebe os três CSVs (`linguagens_amzn.csv`, `linguagens_netflix.csv`, `linguagens_spotify.csv`).
- **Ambiente oficial:** WSL2/Ubuntu 22.04, VS Code, Python 3.10.6, venv, `requests==2.28.2`, `pandas==2.0.0`. O `requirements.txt` atual continua não reproduzindo esse ambiente (sem pandas, com pacotes de sistema).

## Pendências pessoais

- Confirmar se você gerou os CSVs de Netflix e Spotify e se criou/populou o repositório `linguagens-repositorios-empresas` na sua conta — isso é histórico da sua execução, não consta no curso nem neste repositório.

## Modelo para os próximos temas

```markdown
## Tema XX · Nome do tema

**Fonte:** arquivo(s) do repositório

### Objetivo
### Antes de começar
### Passo a passo
### Resultado esperado
### Erros comuns
### Checklist
- [ ] ...
```
