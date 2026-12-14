# Governança de dados: metadados (Alura)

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
| 01 | O que são metadados, tipos e dicionário de dados | Anotada |
| 02 | Metadados de dados não estruturados: imagens e vídeos | Anotada |
| 03 | Metadados em arquivos Parquet: schema, alteração e persistência | Anotada |
| 04 | Gestão de metadados: repositório central e metadados ativos | Anotada |
| 05 | Aprofundando na gestão de metadados | Anotada |

> **Títulos oficiais das aulas:** 01 “O que são metadados”; 02 “Extraindo Metadados”; 03 “Metadados em dados estruturados”; 04 “Como gerir metadados”; 05 “Aprofundando na gestão de metadados”. A divisão por temas acima segue a numeração do notebook do curso (`Notebooks/Curso de metadados 1.1.ipynb`: itens 2.3–2.5, 3.1–3.4 e 4.1–4.2) e as anotações originais.

## O contexto do curso

O curso trabalha com três bases concretas, e cada uma mostra um tipo de metadado:

| Base | Formato | O que ela ensina |
|---|---|---|
| Resultados da liga japonesa de futebol masculino (2012–2022) | `results.parquet` | Dicionário de dados e metadados embutidos no Parquet |
| Foto de celular (`20240314_225158.jpg`) e vídeo do YouTube | Imagem / vídeo | Metadados de dados não estruturados (EXIF e snippet) |
| Dados de refugiados da ONU/ACNUR (`dataset.txt`) | Texto separado por `;` | Repositório central de metadados |

- **Problema central:** sem metadados, um conjunto de dados vira uma tabela de números sem significado — não dá para saber o que cada coluna representa, de onde veio nem se pode confiar.
- **Meta:** aprender a descrever, extrair, embutir e gerir metadados para que outras pessoas consigam encontrar e interpretar os dados.
- **Arquivos do curso:** ficam em `Governança de dados/Notebooks/dados/` neste repositório. Nas anotações originais os caminhos eram do Colab (`/content/...`); no notebook salvo eles já estão como `./dados/...`. Use o caminho do seu ambiente.

---

## Aula 01 · O que são metadados, tipos e dicionário de dados

### Objetivo

Entender o que são metadados, reconhecer os tipos por função e criar um dicionário de dados completo (coluna, descrição e valores possíveis) para a base da liga japonesa usando pandas.

### Antes de começar

- Python com pandas instalado (`import pandas as pd`).
- Arquivo `results.parquet` acessível (no repositório: `Notebooks/dados/results.parquet`).

### Conceito central: dados sobre os dados

**Metadados são informações que descrevem e fornecem contexto sobre outros dados.** São "dados sobre os dados".

- **Função:** ajudam a interpretar, organizar e navegar de forma mais eficiente em um conjunto de dados.
- **Contexto:** sem metadados, é difícil entender o que os dados representam. Um conjunto de dados sem nomes de colunas ou ordem clara é complexo de trabalhar, pois falta o contexto que os metadados fornecem.
- **Organização:** permitem categorizar e relacionar dados.

Metadados estão presentes em boa parte do que consumimos e são cruciais para a compreensão e interação com os dados. Dois exemplos do dia a dia:

**Ingresso de cinema**

- **Dado:** o filme que você vai assistir.
- **Metadados:** tipo da sessão (2D, 3D), poltrona, sala, data e horário. Essas informações ajudam a encontrar seu lugar e entender a sessão.

**Livro**

- **Dado:** o conteúdo do livro (o texto).
- **Metadados:** título, subtítulo, autor, editora, ano de publicação, local de publicação, categoria (ficção científica, romance). Essas informações ajudam a entender o livro e a organizá-lo em uma biblioteca.

### Passo 1 — Sentir o problema: dados sem metadados

O notebook abre removendo os nomes das colunas para mostrar como a base fica ilegível:

```python
# Importando bibliotecas
import pandas as pd

# Lendo o arquivo PARQUET
df = pd.read_parquet("./dados/results.parquet")

# Removendo os nomes das colunas (simulando dados sem metadados)
df.columns = ["", "", "", "", "", "", ""]

# Removendo o índice das linhas do dataframe
df.head(15).style.hide(axis="index")
```

**Resultado esperado:** uma tabela de valores soltos, impossível de interpretar. É esse o problema que o restante da aula resolve.

### Passo 2 — Reconhecer os tipos de metadados por função

| Tipo | Para que serve | Exemplo |
|---|---|---|
| **Administrativos** | Auxiliam na administração do recurso de informação; ligados à aquisição e a direitos de reprodução | Data de compra de um livro pela biblioteca |
| **Descritivos** | Descrevem os dados | Gênero de um livro (romance, poesia), título |
| **De preservação** | Ajudam a preservar a informação da melhor forma ou pelo máximo de tempo | Livro digitalizado: data da digitalização, tipo de scanner usado, cuidados com a cópia física |
| **Técnicos** | Comuns em dados digitais; descrevem a estrutura | Numa tabela: tipo do dado (string, número inteiro, ponto flutuante, categórico), banco de dados a que pertence. Essenciais para entender como lidar com os dados do ponto de vista da tecnologia da informação |
| **De uso** | Informações sobre quem acessou ou interagiu com o dado | Lista de pessoas que leram um livro em uma biblioteca; nomes de pessoas com acesso a um dado digital; quem interagiu com um dado via query em um database |
| **De negócio** | Possivelmente os mais importantes: ajudam a entender as regras de negócio nas quais o dado está inserido | Saber se dados de livros são de vendas de uma empresa ou de estoque de um sebo virtual, explicando o "porquê" do armazenamento |

### Passo 3 — Entender o dicionário de dados

Mesmo com nomes de colunas e alguns valores, a compreensão completa dos dados ainda pode ser limitada sem informações adicionais. O **dicionário de dados** fornece descrições detalhadas para cada coluna, facilitando a interpretação.

- É um documento crucial que descreve colunas, tipos de dados e regras, tornando dados desconhecidos mais fáceis de trabalhar e interpretar.
- Pode estar embutido nos dados ou ser um documento separado.
- **Objetivo principal:** tornar o conhecimento sobre um conjunto de dados acessível a outros usuários, criando novos metadados para facilitar a compreensão.

### Passo 4 — Criar o dicionário da liga japonesa

Primeiro, retome os dados com os metadados (nomes de colunas de volta):

```python
dados = pd.read_parquet("./dados/results.parquet")
dados.head(5)
```

**4.1. Criar o DataFrame vazio** que servirá como dicionário:

```python
dicionario = pd.DataFrame()
```

**4.2. Adicionar os nomes das colunas** do dataset original:

```python
dicionario['coluna'] = dados.columns
```

Resultado:

|   | coluna   |
|---|----------|
| 0 | Season   |
| 1 | DateTime |
| 2 | Home     |
| 3 | Away     |
| 4 | HG       |
| 5 | AG       |
| 6 | Res      |

**4.3. Adicionar as descrições** de cada coluna:

```python
descricoes = [
    'Temporada na qual a partida foi disputada',
    'Data e hora na qual a partida foi disputada',
    'Time da casa',
    'Time visitante',
    'Quantidade de gols marcados pelo time da casa em tempo regular',
    'Quantidade de gols marcados pelo time visitante em tempo regular',
    'Resultado da partida'
]
dicionario['descricoes'] = descricoes
```

**4.4. Analisar os valores possíveis** de cada coluna antes de documentar:

```python
# Quantidade de temporadas no dataset
dados.Season.value_counts()

# Quantidade de times que jogaram em casa
dados.Home.unique()

# Quantidade de times que jogaram fora de casa
dados.Away.unique()

# Gols marcados pelo time da casa
dados.HG.max()

# Quantidade de gols marcados pelo time visitante
dados.AG.max()

# Quantidade de resultados possíveis
dados.Res.unique()
```

O que a análise revela:

- **Season:** `dados.Season.value_counts()` revela dados de 2012 a 2022.
- **DateTime:** intervalo de 2012 a 2022.
- **Home/Away:** `dados.Home.unique()` e `dados.Away.unique()` listam os times.
- **HG/AG:** `dados.AG.max()` e `dados.HG.max()` mostram que o máximo de gols é 8 (intervalo 0–8).
- **Res:** `dados.Res.unique()` mostra `'A'` (visitante ganha), `'H'` (casa ganha), `'D'` (empate).

**4.5. Incorporar os valores possíveis** ao dicionário:

```python
dicionario['valores_possiveis'] = [
    "2012-2022",
    "2012-2022",
    """'Gamba Osaka', 'Sanfrecce Hiroshima', 'Nagoya Grampus', 'Sagan Tosu', 'Hokkaido Consadole Sapporo', 'Vegalta Sendai', 'Kawasaki Frontale', 'Omiya Ardija', 'Kashima Antlers', 'Urawa Reds', 'Yokohama F. Marinos', 'Shimizu S-Pulse', 'Iwata', 'Vissel Kobe', 'FC Tokyo', 'Oita Trinita', 'Kofu', 'Shonan Bellmare', 'Tokushima', 'Yamaga', 'Montedio Yamagata', 'Avispa Fukuoka', 'V-Varen Nagasaki', 'Yokohama FC', 'Kyoto'""",
    """'Vissel Kobe', 'Urawa Reds', 'Shimizu S-Pulse', 'Cerezo Osaka', 'Iwata', 'Kashima Antlers', 'Albirex Niigata', 'FC Tokyo', 'Yokohama F. Marinos', 'Omiya Ardija', 'Gamba Osaka', 'Kawasaki Frontale', 'Kashiwa Reysol', 'Vegalta Sendai', 'Sanfrecce Hiroshima', 'Sagan Tosu', 'Hokkaido Consadole Sapporo', 'Nagoya Grampus', 'Kofu', 'Shonan Bellmare', 'Oita Trinita', 'Tokushima', 'Yamaga', 'Montedio Yamagata', 'Avispa Fukuoka', 'V-Varen Nagasaki', 'Verdy', 'Yokohama FC', 'Kyoto'""",
    "0-8",
    "0-8",
    "A: time visitante ganha, H: time da casa ganha, D: empate"
]
```

### Resultado esperado

| | coluna | descricoes | valores_possiveis |
|---|---|---|---|
| 0 | Season | Temporada na qual a partida foi disputada | 2012-2022 |
| 1 | DateTime | Data e hora na qual a partida foi disputada | 2012-2022 |
| 2 | Home | Time da casa | [Lista de times] |
| 3 | Away | Time visitante | [Lista de times] |
| 4 | HG | Quantidade de gols marcados pelo time da casa em tempo regular | 0-8 |
| 5 | AG | Quantidade de gols marcados pelo time visitante em tempo regular | 0-8 |
| 6 | Res | Resultado da partida | A: time visitante ganha, H: time da casa ganha, D: empate |

### Anotações rápidas: o que um dicionário de dados completo contém

**O que são?**

- Repositório centralizado de metadados (dados sobre os dados).
- Descrevem elementos de dados em detalhes.

**Conteúdo típico** (exemplo de um campo):

- **Nome do campo:** `ID_Cliente`
- **Tipo de dado:** INTEGER
- **Formato:** NNNNN (5 dígitos numéricos)
- **Descrição:** identificador único para cada cliente.
- **Origem:** sistema CRM.
- **Regras de validação:** não nulo, valor > 0.
- **Relações:** chave primária na tabela Clientes, chave estrangeira na tabela Pedidos.
- **Contexto de uso:** usado para rastrear pedidos e histórico de compras.

**Importância fundamental:**

1. **Integridade e qualidade dos dados** — garante que os dados sejam consistentes e confiáveis; ajuda a identificar e corrigir erros e redundâncias.
2. **Comunicação clara** — cria uma linguagem comum entre equipes (negócio, TI, analistas); evita ambiguidades e mal-entendidos.
3. **Governança de dados** — base para políticas e procedimentos de gestão de dados; essencial para conformidade regulatória (ex.: LGPD, HIPAA).
4. **Suporte ao desenvolvimento de sistemas** — guia para desenvolvedores na criação e estruturação de bancos de dados; facilita a manutenção e evolução de sistemas.

### Erros comuns

- **Descrever a coluna sem olhar os valores:** a descrição de `Res` só faz sentido depois de ver `'A'`, `'H'`, `'D'` com `unique()`. Analise primeiro, documente depois.
- **Listas de tamanhos diferentes:** `descricoes` e `valores_possiveis` precisam ter exatamente um item por coluna (7 aqui), senão o pandas levanta erro de comprimento.
- **Achar que nome de coluna basta:** `HG` e `AG` não se explicam sozinhos; sem descrição e valores possíveis, o próximo usuário adivinha.

### Checklist

- [ ] Sei explicar metadado com os exemplos do ingresso e do livro.
- [ ] Sei diferenciar os 6 tipos de metadados por função.
- [ ] Criei o dicionário com coluna, descrições e valores possíveis.
- [ ] Analisei os valores reais (`value_counts`, `unique`, `max`) antes de documentar.

---

## Aula 02 · Metadados de dados não estruturados: imagens e vídeos

### Objetivo

Extrair metadados de uma imagem com Pillow/EXIF (incluindo o dispositivo de captura) e de um vídeo do YouTube, entendendo por que metadados são ainda mais importantes quando o dado não tem estrutura fixa.

### Antes de começar

- Biblioteca Pillow instalada.
- Arquivo de imagem do curso (`Notebooks/dados/20240314_225158.jpg` neste repositório; no Colab era `/content/20240314_225158.jpg`).
- Um link de vídeo do YouTube para a parte de vídeos.

### Conceito central: dado sem estrutura precisa de contexto

Diferente dos dados estruturados, que possuem uma estrutura rígida, **dados não estruturados** (como imagens e vídeos) não têm uma estrutura fixa. Sem colunas nem schema, são os metadados que fornecem contexto e informações descritivas — essenciais para compreender as características técnicas e o contexto de captura (dispositivo, data/hora).

### Passo 1 — Preparar o ambiente e carregar a imagem

```bash
pip install Pillow
```

No notebook do curso a instalação foi feita com `%pip install Pillow`. Depois, importe as funções necessárias e crie o objeto de imagem passando o caminho do arquivo:

```python
from PIL import Image
from PIL.ExifTags import TAGS

foto = Image.open('./dados/20240314_225158.jpg')
```

### Passo 2 — Acessar os metadados básicos da imagem

```python
# Caminho do arquivo
foto.filename
# Exemplo: '/content/20240314_225158.jpg'

# Tamanho da imagem (largura, altura)
foto.size
# Exemplo: (4000, 3000)

# Altura da imagem
foto.height
# Exemplo: 3000

# Largura da imagem
foto.width
# Exemplo: 4000

# Formato da imagem
foto.format
# Exemplo: 'JPEG'

# Modo de cores
foto.mode
# Exemplo: 'RGB'
```

### Passo 3 — Aprofundar: extrair os metadados EXIF

O EXIF guarda informações do dispositivo de captura. `getexif()` devolve um dicionário indexado por códigos numéricos; `TAGS` traduz cada código para o nome legível:

```python
# Obtenção dos metadados da imagem:
metadados = foto.getexif()

# Iteração e exibição dos metadados conhecidos:
for tag_id, tag_name in TAGS.items():
    if tag_id in metadados:
        print(tag_name, ":", metadados[tag_id])
```

**Exemplos de metadados extraídos:**

```text
ImageWidth 4000
ImageLength 3000
Make samsung
Model Galaxy S23 Ultra
DateTime 2024:03:14 22:51:57
Outros: Orientação, Resolução (X e Y), Unidades de Resolução, Software.
```

### Passo 4 — Extrair metadados de um vídeo do YouTube

1. Acesse a ferramenta **MW Metadata**: https://mattw.io/youtube-metadata/
2. Copie o link do vídeo (exemplo do curso: https://www.youtube.com/watch?v=-CbFz9cvWhE).
3. Cole no site e clique em **Submit**.

**O que explorar no resultado:**

- **Informações visuais:** thumbnail, título, canal, data e hora de publicação, tempo desde a publicação.
- **Detalhes do conteúdo:** tags associadas, categoria, idioma (identificado pelo YouTube).
- **Identificação:** ID único do vídeo.
- **Estatísticas:** visualizações, curtidas, favoritos, comentários.
- **Outros dados:** geolocalização, status do vídeo (público/privado), adequação para crianças.

### Passo 5 — Trazer os metadados do vídeo para o notebook

Os metadados brutos da seção **"Snippet"** do site vêm em formato semelhante a JSON — um dicionário de dados com informações estruturadas — e podem ser colados direto numa célula do notebook. No notebook do curso, o snippet colado é do vídeo "Guia de Carreira: Engenharia de Dados", publicado em 2023-11-21, e começa assim:

```python
{
    "publishedAt": "2023-11-21T18:36:31Z",
    "channelId": "UCo7EHzKF2zDFWszw7Dg4mPw",
    "title": "Guia de Carreira: Engenharia de Dados",
    "description": "...",
    # ... restante do snippet (tags, categoria, thumbnails etc.)
}
```

**Por que isso importa:**

- **Organização:** o YouTube utiliza dicionários de dados para cada vídeo, contendo metadados sobre descrição, aspectos técnicos (resolução, thumbnail), tags e contexto de negócios.
- **Extração avançada:** detalhes técnicos extraídos por inteligência artificial ou aprendizado de máquina (ex.: identificação automática da linguagem).
- **Dados não estruturados:** essenciais para organizar e estruturar informações de vídeos, facilitando a compreensão e interpretação.

> **Conclusão da aula:** a prática de analisar metadados de vídeos do YouTube, combinada com o conhecimento do conteúdo, proporciona uma compreensão mais completa e detalhada. A integração entre conhecimento de negócios e metadados bem estruturados permite uma compreensão abrangente do conteúdo.

### Resultado esperado

- Da imagem: atributos básicos (`size`, `format`, `mode`) e EXIF com fabricante, modelo do aparelho e data/hora da foto.
- Do vídeo: página de metadados no MW Metadata e o snippet em formato de dicionário dentro do notebook.

### Erros comuns

- **Esquecer de instalar o Pillow:** sem ele, `from PIL import Image` falha. Instale antes de importar.
- **Caminho do arquivo errado:** `/content/...` só existe no Colab; localmente use o caminho real (ex.: `./dados/20240314_225158.jpg`).
- **EXIF vazio:** imagens baixadas de redes sociais ou editadas costumam ter o EXIF removido; `getexif()` retorna vazio e o laço não imprime nada. Use a foto original do celular para reproduzir o exemplo.
- **Imprimir só os códigos do EXIF:** sem cruzar com `TAGS`, você vê números em vez de nomes como `Make` e `Model`.

### Checklist

- [ ] Instalei o Pillow e carreguei a imagem com `Image.open`.
- [ ] Li os metadados básicos (tamanho, formato, modo de cores).
- [ ] Extraí o EXIF e identifiquei aparelho e data/hora da captura.
- [ ] Extraí os metadados de um vídeo e reconheci a estrutura do snippet.

---

## Aula 03 · Metadados em arquivos Parquet: schema, alteração e persistência

### Objetivo

Compreender os metadados em dados estruturados para identificação e compreensão eficientes: acessar o schema de um arquivo `.parquet` com PyArrow, criar metadados novos, substituí-los no schema e persistir a alteração gravando um novo arquivo.

### Antes de começar

- Biblioteca PyArrow instalada.
- Arquivo `results.parquet` (o mesmo da Aula 01).

### Conceito central: o Parquet carrega os próprios metadados

Arquivos `.parquet` contêm metadados do esquema, colunas e partições. O `schema` é a forma mais simples de armazenamento, com informações técnicas da base. Diferente do dicionário de dados da Aula 01 (documento separado), aqui os metadados podem viver **dentro do próprio arquivo**, sem a necessidade de um dataset separado: é possível adicionar metadados no schema, nas colunas e nas partições.

### Passo 1 — Ler o Parquet com PyArrow e acessar o schema

```python
# Importando a biblioteca PyArrow
import pyarrow.parquet as pq

# Lendo os dados
dados = pq.read_table('./dados/results.parquet')
# 'dados' armazena o conteúdo do arquivo results.parquet

# Criação do objeto schema:
schema = dados.schema

# Acesso ao schema:
schema

# Retorno (exemplo):
# Season: string
# DateTime: timestamp[us, tz=GMT]
# Home: string
# Away: string
# HG: int32
# AG: int32
# Res: string
# Informações: coluna e tipo de dado (ex: Season: string, HG: int32).

# Metadados do schema
# Acesso aos metadados do schema:
print(schema.metadata)

# Retorno: None (indica que este esquema específico não possui
# metadados adicionais, mas poderia ter).
```

### Passo 2 — Entender schemas: banco de dados × arquivo Parquet

Schemas são estruturas fundamentais para definir a organização dos dados, com aplicações distintas em bancos de dados e arquivos Parquet.

**Schemas em bancos de dados**

- **Função:** estrutura que define a organização dos dados em tabelas.
- **Componentes:** tipos de dados (ex.: INT, VARCHAR(255), DATE); relações entre tabelas (chaves primárias e estrangeiras); restrições (ex.: NOT NULL, UNIQUE).
- **Propósito:** plano ou modelo para armazenamento e estrutura de dados; garantia de integridade e consistência dos dados; eficiência em consultas transacionais; base para normalização (eliminação de redundâncias).

```sql
-- Exemplo (SQL - Criação de Tabela):
CREATE TABLE Clientes (
    ID INT PRIMARY KEY,
    Nome VARCHAR(100) NOT NULL,
    Email VARCHAR(255) UNIQUE,
    DataNascimento DATE
);
-- Este schema define a estrutura da tabela Clientes.
```

**Schemas em arquivos Parquet**

- **Função:** define a estrutura dos dados armazenados em formato colunar.
- **Propósito:** otimização para armazenamento e consulta de grandes volumes de dados (Big Data); compressão eficiente de dados; leitura seletiva de colunas (melhora o desempenho); flexibilidade para evolução dos dados (adições/modificações sem reescrita completa).

```python
# Exemplo (PySpark - Definição de Schema)
from pyspark.sql.types import StructType, StructField, StringType, IntegerType

schema = StructType([
    StructField("id", IntegerType(), True),
    StructField("nome", StringType(), True),
    StructField("cidade", StringType(), True)
])
# Este schema seria aplicado ao ler ou escrever um arquivo Parquet.
# Este schema define a estrutura de dados para um arquivo Parquet,
# especificando colunas e seus tipos.
```

**Principais diferenças**

| Característica | Schemas de Bancos de Dados | Schemas de Arquivos Parquet |
| :-------------------- | :------------------------------------------------------- | :--------------------------------------------------------- |
| Contexto de Uso | Dados relacionais, consultas transacionais. | Análise de dados em larga escala (Big Data). |
| Foco Principal | Integridade, consistência, normalização. | Performance de leitura, economia de armazenamento. |
| Formato | Geralmente tabular (linhas e colunas). | Colunar (dados de uma coluna armazenados juntos). |
| Flexibilidade | Mais rígidos, planejamento detalhado. | Mais flexíveis, suportam evolução de dados. |
| Complexidade | Frequentemente mais complexos para requisitos de integridade. | Mais focados na eficiência de armazenamento e leitura. |

### Passo 3 — Criar novos metadados e substituir os do schema

Os metadados são criados como um dicionário Python. A função `replace_schema_metadata()` aplica os novos metadados ao schema:

```python
# Exemplo de criação de metadados
metadados_parquet = {
    "autor": "Pedro",
    "origem": "Dados de resultados da liga japonesa de futebol masculino",
    "data_de_ingestao": "04/05/2024",
    "palavras_chave": "Esportes, Futebol, Japao, Liga Japonesa, Resultados por temporada",
    "descricao": "Esse conjunto de dados informa sobre resultados das partidas da liga japonesa de futebol masculino entre os anos de 2012 a 2022.",
}

# Observação importante: as chaves do dicionário (como 'descricao' e
# 'data_de_ingestao') devem ser mantidas sem acentos, pois o arquivo
# .parquet não os processa corretamente.

# Substituindo os metadados existentes: a função
# replace_schema_metadata() é utilizada para aplicar os novos
# metadados ao schema.
dados = dados.replace_schema_metadata(metadados_parquet)

# Verificando as alterações: após a substituição, os metadados podem
# ser verificados acessando o atributo metadata do schema.
dados.schema.metadata

# Retorno esperado (exemplo):
# {b'autor': b'Pedro', b'origem': b'Dados de resultados da liga japonesa de futebol masculino', b'data_de_ingestao': b'04/05/2024', b'palavras_chave': b'Esportes, Futebol, Jap\xc3\xa3o, Liga Japonesa, Resultados por temporada', b'descricao': b'Esse conjunto de dados informa sobre resultados das partidas da liga japonesa de futebol masculino entre os anos de 2012 a 2022.'}
```

> **Item 3.3:** não existe como título no curso. Na Aula 03, o item 3 é “Para saber mais: Schemas”: schema de banco relacional organiza tabelas, tipos, relações e restrições voltado a integridade e consistência; schema Parquet define tipos em formato colunar, com compressão, leitura seletiva de colunas e evolução flexível sem reescrever o arquivo todo — voltado a análise em grande escala.

### Passo 4 — Persistir: gravar o novo arquivo Parquet

Alterar o objeto em memória não muda o arquivo em disco. Para que as alterações nos metadados sejam persistidas, é necessário sobrescrever usando `pq.write_table()`:

```python
# Sobrescrevendo as alterações no arquivo .parquet
pq.write_table(dados, './dados/novos_dados_liga_japonesa.parquet')

# Isso cria um novo arquivo .parquet com os metadados atualizados.
```

### Resultado esperado

- `dados.schema` lista as 7 colunas com seus tipos (`Season: string`, `HG: int32` etc.).
- Antes da alteração, `schema.metadata` retorna `None`; depois de `replace_schema_metadata()`, retorna o dicionário com chaves e valores em bytes (`b'autor': b'Pedro'`...).
- Um novo arquivo `novos_dados_liga_japonesa.parquet` gravado, já carregando os metadados.

### Erros comuns

- **Acentos nas chaves do dicionário:** chaves como `'descrição'` ou `'data_de_ingestão'` não são processadas corretamente pelo Parquet. Use `descricao` e `data_de_ingestao`.
- **Esquecer de gravar:** `replace_schema_metadata()` só altera o objeto em memória. Sem `pq.write_table()`, o arquivo em disco continua sem metadados.
- **Estranhar os bytes no retorno:** chaves e valores voltam como `b'...'` — é o formato de armazenamento do Parquet, não um erro.
- **Confundir schema de banco com schema de arquivo:** um garante integridade transacional; o outro, performance de leitura colunar. A tabela de diferenças do Passo 2 resume.

### Checklist

- [ ] Li o Parquet com PyArrow e acessei `dados.schema`.
- [ ] Verifiquei que `schema.metadata` começava como `None`.
- [ ] Criei o dicionário de metadados sem acentos nas chaves.
- [ ] Substituí com `replace_schema_metadata()` e confirmei em `dados.schema.metadata`.
- [ ] Persistei gravando `novos_dados_liga_japonesa.parquet` com `pq.write_table()`.

---

## Aula 04 · Gestão de metadados: repositório central e metadados ativos

### Objetivo

Entender o desafio de gerir metadados de muitas bases, criar um repositório central de metadados com pandas (base da ONU + liga japonesa) e diferenciar as metodologias de metadados passivos e ativos.

### Antes de começar

- pandas importado.
- Arquivo `dataset.txt` com os dados da ONU (no repositório: `Notebooks/dados/dataset.txt`; no Colab era `/content/dataset.txt`).

### Conceito central: o desafio da gestão em escala

Ao lidar com múltiplas bases de dados, a gestão de metadados pode ser complexa. Dicionários de dados separados ou metadados embutidos (como em arquivos Parquet) podem gerar o dobro de arquivos ou não ser aplicáveis a todos os formatos.

**Solução proposta:** criar um único **repositório centralizado** para todos os metadados das bases de dados. Isso simplifica a gestão e permite que pesquisadores encontrem e interpretem dados de forma eficiente.

### Passo 1 — Conhecer a nova base: dados de refugiados da ONU

Uma nova base de dados sobre refugiados da ONU é usada para entender a aplicação prática da gestão de metadados. O arquivo `dataset.txt` é importado com pandas, com separador `;`:

```python
import pandas as pd

dados_onu = pd.read_csv('./dados/dataset.txt', sep=';')

# Exploração inicial: primeiras linhas para compreender a estrutura
dados_onu.head()
```

**Exemplo de resultado:**

| Country or territory of asylum or residence | Country or territory of origin | Year | Refugees* | Refugees assisted by UNHCR | Total refugees and people in refugee-like situations** | Total refugees and people in refugee-like situations assisted by UNHCR |
|---|---|---|---|---|---|---|
| Afghanistan | Iran (Islamic Rep. of) | 2021.0 | 38.0 | 38.0 | 38.0 | 38.0 |
| Afghanistan | Pakistan | 2021.0 | 72188.0 | 123.0 | 72188.0 | 123.0 |
| Albania | China | 2021.0 | 5.0 | 0.0 | 5.0 | 0.0 |
| Albania | Iraq | 2021.0 | 5.0 | 0.0 | 5.0 | 0.0 |

**Entendimento das colunas:**

- **Country or territory of asylum or residence:** país de asilo ou residência.
- **Country or territory of origin:** país de origem.
- **Year:** ano da coleta do dado.
- **Refugees\*:** quantidade de pessoas refugiadas (com asterisco indicando definição da Convenção das Nações Unidas de 1951 e Protocolo de 1967, e Estatuto do ACNUR).
- **Refugees assisted by UNHCR:** refugiados assistidos pelo ACNUR.
- **Total refugees and people in refugee-like situations:** total de refugiados e pessoas em situação de refúgio (com asterisco indicando definição da categoria).
- **Total refugees and people in refugee-like situations assisted by UNHCR:** total de refugiados e pessoas em situação de refúgio assistidos pelo ACNUR.

**Tipos de dados observados:** colunas com informações de países (texto), ano (numérico) e quantidade de pessoas (números inteiros).

### Passo 2 — Criar o repositório central de metadados

O repositório é um DataFrame onde cada linha descreve uma base inteira (não cada coluna). Comece criando o DataFrame e adicionando os metadados da base "Dados sobre pessoas refugiadas":

```python
# Criação do DataFrame para o repositório
metadados = pd.DataFrame()

# Adição de metadados para a base "Dados sobre pessoas refugiadas"
metadados['nome_fisico'] = ['dataset.txt']          # nome do arquivo
metadados['nome_logico'] = ['Dados sobre pessoas refugiadas']  # nome mais amigável
metadados['descricao'] = ['Essa base possui informações sobre refugiados e pessoas em situação de refúgio coletadas pelo ACNUR, órgão da ONU especializado no tema']
metadados['palavras_chave'] = ['Relações Internacionais, ONU, Refugiados, Direitos Humanos']
```

Resultado:

| nome_fisico | nome_logico | descricao | palavras_chave |
|---|---|---|---|
| dataset.txt | Dados sobre pessoas refugiadas | Essa base possui informações sobre refugiados e pessoas em situação de refúgio coletadas pelo ACNUR, órgão da ONU especializado no tema | Relações Internacionais, ONU, Refugiados, Direitos Humanos |

### Passo 3 — Adicionar as bases já trabalhadas ao repositório

Um repositório central só faz sentido com todas as bases. No notebook, a liga japonesa entra como segunda linha:

```python
# Adicionando as bases que já trabalhamos ao repositório central
liga_japonesa = [
    "results.parquet",
    "Resultados da liga de futebol japonesa",
    "Essa base possui informações sobre resultados das partidas da liga japonesa de futebol masculino entre os anos de 2012 a 2022.",
    "Esportes, Liga Japonesa, Futebol, Resultados esportivos",
]

# Trazendo os dados para dentro do repositório central
metadados.loc[1] = liga_japonesa

metadados
```

> **Objetivo do repositório central:** ter um único local para pesquisar e encontrar informações sobre diversas bases de dados disponíveis; garantir que pesquisadores possam encontrar dados ou solicitar a adição de novas bases; centralizar o acesso à informação sobre as bases de dados do laboratório.

> **Item 4.2:** “Criando metadados de negócio” não existe como título no curso. Na Aula 04, o item 2 é “Trabalhando com dados da ONU”: metadados de negócio explicam colunas e termos em linguagem compreensível, enquanto os técnicos descrevem tipos, formatos e localização; dicionários separados se desatualizam, ao contrário dos metadados embutidos no Parquet. O exemplo usa o conjunto de refugiados (`dataset.txt`, separado por `;`, com país de origem/destino, ano, sexo, faixa etária e tipo refugiado/asilado). A criação prática vem no item seguinte, o repositório central, com os campos `nome_fisico`, `nome_logico`, `descricao` e `palavras_chave` salvos em CSV como repositório único consultável.

### Passo 4 — Metodologias de gestão: passivos × ativos

**Repositório central de metadados**

- Um único lugar para pesquisadores buscarem metadados de diversas bases.
- A eficácia depende da organização, suas competências, capacidades e objetivos.

**Metadados ativos**

- **Proposta:** metadados presentes em todos os lugares onde os dados são importantes.
- **Objetivo:** resolver a ineficiência de metadados em locais de difícil acesso.
- **Princípio:** "Metadados devem ir em todos os lugares em que uma base for importante."

**Comparativo**

| | Metadados passivos | Metadados ativos |
|---|---|---|
| Onde ficam | Escondidos em catálogos de dados e repositórios centrais | Acompanham os dados onde quer que sejam utilizados |
| Foco | Metadados técnicos e descritivos | Metadados de negócio, para auxiliar usuários na navegação e compreensão do contexto |
| Exemplo | Para acessar os metadados de uma base, é preciso primeiro acessar o computador onde estão armazenados e depois comparar com os dados no servidor | Os metadados já estão disponíveis diretamente dentro da ferramenta de uso: ao usar uma ferramenta de Business Intelligence (BI), os metadados necessários já estariam acessíveis na própria ferramenta ao importar os dados |

**Benefícios dos metadados ativos**

- Melhora a qualidade de vida dos usuários dos dados.
- Voltada para o usuário final, que utilizará os dados para pesquisa ou análise.
- Acesso aos metadados em qualquer etapa da pesquisa, da extração à análise de resultados.

### Passo 5 — Características principais dos metadados ativos

- **Always On (sempre ativos):** metadados ativos estão sempre disponíveis e novos metadados são gerados continuamente com base no uso das bases de dados. Um exemplo é a identificação das colunas mais utilizadas em consultas.
- **Inteligência:** a geração de metadados ativos é inteligente, ou seja, eles são criados conforme a necessidade da base de dados. Isso ajuda a destacar informações relevantes, especialmente para novos usuários.
- **Orientados para ação:** os metadados ativos são criados para ajudar o usuário final a atingir seus objetivos. Um exemplo é a alteração de um metadado para indicar se uma base de dados está atualizada ou desatualizada.
- **Abertos por padrão:** metadados ativos são acessíveis por qualquer pessoa e ferramenta que possa utilizá-los, geralmente por meio de APIs que conectam repositórios de metadados a ferramentas de Business Intelligence (BI).

### Resultado esperado

- Base da ONU carregada e colunas compreendidas (países, ano, quantidades e o significado dos asteriscos).
- Repositório central com 2 linhas (ONU e liga japonesa) e 4 colunas: `nome_fisico`, `nome_logico`, `descricao`, `palavras_chave`.
- Diferença clara entre metadados passivos (catálogo escondido) e ativos (acompanham o dado, foco em negócio).

### Erros comuns

- **Separador errado na leitura:** `dataset.txt` usa `;`. Sem `sep=';'`, o pandas lê tudo como uma coluna só.
- **Confundir nome físico com nome lógico:** `dataset.txt` é o arquivo; "Dados sobre pessoas refugiadas" é o nome que o pesquisador entende. O repositório guarda os dois.
- **Repositório que ninguém encontra:** metadado passivo escondido em catálogo de difícil acesso é o problema que os metadados ativos tentam resolver — documentar não basta, precisa estar onde o dado é usado.

### Checklist

- [ ] Carreguei a base da ONU com `sep=';'` e entendi cada coluna.
- [ ] Criei o repositório central com nome físico, nome lógico, descrição e palavras-chave.
- [ ] Adicionei a liga japonesa como segunda base do repositório.
- [ ] Sei diferenciar metadados passivos e ativos e citar as 4 características dos ativos.

---

## Glossário rápido

| Termo | Significado |
|---|---|
| **Metadados** | Informações que descrevem e dão contexto a outros dados — "dados sobre os dados" |
| **Metadados administrativos** | Ligados à administração do recurso: aquisição, direitos de reprodução |
| **Metadados descritivos** | Descrevem o conteúdo (título, gênero, categoria) |
| **Metadados de preservação** | Ajudam a preservar a informação pelo máximo de tempo (digitalização, scanner, cuidados) |
| **Metadados técnicos** | Descrevem a estrutura: tipos de dado, banco de origem, schema |
| **Metadados de uso** | Quem acessou ou interagiu com o dado |
| **Metadados de negócio** | Regras e contexto de negócio: o "porquê" do dado existir |
| **Dicionário de dados** | Documento (ou estrutura embutida) que descreve colunas, tipos, descrições, valores possíveis e regras de um conjunto de dados |
| **Valores possíveis** | Conjunto ou intervalo de valores que uma coluna pode assumir (ex.: `Res` ∈ {A, H, D}) |
| **Dados não estruturados** | Dados sem estrutura fixa, como imagens e vídeos |
| **EXIF** | Metadados embutidos em fotos: aparelho, data/hora, dimensões, orientação |
| **Snippet** | Bloco de metadados de um vídeo (título, canal, tags, categoria) em formato semelhante a JSON |
| **Schema** | Estrutura que define a organização dos dados: colunas e tipos (Parquet) ou tabelas, relações e restrições (banco de dados) |
| **Parquet** | Formato de arquivo colunar, otimizado para leitura e compressão em Big Data, que carrega metadados no próprio arquivo |
| **PyArrow** | Biblioteca Python para ler/escrever Parquet e manipular o schema e seus metadados |
| **`replace_schema_metadata()`** | Função do PyArrow que substitui os metadados do schema de uma tabela em memória |
| **Repositório central de metadados** | Único local que cataloga as bases disponíveis (nome físico, nome lógico, descrição, palavras-chave) |
| **Nome físico × nome lógico** | Nome do arquivo (`dataset.txt`) × nome amigável para pessoas ("Dados sobre pessoas refugiadas") |
| **Metadados passivos** | Ficam em catálogos/repositórios, com foco técnico e descritivo |
| **Metadados ativos** | Acompanham o dado onde ele é usado, com foco em negócio; always on, inteligentes, orientados para ação e abertos por padrão |

## Modelo para as próximas aulas

```markdown
## Aula XX · Nome da aula

### Objetivo

### Antes de começar

### Passo a passo

### Código

### Resultado esperado

### Erros comuns

### Checklist

- [ ]
```
