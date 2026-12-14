# Introdução a Data Science com Python (Alura)

> **Objetivo destas anotações:** ser um guia prático de consulta. Quem ler deve conseguir entender os conceitos e executar os passos mesmo sem ter assistido às aulas.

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

## Progresso por tema

Estas anotações foram montadas a partir dos notebooks e do código já existentes nesta pasta. Por isso a divisão é por **tema**, na ordem em que o conteúdo aparece nos arquivos; o mapeamento para os cursos oficiais está logo após a tabela.

| Tema | Conteúdo | Fonte nesta pasta | Status |
|---|---|---|---|
| 01 | Introdução ao Python: notebook, `print`, variáveis e tipos | `Fundamentos de python/Aula_2-Python_Data_Science.ipynb` | Anotado |
| 02 | Manipulando dados: números, strings e coleta com `input` | idem | Anotado |
| 03 | Estruturas condicionais e operadores | idem | Anotado |
| 04 | Estruturas de repetição: `while`, `for`, `break`, `continue` | idem | Anotado |
| 05 | Estruturas de dados: listas e dicionários | idem | Anotado |
| 06 | Bibliotecas: `pip`, importação, Matplotlib e Random | `Aula_01_Python_para_Data_Science.ipynb` | Anotado |
| 07 | Funções: built-in, `def`, `return`, lambda e `map` | idem | Anotado |
| 08 | Estruturas compostas, `zip` e comprehensions | idem | Anotado |
| 09 | Lidando com exceções: `try/except/else/finally` e `raise` | idem | Anotado |
| 10 | Orientação a Objetos: classes, métodos e propriedades | `Fundamentos de python/Orientação a Objetos/` | Anotado |

**Cursos oficiais e ordem das aulas:**

1. **Python para Dados: primeiros passos** — Temas 01 a 05, nesta ordem: Começando com Python; Manipulando dados no Python; Estruturas condicionais; Estruturas de repetição; Estruturas de dados.
2. **Python para Dados: trabalhando com funções, estruturas de dados e exceções** — Temas 06 a 09, nesta ordem: Bibliotecas; Funções; Estruturas de dados; Lidando com exceções.
3. **Python: aplicando a Orientação a Objetos** — curso separado, da área de Back-End, correspondente ao Tema 10. Suas aulas são: Classes; Construtor e instanciando objetos; Property e métodos de classe; Importando classe e composição; Consolidando os conhecimentos.

## O contexto dos estudos

Não há uma empresa fictícia única: o fio condutor dos exemplos é uma **escola/turma de estudantes** (notas, médias, aprovação, cadastro), com desvios para salários de funcionários, loja, restaurante e biblioteca. Os exercícios de fixação estão nos dois notebooks **Hora da prática**:

- `Fundamentos de python/Hora da pratica.ipynb` — exercícios das aulas de introdução, manipulação de dados, condicionais, repetição e estruturas de dados (inclui projetos como calculadora, votação, temperaturas e análise de gastos).
- `Hora da prática.ipynb` — exercícios de bibliotecas, funções, estruturas compostas e exceções (sorteios, tokens, notas de skatistas, gastos de viagem, NLP, divisão de colunas de um experimento).

**Escopo desta pasta:** a base da linguagem Python voltada a dados — variáveis, estruturas de controle, listas/dicionários, funções, bibliotecas, tratamento de erros e os primeiros passos de Orientação a Objetos.

**Fora do escopo (não aparece nos arquivos):** Pandas/NumPy em profundidade (o NumPy só é importado em um exercício), leitura de arquivos CSV, SQL, estatística e Machine Learning.

---

## Tema 01 · Introdução ao Python: notebook, `print`, variáveis e tipos

### Objetivo

Executar código Python em um notebook, imprimir valores na tela, criar variáveis e reconhecer os tipos básicos (`int`, `float`, `str`, `bool`).

### Antes de começar

- Um ambiente de notebook aberto (o curso usa o **Google Colaboratory**; localmente, Jupyter/VS Code servem).
- Saber que cada célula de código roda com **Shift + Enter** e que a última expressão da célula é exibida sem precisar de `print`.

### Passo a passo

**Passo 1 — Primeiro contato com o notebook.** Uma célula só com um número ou uma variável mostra o valor; `print()` mostra texto e vários valores de uma vez.

**Passo 2 — Criar e atualizar variáveis.** Variável é um nome que guarda um valor; atribuir de novo substitui o valor anterior.

**Passo 3 — Descobrir o tipo com `type()`.** Antes de operar um valor, confirme o tipo: somar número com texto, por exemplo, gera erro.

**Passo 4 — Juntar tudo numa ficha.** Combine variáveis de tipos diferentes num mesmo `print`.

### Código

```python
print('Olá mundo!')
print('Mirla', 23)

idade = 5
print(idade)
idade = 10
print(idade)          # a variável guarda o último valor atribuído

i = 5
type(i)               # int
f = 9.8
type(f)               # float
s = 'Mirla'
type(s)               # str
b = True
type(b)               # bool

nome_aluno = 'Fabricio Daniel'
idade_aluno = 15
media_aluno = 8.45
situacao_aprovado = True
print(nome_aluno, idade_aluno, media_aluno, situacao_aprovado)
```

Exemplo numérico do notebook (folha de pagamento de uma escola):

```python
q_seguranca, s_seguranca = 5, 3000
q_docente, s_docente = 16, 6000
q_diretoria, s_diretoria = 1, 12500

total_empregados = q_seguranca + q_docente + q_diretoria
media = (q_seguranca*s_seguranca + q_docente*s_docente + q_diretoria*s_diretoria) / total_empregados
```

### Resultado esperado

- `print('Olá mundo!')` exibe o texto sem aspas.
- `type()` retorna `int`, `float`, `str` e `bool` conforme o valor.
- A média salarial ponderada sai como número decimal (`float`), porque a divisão `/` sempre gera `float`.

### Erros comuns

- **Esquecer as aspas no texto:** `print(Olá)` gera `NameError` — sem aspas, o Python procura uma variável com esse nome.
- **Confundir `=` com comparação:** `=` atribui; comparação é `==` (Tema 03).
- **Nome de variável com espaço ou acento:** use `snake_case` (`nome_aluno`, `media_aluno`).
- **Rodar células fora de ordem:** se uma célula usa uma variável criada em outra, rode a de criação antes, senão vem `NameError`.

### Checklist

- [ ] Imprimi texto e números com `print()`.
- [ ] Criei variáveis dos 4 tipos e confirmei com `type()`.
- [ ] Atualizei o valor de uma variável e vi o novo valor.
- [ ] Fiz os exercícios da Aula 1 do `Hora da pratica.ipynb` (imprimir nome, data de nascimento, ano atual).

---

## Tema 02 · Manipulando dados: números, strings e coleta com `input`

### Objetivo

Operar números, limpar e transformar textos com métodos de string e coletar dados da pessoa usuária convertendo o tipo corretamente.

### Antes de começar

- Tema 01 concluído (variáveis e tipos).
- Entender que **métodos de string não alteram o texto original**: eles retornam um texto novo, que precisa ser guardado numa variável.

### Passo a passo

**Passo 1 — Strings e seus métodos de limpeza.** Os quatro métodos praticados: `upper()` (maiúsculas), `lower()` (minúsculas), `strip()` (remove espaços das pontas) e `replace(antigo, novo)` (troca trechos). Eles podem ser encadeados.

**Passo 2 — Coletar dados com `input()`.** Tudo que o `input()` recebe é **texto (`str`)**, mesmo que a pessoa digite um número.

**Passo 3 — Converter na coleta.** Envolva o `input()` com `int()` ou `float()` quando o dado for numérico, e confirme com `type()`.

**Passo 4 — Formatar a saída com f-string.** `f'... {variavel} ...'` mistura texto e valores sem concatenação manual.

### Código

```python
texto = '  Geovana Alessandra dias Sanyos '
texto.upper()                 # '  GEOVANA ALESSANDRA DIAS SANYOS '
texto.lower()
texto.strip()                 # remove os espaços das pontas
texto.replace('y', 't')       # corrige o sobrenome
texto                         # o original continua igual!

texto = texto.strip().replace('y', 't').upper()   # encadeando e guardando
texto
```

```python
nome = input('Escreva seu nome: ')

ano_entrada = input('Escreva o ano de ingresso do(a) estudante: ')
type(ano_entrada)             # str — mesmo digitando número

ano_entrada = int(input('Escreva o ano de ingresso do(a) estudante: '))
type(ano_entrada)             # int

nota_entrada = float(input('Digite a nota do teste de ingresso: '))
print(f'Ano de entrada {ano_entrada} - nota do teste de ingresso {nota_entrada}')
```

### Resultado esperado

- Depois do encadeamento, `texto` vira `'GEOVANA ALESSANDRA DIAS SANTOS'` (sem espaços nas pontas).
- `ano_entrada` convertido permite contas (ex.: `2026 - ano_entrada`); sem converter, a conta gera `TypeError`.

### Erros comuns

- **Somar texto com número:** `'10' + 5` gera `TypeError`. Converta antes com `int()`/`float()`.
- **Achar que o método alterou a variável:** `texto.strip()` sozinho não muda `texto`; é preciso `texto = texto.strip()`.
- **Converter texto não numérico:** `int('abc')` gera `ValueError` (tratamento no Tema 09).
- **Vírgula decimal:** digite `8.5`, não `8,5` — o `float()` espera ponto.

### Checklist

- [ ] Usei `upper`, `lower`, `strip` e `replace`, inclusive encadeados.
- [ ] Coletei nome, idade e altura com `input()` e converti os numéricos.
- [ ] Montei uma calculadora com os operadores `+ - * / ** // %` e média ponderada (exercícios da Aula 2 do Hora da prática).
- [ ] Editei frases com os métodos de string nos 10 exercícios de "Editando textos".

---

## Tema 03 · Estruturas condicionais e operadores

### Objetivo

Tomar decisões no código com `if/elif/else`, combinando condições com operadores lógicos (`and`, `or`, `not`) e de pertencimento (`in`).

### Antes de começar

- Saber coletar e converter dados (Tema 02).
- Lembrar que a indentação (4 espaços) define o que pertence a cada bloco — em Python ela é sintaxe, não estética.

### Passo a passo

**Passo 1 — `if/else` simples.** Se a condição for verdadeira, roda o bloco do `if`; senão, o do `else`. Exemplo: comparar idades e aprovar/reprovar pela média.

**Passo 2 — Várias faixas com `elif`.** Para três situações (aprovado / recuperação / reprovado), encadeie com `elif` em vez de vários `if` soltos — com `if` soltos, mais de um bloco pode rodar ou o `else` pode casar com o `if` errado.

**Passo 3 — Operadores lógicos.** `and` exige tudo verdadeiro; `or` basta um; `not` inverte.

**Passo 4 — Pertencimento com `in`.** Verifica se um valor está dentro de um texto ou lista.

### Código

```python
idade_maria = int(input('Digite a idade da Maria: '))
idade_beatriz = int(input('Digite a idade da Beatriz: '))
if idade_maria > idade_beatriz:
    print('Maria é mais velha que Beatriz.')
```

```python
media = float(input('Digite a média: '))
if media >= 6:
    print('Aprovado')
elif 6 > media >= 4:        # comparação encadeada: 4 <= media < 6
    print('Recuperação')
else:
    print('Reprovado')
```

```python
t1 = t2 = True
f1 = f2 = False

if t1 and t2:
    print('expressão verdadeira')
if f1 or f2:
    print('expressão verdadeira')   # não roda: os dois são False
if not t1:
    print('expressão verdadeira')   # não roda: not True = False
```

```python
lista = 'José da Silva, Maria Oliveira, Pedro Martins, Ana Souza, ...'
nome_1 = 'Mariana Rodrigues'
if nome_1 in lista:
    print(f'{nome_1} está na lista')
else:
    print(f'{nome_1} não está na lista')
```

### Resultado esperado

- Média `7` → `Aprovado`; média `5` → `Recuperação`; média `3` → `Reprovado`. Só **uma** mensagem por execução.
- O `in` encontra o nome dentro do texto mesmo ele sendo parte de uma frase maior.

### Erros comuns

- **Usar `=` no lugar de `==`** dentro do `if`: gera `SyntaxError`.
- **Esquecer os dois-pontos** no fim da linha do `if/elif/else`.
- **Indentação inconsistente:** misturar tab e espaços gera `IndentationError`.
- **Vários `if` em vez de `elif`:** o notebook mostra a versão com `if` separados imprimindo resultado errado; prefira a cadeia `if/elif/else` para faixas exclusivas.

### Checklist

- [ ] Classifiquei média em aprovado/recuperação/reprovado com `elif`.
- [ ] Testei `and`, `or`, `not` e `in` com exemplos próprios.
- [ ] Fiz os exercícios da Aula 3 do Hora da prática (maior número, vogal/consoante, par/ímpar com `%`, turno, triângulo, desconto de combustível).

---

## Tema 04 · Estruturas de repetição: `while`, `for`, `break`, `continue`

### Objetivo

Repetir tarefas com `while` (enquanto a condição valer) e `for` (para cada item de uma sequência), controlando o laço com `break` e `continue`.

### Antes de começar

- Condicionais (Tema 03), porque o `while` depende de uma condição de parada.
- Saber que `range(1, 11)` gera de 1 até 10 — o limite final **não** entra.

### Passo a passo

**Passo 1 — `while` com contador.** Inicialize o contador antes, teste a condição e **atualize o contador dentro do laço** — esquecer a atualização cria loop infinito.

**Passo 2 — `while` coletando dados.** O mesmo padrão serve para pedir notas de vários estudantes, por exemplo 3 vezes.

**Passo 3 — `for` com `range`.** Quando a quantidade de repetições é conhecida, o `for` é mais direto e não precisa de contador manual.

**Passo 4 — `continue` e `break`.** `continue` pula para a próxima volta; `break` sai do laço na hora.

### Código

```python
contador = 1
while contador <= 10:
    print(contador)
    contador = contador + 1     # sem esta linha: loop infinito
```

```python
contador = 1
while contador <= 3:
    nota_1 = float(input('Digite a 1° nota: '))
    nota_2 = float(input('Digite a 2° nota: '))
    print(f'Média: {(nota_1 + nota_2) / 2}')
    contador += 1
```

```python
for contador in range(1, 11):
    print(contador)             # imprime de 1 a 10
```

```python
for i in range(1, 6):
    if i == 4:
        continue                # pula o 4
    print(i)                    # 1, 2, 3, 5

for i in range(1, 6):
    if i == 4:
        break                   # para antes do 4
    print(i)                    # 1, 2, 3
```

### Resultado esperado

- O `while` e o `for` de contagem imprimem os mesmos números de 1 a 10.
- Com `continue`, o 4 some da saída; com `break`, a contagem termina no 3.

### Erros comuns

- **Loop infinito:** condição que nunca fica falsa (contador não atualizado). Interrompa a célula (botão stop) e corrija.
- **`range` fora por um:** `range(1, 10)` vai até 9. Para incluir o 10, use `range(1, 11)`.
- **Indentação do corpo do laço:** o que deve repetir precisa estar indentado dentro do `while/for`.

### Checklist

- [ ] Contei de 1 a 10 com `while` e com `for`.
- [ ] Coletei notas repetidas vezes com os dois laços.
- [ ] Testei `break` e `continue` e sei a diferença.
- [ ] Fiz os exercícios da Aula 4 do Hora da prática (intervalo entre números, fatorial, tabuada, primos, eleição com 20 funcionários).

---

## Tema 05 · Estruturas de dados: listas e dicionários

### Objetivo

Guardar coleções de dados em listas (ordenadas, por posição) e dicionários (por chave), acessando, fatiando, alterando e percorrendo os elementos.

### Antes de começar

- Laços `for` (Tema 04) para percorrer as coleções.
- Saber que a **primeira posição é o índice 0** e que índices negativos contam do fim (`-1` é o último).

### Passo a passo

**Passo 1 — Criar e acessar lista.** Uma lista pode misturar tipos (nome, notas, situação). Acesse por índice e altere atribuindo na posição.

**Passo 2 — Strings também são sequências.** Dá para indexar letras e quebrar texto em lista com `split()`.

**Passo 3 — Fatiar com `[inicio:fim]`.** O fim não entra: `lista[1:4]` pega as posições 1, 2 e 3.

**Passo 4 — Métodos de manipulação.** `append` adiciona um item; `extend` adiciona vários; `insert(pos, item)` insere numa posição; `pop(pos)` remove e retorna; `remove(item)` remove pelo valor; `index(item)` acha a posição; `sort()` ordena no lugar; `len()` conta os elementos.

**Passo 5 — Dicionário: chave → valor.** Acesse, altere e crie chaves com `dicionario['chave']`; remova com `pop('chave')`.

**Passo 6 — Percorrer dicionário.** `keys()` (chaves), `values()` (valores) e `items()` (pares) combinam com `for`. Valores podem ser listas — aí o laço é duplo.

**Passo 7 — Ajudantes.** `sum()` soma uma lista de números; `help()` mostra a documentação; `dir()` lista os métodos de um objeto.

### Código

```python
lista = ['Fabricio Daniel', 9.5, 9.0, 8.0, True]
lista[0]        # 'Fabricio Daniel'
lista[-1]       # True (último)
lista[3] = 10.0
media = (lista[1] + lista[2] + lista[3]) / 3

for item in lista:
    print(item)
```

```python
linguagem = 'Python'
print(linguagem[0], linguagem[1], linguagem[-1])   # P y n

duvida = 'Quem veio antes? O ovo? Ou foi a serpente?'
lista_palavras = duvida.split()        # quebra nos espaços
lista_palavras = duvida.split('?')     # quebra no '?'
```

```python
len(lista)
lista[1:4]      # posições 1, 2 e 3
lista[:3]       # do início até a posição 2
lista[3:]       # da posição 3 até o fim
lista[:]        # cópia da lista inteira

lista.append(media)            # adiciona UM item no fim
lista.extend([10.0, 8.0, 9.0]) # adiciona os três itens
lista.append([10.0, 8.0, 9.0]) # adiciona a lista como UM item aninhado
lista.remove([10.0, 8.0, 9.0]) # remove esse item pelo valor
```

```python
raca_caes = ['Labrador Retriever', 'Bulldog Francês', 'Pastor Alemão', 'Poodle']
raca_caes.insert(1, 'Golden Retriever')
raca_caes.pop(1)                    # remove e retorna 'Golden Retriever'
raca_caes.index('Pastor Alemão')    # posição do item
raca_caes.sort()                    # ordena alfabeticamente, no lugar
raca_caes
```

```python
cadastro = {'matricula': 2000168933, 'dia_cadastro': 25, 'mês_cadastro': 10, 'turma': '2E'}
cadastro['matricula']
cadastro['turma'] = '2G'            # altera valor existente
cadastro['modalidade'] = 'EAD'      # cria chave nova
cadastro.pop('turma')               # remove a chave e retorna o valor

cadastro.keys()
cadastro.values()
cadastro.items()

for chave, valor in cadastro.items():
    print(chave, valor)
```

```python
loja = {'nomes': ['televisão', 'celular', 'notebook', 'geladeira', 'fogão'],
        'precos': [2000, 1500, 3500, 4000, 1500]}

for chave, elementos in loja.items():
    print(f'Chave: {chave}\nElementos:')
    for dado in elementos:
        print(dado)

precos = [100.0, 400.0, 200.0]
soma = sum(precos)      # 700.0
help(print)
dir([1, 2, 3])          # métodos disponíveis para listas
```

### Resultado esperado

- `lista[1:4]` retorna 3 elementos, nunca o da posição 4.
- `append([10.0, 8.0, 9.0])` cria um item que é outra lista; `extend` espalha os valores. Essa diferença é o erro clássico do tema.
- O laço com `items()` imprime cada chave com seu valor, e o laço duplo imprime os elementos das listas dentro do dicionário `loja`.

### Erros comuns

- **Índice fora da lista:** `lista[10]` numa lista de 5 itens gera `IndexError`.
- **Chave inexistente no dicionário:** `cadastro['turma']` depois do `pop` gera `KeyError` (tratamento no Tema 09).
- **`append` vs `extend`:** append de lista aninha; extend concatena.
- **`sort()` não retorna a lista:** ele ordena no lugar e retorna `None`; não faça `lista = lista.sort()`.
- **Alterar a lista enquanto percorre** com `for`: pode pular elementos; prefira criar uma lista nova.

### Checklist

- [ ] Acessei, fatiei e alterei listas por índice (inclusive negativo).
- [ ] Usei `append`, `extend`, `insert`, `pop`, `remove`, `index`, `sort` e `len`.
- [ ] Criei dicionário, alterei/criei/removi chaves e percorri com `keys/values/items`.
- [ ] Fiz os exercícios da Aula 5 do Hora da prática (gastos da empresa, primos, dicionário de vendas, abono de 10%, idades por setor).

---

## Tema 06 · Bibliotecas: `pip`, importação, Matplotlib e Random

### Objetivo

Instalar bibliotecas com `pip`, importá-las (com e sem alias, ou só uma função) e usar Matplotlib para um gráfico de barras e Random para sorteios.

### Antes de começar

- Notebook aberto (o `%pip` é comando de célula de notebook; no terminal usa-se `pip install ...` sem o `%`).
- Saber consultar documentação: o curso insiste nisso — PyPI (pypi.org), docs do Python e `help()` dentro do próprio notebook.

### Passo a passo

**Passo 1 — Instalar com `pip`.** Sem versão instala a mais recente; com `==` fixa a versão (importante para reproduzir o ambiente).

**Passo 2 — Importar.** Três formas: biblioteca inteira (`import matplotlib`), com alias (`import matplotlib.pyplot as plt`) e só uma função (`from random import choice`).

**Passo 3 — Conferir a versão** com `matplotlib.__version__` quando algo se comporta diferente do esperado.

**Passo 4 — Exemplo 1: gráfico de barras** com as notas de três estudantes (`plt.bar`).

**Passo 5 — Exemplo 2: sorteio** de um estudante para apresentar o trabalho, com `choice`, consultando `help(choice)` antes.

### Código

```python
# Instalando a biblioteca matplotlib pelo pip (célula de notebook)
%pip install matplotlib

# Instalando uma versão específica
%pip install matplotlib==3.6.2
```

```python
import matplotlib
matplotlib.__version__

import matplotlib.pyplot as plt
plt.show()
```

```python
estudantes = ["João", "Maria", "José"]
notas = [8.5, 9, 6.5]
plt.bar(x=estudantes, height=notas)
```

```python
estudantes_2 = ["João", "Maria", "José", "Ana"]

from random import choice
help(choice)                    # documentação da função, sem sair do notebook

estudante = choice(estudantes_2)
estudante
```

### Resultado esperado

- O gráfico mostra três barras com alturas 8.5, 9 e 6.5, rotuladas com os nomes.
- `choice` retorna um nome da lista — a cada execução pode sair outro, porque é sorteio.

### Erros comuns

- **`ModuleNotFoundError`:** a biblioteca não está instalada no ambiente onde o notebook roda; instale com `%pip` na mesma sessão.
- **Usar o nome errado após alias:** importou `as plt`, então é `plt.bar`, não `matplotlib.pyplot.bar` (esse continua válido só se importado sem alias).
- **Instalar no terminal e rodar em outro ambiente:** notebook e terminal podem usar Pythons diferentes; o `%pip` garante o ambiente do notebook.
- **Esquecer de importar antes de usar:** `plt` sem import gera `NameError`.

### Checklist

- [ ] Instalei uma biblioteca com `%pip`, inclusive fixando versão.
- [ ] Importei das três formas e conferi `__version__`.
- [ ] Gere o gráfico de barras e o sorteio com `choice`.
- [ ] Fiz os exercícios da Aula 1 do `Hora da prática.ipynb` (instalar matplotlib 3.7.1, importar numpy como `np`, sorteios, token par, salada de frutas, raiz quadrada, área do jardim).

---

## Tema 07 · Funções: built-in, `def`, `return`, lambda e `map`

### Objetivo

Usar funções embutidas do Python, criar funções próprias com parâmetros e retorno, documentá-las com type hints e docstring, e aplicar lambda com `map` sobre listas.

### Antes de começar

- Listas e dicionários (Tema 05): os exemplos calculam média de notas guardadas nessas estruturas.
- Entender a diferença entre **imprimir** (`print`, só mostra) e **retornar** (`return`, entrega o valor para ser reutilizado).

### Passo a passo

**Passo 1 — Funções built-in.** `sum`, `len`, `round`, `type`, `print`, `list`, `zip`, `map` já vêm com o Python. Situação do curso: média das notas trimestrais de um estudante guardadas num dicionário.

**Passo 2 — Criar função sem parâmetros** com `def nome():` e chamar com `nome()`.

**Passo 3 — Função com parâmetros:** os valores entram pelos parênteses e a mesma função serve para notas diferentes, inclusive recebendo uma lista inteira.

**Passo 4 — Retornar valor com `return`.** Sem `return`, a função devolve `None` (o notebook confere com `type(resultado)`). Com `return`, dá para guardar, formatar e até retornar dois valores de uma vez (média e situação), desempacotando na chamada.

**Passo 5 — Type hints, valor padrão e docstring.** Anotar tipos (`lista: list) -> float`), dar valor padrão ao parâmetro e documentar com docstring deixa a função reutilizável e legível.

**Passo 6 — Lambda e `map`.** Lambda é função anônima de uma linha. Sozinha ela não se aplica a uma lista: quem aplica item a item é o `map`, e o resultado vira lista com `list(...)`.

### Código

```python
notas = {"1º Trimestre": 8.5, "2º Trimestre": 7.5, "3º Trimestre": 9}

soma = sum(notas.values())
quantidade = len(notas)
media = round(soma / quantidade, 2)
media
```

```python
def media():
    calculo = (10 + 9 + 8) / 3
    print(calculo)

media()
```

```python
def media(nota_1, nota_2, nota_3):
    calculo = (nota_1 + nota_2 + nota_3) / 3
    print(calculo)

media(3, 6, 9)
```

```python
notas = [8.5, 9.0, 6.0, 10.0]

def media(lista):
    calculo = sum(lista) / len(lista)
    print(calculo)          # só mostra; quem chama recebe None

resultado = media(notas)
type(resultado)             # NoneType
```

```python
def media(lista):
    calculo = sum(lista) / len(lista)
    return calculo          # agora o valor volta para quem chamou

resultado = media(notas)
resultado
```

```python
notas = [6.0, 7.0, 9.0, 5.0]

def boletim(lista):
    media = sum(lista) / len(lista)
    if media >= 6:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"
    return (media, situacao)

media, situacao = boletim(notas)     # desempacotando os dois retornos
print(f"O(a) estudante atingiu uma média de {media} e foi {situacao}.")
```

```python
def media(lista: list = [0]) -> float:
    """Função para calcular a média de notas passadas por uma lista

    lista: list, default [0]
      Lista com as notas para calcular a média
    return = calculo: float
      Média calculada
    """
    calculo = sum(lista) / len(lista)
    return calculo
```

```python
nota = 8
qualitativo = lambda nota: nota + 0.5
qualitativo(nota)           # 8.5

notas = [6.0, 7.0, 9.0, 5.5, 8.0]
qualitativo = 0.5
notas_qualitativas = list(map(lambda x: x + qualitativo, notas))
notas_qualitativas          # cada nota acrescida de 0.5
```

### Resultado esperado

- A média trimestral sai arredondada em 2 casas (`8.33`).
- `boletim([6.0, 7.0, 9.0, 5.0])` retorna média `6.75` e situação `Aprovado`.
- O `map` com lambda devolve a lista inteira transformada, sem laço manual.

### Erros comuns

- **Confundir `print` com `return`:** função que só imprime devolve `None`; se o resultado será usado depois, retorne.
- **Chamar sem os argumentos:** `media()` numa versão sem valor padrão gera `TypeError` — foi assim que o notebook motivou o parâmetro com padrão `[0]`.
- **Aplicar lambda direto na lista:** `lambda x: x + 0.5` recebendo a lista tenta somar lista com número; use `map` para aplicar item a item (o notebook mostra esse erro de propósito).
- **`map` sem o iterável:** `map(lambda x: x + qualitativo)` sem a lista também gera erro; a forma certa é `map(funcao, lista)`.
- **Valor padrão mutável:** `lista=[0]` funciona no exemplo, mas listas como padrão são compartilhadas entre chamadas — em código real prefira `None` e trate dentro da função.

### Checklist

- [ ] Calculei média com `sum`, `len` e `round` a partir de um dicionário.
- [ ] Criei funções sem parâmetro, com parâmetros e com `return` (inclusive retorno duplo).
- [ ] Documentei uma função com type hints e docstring.
- [ ] Usei lambda + `map` para transformar uma lista.
- [ ] Fiz os exercícios da Aula 2 do `Hora da prática.ipynb` (tabuada, múltiplos de 3, quadrados com lambda/map, notas de skatistas, nomes completos, gastos de viagem).

---

## Tema 08 · Estruturas compostas, `zip` e comprehensions

### Objetivo

Trabalhar com listas de listas e listas de tuplas, parear sequências com `zip` e gerar listas/dicionários novos com list e dict comprehension.

### Antes de começar

- Listas, dicionários (Tema 05) e funções (Tema 07) — os exemplos reaproveitam a função `media`.
- Saber que **tupla** é como uma lista, mas imutável: depois de criada, não dá para alterar os itens.

### Passo a passo

**Passo 1 — Lista de listas.** Situação do curso: as notas da turma vêm numa lista única misturando nome e 3 notas de cada estudante. Separando nomes e notas e agrupando de 3 em 3, cada estudante vira uma sublista; o acesso é com dois índices (`notas[0][2]` = terceira nota do primeiro estudante).

**Passo 2 — Tuplas e desempacotamento.** Cadastro como tupla, acesso por índice (inclusive negativo) e desempacotamento em variáveis nomeadas.

**Passo 3 — Lista de tuplas.** Gerar código de cada estudante (inicial + número aleatório com `randint`) e guardar pares `(nome, codigo)`.

**Passo 4 — List comprehension.** `[expressao for item in lista]` gera lista nova numa linha; com `if` no fim, filtra; com `if/else` na expressão, classifica. É assim que saem as médias da turma, os candidatos a bolsa (média ≥ 8) e a situação de cada um.

**Passo 5 — `zip` para parear.** `zip(nomes, medias)` junta as duas listas posição a posição; `list(...)` materializa. Atenção: o `zip` para na lista **mais curta** (no exemplo, 6 códigos e 4 frutas geram só 4 pares). Com `zip(*lista_de_tuplas)` dá para separar de volta em duas listas.

**Passo 6 — Dict comprehension.** `{chave: valor for ...}` monta o cadastro final como dicionário de colunas (Notas, Média Final, Situação, Estudante) — o formato que depois vira tabela/DataFrame.

### Código

```python
notas_turma = ["João", 8.0, 9.0, 10.0, "Maria", 9.0, 7.0, 6.0,
               "José", 3.4, 7.0, 7.0, "Cláudia", 5.5, 6.6, 8.0, "Ana", 6.0, 10.0, 9.5]

nomes = []
notas_juntas = []
for i in range(len(notas_turma)):
    if i % 4 == 0:                  # a cada 4 itens, um nome
        nomes.append(notas_turma[i])
    else:
        notas_juntas.append(notas_turma[i])

notas = []
for i in range(0, len(notas_juntas), 3):   # agrupa de 3 em 3
    notas.append([notas_juntas[i], notas_juntas[i + 1], notas_juntas[i + 2]])

notas[0]        # notas do João
notas[0][2]     # terceira nota do João
```

```python
cadastro = ("Júlia", 23, "São Paulo", "SP", "Python para DS 1")
print(cadastro[0])      # Júlia
print(cadastro[-1])     # Python para DS 1

nome, idade, cidade, estado, turma = cadastro
print(f"A estudante {nome} tem {idade} anos e mora em {cidade}-{estado}.")
```

```python
from random import randint

estudantes = ["João", "Maria", "José", "Cláudia", "Ana"]

def gera_codigo():
    return str(randint(0, 999))

codigo_estudantes = []
for i in range(len(estudantes)):
    codigo_estudantes.append((estudantes[i], estudantes[i][0] + gera_codigo()))
codigo_estudantes       # [('João', 'J720'), ('Maria', 'M205'), ...] — números variam
```

```python
notas = [[8.0, 9.0, 10.0], [9.0, 7.0, 6.0], [3.4, 7.0, 7.0],
         [5.5, 6.6, 8.0], [6.0, 10.0, 9.5]]

medias = [round(media(nota), 1) for nota in notas]   # media() do Tema 07
medias

estudantes = list(zip(nomes, medias))
candidatos = [estudante[0] for estudante in estudantes if estudante[1] >= 8.0]
situacao = ["Aprovado" if media >= 6 else "Reprovado" for media in medias]
```

```python
codigos = ["1000", "1001", "1002", "1003", "1004", "1005"]
frutas = ["maçã", "uva", "banana", "laranja"]
mercadorias = list(zip(codigos, frutas))   # só 4 pares: para na lista menor

tupla_iteravel = [("J392", "João"), ("M890", "Maria"), ("J681", "José")]
ids, nomes_sep = zip(*tupla_iteravel)      # separa de volta
ids = list(ids)
nomes_sep = list(nomes_sep)
```

```python
coluna = ["Notas", "Média Final", "Situação"]
lista_completa = [nomes, notas, medias, situacao]  # nomes aqui é a lista de tuplas (nome, código)

cadastro = {coluna[i]: lista_completa[i + 1] for i in range(len(coluna))}
cadastro["Estudante"] = [lista_completa[0][i][0] for i in range(len(lista_completa[0]))]
cadastro
```

### Resultado esperado

- `notas` vira lista com 5 sublistas de 3 notas; `medias` sai `[9.0, 7.3, 5.8, 6.7, 8.5]`.
- `candidatos` traz só quem tem média ≥ 8 (João e Ana).
- O `cadastro` final é um dicionário em que cada chave é uma coluna e cada valor é a lista daquela coluna.

### Erros comuns

- **Índice duplo na ordem errada:** `notas[2][0]` é a primeira nota do terceiro estudante, não a terceira nota do primeiro.
- **Tentar alterar tupla:** `cadastro[0] = "Ana"` gera `TypeError` — tupla é imutável.
- **`zip` cortando dados em silêncio:** listas de tamanhos diferentes perdem o excedente sem avisar; confira os tamanhos antes.
- **Comprehension ilegível:** se a expressão ficar longa demais, volte para o `for` comum — legibilidade manda.

### Checklist

- [ ] Transformei a lista misturada em lista de listas e acessei com índice duplo.
- [ ] Desempacotei uma tupla e gerei lista de tuplas com códigos.
- [ ] Usei list comprehension com filtro e com `if/else`.
- [ ] Pareei listas com `zip` e separei com `zip(*...)`.
- [ ] Montei o cadastro com dict comprehension.
- [ ] Fiz os exercícios da Aula 3 do `Hora da prática.ipynb` (soma de sublistas, tuplas de imóveis, meses, vendas de 2022, glicose, e-commerce, filiais).

---

## Tema 09 · Lidando com exceções: `try/except/else/finally` e `raise`

### Objetivo

Evitar que o programa quebre diante de erro previsível (chave inexistente, tipo errado, divisão por zero), tratando cada exceção com mensagem clara e lançando exceções próprias com `raise`.

### Antes de começar

- Dicionários e funções (Temas 05 e 07): os exemplos buscam notas por nome e calculam média de lista que pode conter texto.
- Entender que exceção não tratada **interrompe** o programa na linha do erro.

### Passo a passo

**Passo 1 — O erro sem tratamento.** Buscar um nome que não está no dicionário de notas gera `KeyError` e para tudo.

**Passo 2 — `try/except` genérico.** Capturar `Exception as e` e mostrar tipo e mensagem ajuda a diagnosticar, mas é genérico demais para o código final.

**Passo 3 — `except` específico + `else`.** Capture o erro esperado (`KeyError`) com mensagem amigável; o bloco `else` roda só quando **não** houve exceção — é onde vai o caminho feliz.

**Passo 4 — `finally`.** Roda sempre, com ou sem erro: serve para encerrar/registrar (ex.: avisar que a consulta terminou).

**Passo 5 — Lançar exceção com `raise`.** Na versão da aula, `media` primeiro calcula `sum(lista) / len(lista)` e só depois confere o tamanho: se houver mais de 4 notas, lança `ValueError`. Como o cálculo vem antes dessa checagem, um item em texto faz a função falhar com `TypeError` antes de chegar ao `raise`. Quem chama trata os dois casos, e o `finally` encerra a consulta.

### Código

```python
notas = {"João": [8.0, 9.0, 10.0], "Maria": [9.0, 7.0, 6.0],
         "José": [3.4, 7.0, 8.0], "Cláudia": [5.5, 6.6, 8.0],
         "Ana": [6.0, 10.0, 9.5], "Joaquim": [5.5, 7.5, 9.0]}

# Sem tratamento: nome fora do dicionário gera KeyError e para o programa
nome = input("Digite o nome do estudante: ")
resultado = notas[nome]
```

```python
try:
    nome = input("Digite o nome do estudante: ")
    resultado = notas[nome]
except Exception as e:
    print(type(e), f"Erro: {e}")       # diagnóstico genérico
```

```python
try:
    nome = input("Digite o nome do estudante: ")
    resultado = notas[nome]
except KeyError:
    print("Estudante não matriculado na turma.")
else:
    print(f"Notas do(a) estudante {nome}: {resultado}")
finally:
    print("Consulta finalizada.")      # roda sempre
```

```python
def media(lista):
    calculo = sum(lista) / len(lista)
    if len(lista) > 4:
        raise ValueError("A lista não pode possuir mais de 4 notas.")
    return calculo

try:
    notas = [8.5, 9.0, 7.5, 8.0, "9.5"]     # texto infiltrado na lista
    resultado = media(notas)
except ValueError as e:
    print(e)
except TypeError:
    print("Não foi possível calcular a média do(a) estudante. "
          "Só são aceitos valores numéricos!")
else:
    print(f"Média: {resultado}")
finally:
    print("A consulta foi encerrada!")
```

### Resultado esperado

- Nome inexistente → mensagem "Estudante não matriculado na turma." e o programa continua.
- Nome válido → notas exibidas pelo `else`; o `finally` imprime nos dois casos.
- Lista numérica com mais de 4 notas → `media` lança `ValueError` com a mensagem de limite de notas.
- Lista com `"9.5"` em texto → o cálculo inicial gera `TypeError`, tratado pela chamada; nos dois casos, o `finally` encerra a consulta.

### Erros comuns

- **`except` genérico demais:** capturar `Exception` esconde bugs reais; prefira o tipo específico (`KeyError`, `TypeError`, `ValueError`, `ZeroDivisionError`).
- **Colocar código demais no `try`:** quanto menor o trecho protegido, mais fácil saber onde o erro nasceu.
- **Engolir o erro em silêncio:** `except: pass` deixa o problema invisível; pelo menos registre a mensagem.
- **Confundir `else` do `try` com o do `if`:** aqui ele roda quando **não** há exceção.

### Checklist

- [ ] Reproduzi o `KeyError` sem tratamento e depois tratei com `except` específico.
- [ ] Usei `else` para o caminho feliz e `finally` para o encerramento.
- [ ] Lancei exceção própria com `raise` e tratei na chamada.
- [ ] Fiz os exercícios da Aula 4 do `Hora da prática.ipynb` (divisão com tratamento, chave em dicionário, converter lista para float, `divide_colunas` com `ValueError` e `ZeroDivisionError`).

---

## Tema 10 · Orientação a Objetos: classes, métodos e propriedades

### Objetivo

Modelar entidades do mundo real como classes com atributos e métodos, usando construtor (`__init__`), `__str__`, propriedades (`@property`), método de classe (`@classmethod`) e método estático (`@staticmethod`).

### Antes de começar

- Funções e dicionários/listas (Temas 05 e 07): método é uma função dentro da classe; a lista de avaliações do restaurante é uma lista comum.
- Arquivos desta pasta: `Fundamentos de python/Orientação a Objetos/app.py` (uso) e `modelos/` (`restaurante.py`, `avaliacao.py`, `livro.py`, `biblioteca.py`, `main.py`, `exercicios.py`).

### Passo a passo

**Passo 1 — Classe e construtor.** `class Restaurante` com `__init__(self, nome, categoria)`: o `self` é a própria instância; atributos com `_` na frente (`_nome`, `_ativo`) indicam uso interno. O construtor já normaliza os dados (`title()` no nome, `upper()` na categoria) e registra cada restaurante numa lista da classe.

**Passo 2 — Representação com `__str__`.** Define o que aparece ao imprimir o objeto: `Nome | CATEGORIA`.

**Passo 3 — Métodos de instância.** `alternar_estado()` liga/desliga o restaurante; `receber_avaliacao(cliente, nota)` valida a nota (maior que 0 e até 5) e guarda um objeto `Avaliacao` — composição: um objeto dentro do outro.

**Passo 4 — Propriedades com `@property`.** `ativo` devolve o símbolo de status e `media_avaliacoes` calcula a média na hora (ou `"-"` se não houver avaliação) — acessadas como atributo, sem parênteses.

**Passo 5 — Método de classe.** `listar_restaurantes()` é `@classmethod`: opera sobre a lista da classe inteira e imprime a tabela formatada com `ljust`.

**Passo 6 — Usar no `app.py`.** Criar instâncias, alternar estado, registrar avaliações, imprimir médias e listar — protegido pelo `if __name__ == "__main__":`.

**Passo 7 — Segundo modelo: `Livro` e `Pessoa`.** Em `modelos/livro.py`: atributos públicos, `emprestar()` mudando a disponibilidade, propriedade `titulo_autor`, `@staticmethod verificar_disponibilidade(ano)` filtrando a lista de livros, e a classe `Pessoa` com `aniversario()` e propriedade `saudacao`.

**Passo 8 — Exercícios (`modelos/exercicios.py`).** `Carro`, `Cliente`, `ContaBancaria` (com `_ativo` protegido e versão "pythonica" com propriedades) e `ClienteBanco` com `@classmethod criar_conta` que fabrica uma conta.

### Código

```python
# modelos/avaliacao.py
class Avaliacao:
    def __init__(self, cliente, nota):
        self._cliente = cliente
        self._nota = nota
```

```python
# modelos/restaurante.py (trechos principais)
from modelos.avaliacao import Avaliacao

class Restaurante:
    """Representa um restaurante e suas características."""

    restaurantes = []               # atributo de classe: todos os restaurantes

    def __init__(self, nome, categoria):
        self._nome = nome.title()
        self._categoria = categoria.upper()
        self._ativo = False
        self._avaliacao = []
        Restaurante.restaurantes.append(self)

    def __str__(self):
        return f"{self._nome} | {self._categoria}"

    @classmethod
    def listar_restaurantes(cls):
        print(f'{"Nome do restaurante".ljust(25)} | {"Categoria".ljust(25)} | '
              f'{"Avaliação".ljust(25)} | {"Status"}')
        for restaurante in cls.restaurantes:
            print(f"{restaurante._nome.ljust(25)} | {restaurante._categoria.ljust(25)} | "
                  f"{str(restaurante.media_avaliacoes).ljust(25)} | {restaurante.ativo}")

    @property
    def ativo(self):
        return "⌧" if self._ativo else "☐"

    def alternar_estado(self):
        self._ativo = not self._ativo

    def receber_avaliacao(self, cliente, nota):
        if 0 < nota <= 5:
            avaliacao = Avaliacao(cliente, nota)
            self._avaliacao.append(avaliacao)

    @property
    def media_avaliacoes(self):
        if not self._avaliacao:
            return "-"
        soma_das_notas = sum(avaliacao._nota for avaliacao in self._avaliacao)
        return round(soma_das_notas / len(self._avaliacao), 1)
```

```python
# app.py — uso das classes
from modelos.restaurante import Restaurante

restaurante_praca = Restaurante("praça", "Gourmet")
restaurante_japones = Restaurante("Japan food", "Japonesa")
restaurante_mexicano = Restaurante("mexican food", "Mexicana")

restaurante_mexicano.alternar_estado()
restaurante_praca.receber_avaliacao("João", 4)
restaurante_japones.receber_avaliacao("Maria", 5)
restaurante_praca.receber_avaliacao("Carlos", 3)

print(restaurante_praca.media_avaliacoes)     # 3.5
print(restaurante_japones.media_avaliacoes)   # 5.0
print(restaurante_mexicano.media_avaliacoes)  # - (sem avaliações)

def main():
    Restaurante.listar_restaurantes()

if __name__ == "__main__":
    main()
```

```python
# modelos/livro.py (trechos principais)
class Livro:
    def __init__(self, titulo="", autor="", ano_publicacao=0, disponivel=True, paginas=0):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.disponivel = disponivel
        self.paginas = paginas

    def __str__(self):
        return f"Livro: {self.titulo} | Autor: {self.autor} | Ano de Publicação: {self.ano_publicacao}"

    @property
    def titulo_autor(self):
        return f"{self.titulo} por {self.autor}"

    def emprestar(self):
        self.disponivel = False

    @staticmethod
    def verificar_disponibilidade(ano):
        return [livro for livro in Livro.livros
                if livro.ano_publicacao == ano and livro.disponivel]
```

### Resultado esperado

- Rodando `python app.py` a partir da pasta `Orientação a Objetos`, as médias saem `3.5`, `5.0` e `-`, e a listagem mostra os três restaurantes com nome formatado, categoria em maiúsculas, média e status (só o mexicano ativo, `⌧`).
- `print(restaurante_praca)` usa o `__str__` e mostra `Praça | GOURMET`.

### Erros comuns

- **Esquecer o `self`** num método ou atributo: o Python não sabe de qual instância se trata (`TypeError`/`NameError`).
- **Chamar propriedade com parênteses:** `media_avaliacoes()` gera erro — propriedade se acessa como atributo.
- **Import inconsistente nos arquivos atuais:** `app.py` importa `from modelos.restaurante import Restaurante`, mas `modelos/biblioteca.py` e `modelos/main.py` usam `from livro import Livro`. Dependendo da pasta de onde você roda, um dos dois quebra com `ModuleNotFoundError`. Padronize para um único estilo (rodar da pasta `Orientação a Objetos` com imports `modelos.`).
- **Código solto executando no import:** `modelos/livro.py` cria livros e imprime na importação, e `Livro.livros` só é definido depois da classe — importar esse módulo dispara os prints. Em código organizado, o uso fica no `app.py`/`main.py`, protegido por `if __name__ == "__main__":`.
- **Acessar atributo "protegido" de fora** (`avaliacao._nota`): funciona, mas quebra o encapsulamento; o ideal seria uma propriedade em `Avaliacao`.

Este bloco pertence ao curso separado **Python: aplicando a Orientação a Objetos**, da área de Back-End. O curso cobre classes, construtores, propriedades, métodos de classe, importação e composição; **herança e polimorfismo não são cobertos nele**.

### Checklist

- [ ] Criei a classe `Restaurante` com construtor, `__str__` e lista da classe.
- [ ] Registrei avaliações com validação de nota e calculei a média via `@property`.
- [ ] Listei os restaurantes com `@classmethod` e rodei o `app.py`.
- [ ] Modelei `Livro`/`Pessoa` com `@staticmethod` e propriedades.
- [ ] Fiz os exercícios de `exercicios.py` (Carro, Cliente, ContaBancaria pythonica, ClienteBanco).

---

## Glossário rápido

| Termo | Significado |
|---|---|
| Variável | Nome que guarda um valor; pode ser reatribuída |
| `int` / `float` / `str` / `bool` | Tipos básicos: inteiro, decimal, texto, verdadeiro/falso |
| f-string | Texto com valores embutidos: `f'Média: {media}'` |
| Indentação | Recuo de 4 espaços que define os blocos em Python |
| Lista | Coleção ordenada e mutável, acessada por índice a partir de 0 |
| Fatiamento (slice) | `lista[1:4]` pega um trecho, sem incluir o índice final |
| Tupla | Coleção ordenada e **imutável** |
| Dicionário | Coleção de pares chave → valor |
| Biblioteca/módulo | Conjunto de funções prontas importável (`import`, `from ... import`) |
| `pip` | Instalador de bibliotecas do Python (`%pip` dentro do notebook) |
| Função built-in | Função que já vem com o Python (`sum`, `len`, `round`...) |
| Parâmetro / argumento | Nome na definição da função / valor passado na chamada |
| `return` | Devolve um valor da função para quem chamou (sem ele, retorna `None`) |
| Type hint | Anotação de tipo: `def media(lista: list) -> float` |
| Docstring | Texto de documentação logo após o `def` |
| Lambda | Função anônima de uma linha: `lambda x: x + 0.5` |
| `map` | Aplica uma função a cada item de uma sequência |
| List comprehension | Gera lista nova numa linha: `[f(x) for x in lista if condicao]` |
| Dict comprehension | O mesmo, gerando dicionário: `{k: v for ...}` |
| `zip` | Pareia sequências posição a posição; para na mais curta |
| Exceção | Erro em tempo de execução (`KeyError`, `TypeError`, `ValueError`...) |
| `try/except/else/finally` | Protege, trata, caminho sem erro e bloco que roda sempre |
| `raise` | Lança uma exceção de propósito |
| Classe / instância | Molde / objeto criado a partir do molde |
| `__init__` | Construtor: roda na criação do objeto |
| `self` | Referência à própria instância dentro dos métodos |
| `__str__` | Define a representação em texto do objeto |
| `@property` | Método acessado como atributo (sem parênteses) |
| `@classmethod` | Método que opera sobre a classe (`cls`), não sobre uma instância |
| `@staticmethod` | Função dentro da classe, sem `self` nem `cls` |
| Encapsulamento | Esconder detalhes internos (atributos com `_`) atrás de métodos/propriedades |
| Composição | Um objeto contendo outro (restaurante contendo avaliações) |

## Modelo para os próximos temas

```markdown
## Tema XX · Nome do tema

### Objetivo
### Antes de começar
### Passo a passo
### Código
### Resultado esperado
### Erros comuns
### Checklist
- [ ]
```
