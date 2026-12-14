# NoSQL: Redis, MongoDB e Cassandra (Alura)

> **Objetivo destas anotações:** ser um guia prático de consulta. Quem ler deve conseguir entender os conceitos e executar os passos mesmo sem ter assistido às aulas.

> **Curso oficial:** Engenharia de Dados: Bancos NoSQL para Engenheiros - MongoDB, Redis e Cassandra. Aulas: 01 Do SQL ao NoSQL; 02 Redis: Fundamentos, Arquitetura e Uso Prático via CLI; 03 Redis + Python: Estratégias de Cache e Integração na Aplicação; 04 MongoDB: Banco de Documentos, JSON e Operações Básicas; 05 MongoDB + Python: Persistindo Eventos e Logs na Aplicação; 06 Cassandra: Modelagem Orientada a Consultas e Escala; 07 Cassandra + Python: Persistindo Métricas em Séries Temporais. As anotações originais estavam organizadas por tema (fundamentos, Ports & Adapters, Redis, MongoDB e Cassandra), então este guia segue essa ordem por tema.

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

> **De onde veio o código deste guia:** os comandos de Redis CLI, MongoDB Playground e CQL vieram das anotações originais. Os trechos em Python vieram do código real já executado nas pastas `minishop/`, `redis-python-test-3-1/`, `mongodb-python-test-5-2/` e `cassandra-python-test-7-1/`. Quando um exemplo for genérico (não retirado das anotações nem do código), ele estará marcado como **exemplo**.

## Progresso do curso

| Tema | O que cobre | Status |
|---|---|---|
| 01 | Fundamentos e tipos de bancos NoSQL | Anotado |
| 02 | Arquitetura Ports & Adapters (Ports e Adaptadores) | Anotado |
| 03 | Redis: strings, TTL, contadores, hashes e listas | Anotado + código em `redis-python-test-3-1/` |
| 04 | MongoDB: documentos, consultas, atualização e remoção | Anotado + código em `mongodb-python-test-5-2/` |
| 05 | Cassandra: keyspaces, tabelas e séries temporais | Anotado + código em `cassandra-python-test-7-1/` |
| 06 | Projeto MiniShop integrando os três bancos | Código em `minishop/` |

## O projeto do curso

- **Projeto:** MiniShop, uma loja simples usada para praticar os três bancos no mesmo sistema.
- **Problema:** cada tipo de dado da loja tem uma exigência diferente — sessão precisa expirar sozinha, evento precisa de flexibilidade, métrica precisa aguentar volume e escrita constante. Um único banco relacional não é a melhor resposta para tudo.
- **Meta:** guardar cada dado no banco certo, sem acoplar a regra de negócio à tecnologia, usando Ports & Adapters.
- **Como o MiniShop divide os dados** (conforme o código em `minishop/src/main.py`):

| Dado do MiniShop | Banco usado | Por quê |
|---|---|---|
| Sessão do usuário | **Redis** (TTL de 30 minutos) | Dado temporário, acesso rápido, expiração automática |
| Carrinho de compras | **Redis** (mesmo TTL da sessão) | Vive e morre junto com a sessão |
| Eventos da aplicação | **MongoDB** (coleção `events`, retenção de 7 dias no código) | Documentos flexíveis, campos variam por tipo de evento |
| Métricas | **Cassandra** (keyspace `minishop_metrics`) | Série temporal, muita escrita, consulta por métrica e dia |
| Qualquer um dos acima | **Memória (in-memory)** | Alternativa simples para testar sem subir banco nenhum |

- **Chaves didáticas no `main.py`:** três interruptores decidem qual adaptador entra em cada papel — `USE_REDIS_FOR_SESSION`, `USE_MONGODB_FOR_EVENTS` e `USE_CASSANDRA_FOR_METRICS`. Trocar `True` por `False` volta para a versão em memória sem tocar no resto do sistema. É a prova prática de que Ports & Adapters funciona.

### Fora do escopo destas anotações

> Confirmado no curso: além do que está anotado aqui, ele cobre modelagem orientada a consultas no Cassandra, pipelines/transações no Redis e um índice composto no MongoDB (`session_id` + `ts`), sem aula dedicada a índices. Há materiais complementares sobre `_id`, `updateMany`, nomenclatura e conexão compartilhada no Redis, collections no Cassandra e registro imutável/append-only. Segurança aparece só no básico do Atlas (usuário/senha e liberação de IP) e em exercícios; replicação é tratada de forma conceitual, com fator 1 no laboratório; bancos de grafos não são cobertos.

---

## Tema 01 · Fundamentos e tipos de bancos NoSQL

### Objetivo

Entender por que "NoSQL" não é uma tecnologia só, reconhecer os três tipos estudados no curso e saber escolher o banco pelo problema, não por preferência.

### Antes de começar

- Nada para instalar neste tema: é conceitual.
- Tenha em mente um sistema que você conhece (a própria MiniShop serve) para encaixar cada tipo de banco em um dado real.

### Conceito central: NoSQL é uma família, não um banco

É essencial entender que, ao contrário do SQL, que é visto como uma categoria única, os bancos NoSQL se dividem em diferentes tipos, cada um otimizado para desafios específicos em sistemas modernos. O objetivo é compreender essas distinções e como tecnologias como Redis, MongoDB e Cassandra se encaixam em arquiteturas eficientes.

As bases NoSQL estudadas são agrupadas em três categorias principais:

| Tipo | Banco do curso | Como guarda o dado | Onde brilha |
|---|---|---|---|
| **Key-Value** (chave-valor) | Redis | Pares chave-valor; a chave é única e o valor vai de um dado simples até uma estrutura complexa | Cache, gestão de sessões, baixa latência e alto desempenho (opera em memória) |
| **Document** (documento) | MongoDB | Documentos semiestruturados em JSON ou BSON | Dados que evoluem com o tempo ou não cabem em esquema rígido: e-commerce com produtos de atributos variados, logs de aplicações |
| **Wide Column** (coluna larga) | Cassandra | Cada linha pode ter um conjunto variável de colunas, distribuído entre nós | Alta escalabilidade horizontal, grandes volumes distribuídos: séries temporais, métricas de desempenho, logs em tempo real, monitoramento com milhões de registros por segundo |

Todos esses tipos de NoSQL compartilham o objetivo de processar grandes volumes de dados com eficiência e escalabilidade.

### Comparativo com bancos de dados relacionais

- Bancos relacionais, com sua normalização e uso de joins, podem ter dificuldades de desempenho com grandes volumes de dados e em ambientes distribuídos.
- Além disso, são menos flexíveis para lidar com estruturas de dados que mudam frequentemente.
- Os bancos NoSQL abordam esses desafios de forma diferente, reduzindo a necessidade de relações complexas e joins em múltiplas tabelas.
- Eles permitem armazenar dados de maneira mais direta, otimizando as operações de leitura e escrita para alto desempenho.

> **Leitura prática:** no relacional, você modela pensando nas relações entre tabelas e junta tudo na consulta (join). No NoSQL, você modela pensando na consulta que vai fazer e guarda o dado já no formato de leitura — aceitando duplicar dado quando isso deixa a leitura rápida.

### Passo a passo: como escolher o banco

A decisão sobre qual banco de dados usar deve ser guiada pelo problema a ser resolvido e pelas exigências do sistema, e não por preferências pessoais.

1. Pergunte: **o dado é temporário e precisa de velocidade extrema?** → Redis. Exemplo do curso: sessão de usuário com expiração automática.
2. Pergunte: **o dado é semiestruturado e muda de formato com o tempo?** → MongoDB. Exemplo do curso: eventos da aplicação, em que cada tipo de evento tem campos próprios.
3. Pergunte: **o volume é enorme, distribuído e a escrita não para?** → Cassandra. Exemplo do curso: métricas e séries temporais.
4. Antes de fechar a escolha, confira as **limitações** de cada um (cada tema deste guia tem a sua seção): conhecer os pontos fortes e as limitações de cada tecnologia é crucial para construir uma arquitetura eficiente.

### Resultado esperado

Diante de um dado novo da MiniShop, você consegue dizer em qual dos três bancos ele mora — e justificar pela exigência do dado (velocidade, flexibilidade ou escala), não pelo gosto pela ferramenta.

### Erros comuns

- **Tratar NoSQL como "substituto do SQL":** não é troca de marca, é troca de modelo. Cada tipo resolve um problema diferente.
- **Escolher pelo hype:** banco da moda no problema errado vira retrabalho. A pergunta certa é sempre "qual é a exigência deste dado?".
- **Forçar join onde não há:** Redis e Cassandra não fazem joins como o relacional. Se a consulta precisa juntar muita coisa, o modelo de dados está errado para aquele banco.

### Checklist do Tema 01

- [ ] Sei explicar os três tipos (Key-Value, Document, Wide Column) com minhas palavras
- [ ] Sei dizer onde Redis, MongoDB e Cassandra entram na MiniShop e por quê
- [ ] Sei citar uma limitação de cada um dos três

---

## Tema 02 · Arquitetura Ports & Adapters (Ports e Adaptadores)

### Objetivo

Entender como manter o núcleo da aplicação independente do banco de dados, para trocar a tecnologia (memória → Redis → MongoDB → Cassandra) sem reescrever a regra de negócio.

### Antes de começar

- Ter o projeto MiniShop à mão: a explicação abaixo usa os arquivos reais de `minishop/src/`.
- Saber o básico de interfaces/contratos em Python (`Protocol` da biblioteca `typing`).

### Conceito central: o núcleo não conhece o banco

Essa abordagem arquitetural é crucial porque permite que o núcleo da aplicação seja independente da tecnologia de armazenamento de dados. Em um sistema simples, a regra de negócio frequentemente se acopla diretamente ao banco de dados, tornando a mudança de tecnologia um desafio. Com Ports e Adaptadores, o núcleo da aplicação não tem conhecimento do mundo externo (como Redis, MongoDB, Cassandra ou mesmo armazenamento em memória); ele interage apenas com interfaces.

- **Ports** são os contratos ou interfaces que definem **o que** a aplicação precisa fazer (ex.: guardar uma sessão, registrar um evento, armazenar uma métrica), mas não **como** isso será feito. Eles estabelecem as "necessidades" do sistema.
- **Adaptadores** são as implementações concretas desses contratos. Eles vêm de fora do núcleo da aplicação e são responsáveis por se comunicar com a tecnologia específica (seja um banco de dados, um sistema de arquivos, etc.). A grande vantagem é que, ao mudar a tecnologia, apenas o adaptador precisa ser alterado, mantendo o núcleo da aplicação intacto.

### Como isso aparece no código da MiniShop

Estrutura real do projeto:

```text
minishop/src/
├── core/
│   ├── ports.py        ← modelos de domínio + Ports (contratos)
│   └── app.py          ← núcleo: recebe os stores prontos, não sabe o banco
├── services/           ← regra de negócio usando só os Ports
│   ├── session_service.py
│   ├── cart_service.py
│   ├── event_service.py
│   ├── metrics_service.py
│   └── catalog_service.py
├── adapters/           ← implementações concretas, uma por tecnologia
│   ├── session_inmemory.py   session_redis.py
│   ├── cart_inmemory.py      cart_redis.py
│   ├── event_inmemory.py     event_mongodb.py
│   └── metrics_inmemory.py   metrics_cassandra.py
└── main.py             ← declara qual adaptador entra em cada papel
```

Os quatro Ports definidos em `core/ports.py` (código real, resumido):

```python
class SessionStore(Protocol):
    def create_session(self, user_id: str) -> Session: ...
    def get_session(self, session_id: str) -> Optional[Session]: ...
    def delete_session(self, session_id: str) -> None: ...

class EventStore(Protocol):
    def append(self, event: Event) -> None: ...
    def tail(self, n: int, session_id: Optional[str] = None) -> List[Event]: ...
    def delete_session(self, session_id: str) -> None: ...

class MetricsStore(Protocol):
    def write(self, point: MetricPoint) -> None: ...
    def latest(self, n: int) -> List[MetricPoint]: ...
    def snapshot_counters(self) -> Dict[str, int]: ...

class CartStore(Protocol):
    def load(self, session_id: str) -> List[CartItem]: ...
    def save(self, session_id: str, items: List[CartItem]) -> None: ...
    def delete(self, session_id: str) -> None: ...
```

Repare: nenhum Port menciona Redis, MongoDB ou Cassandra. Eles falam a língua do domínio — sessão, evento, métrica, carrinho. Os modelos de domínio (`Session`, `Event`, `MetricPoint`, `Product`, `CartItem`) também moram em `ports.py`, como `dataclasses`.

E é o `main.py` quem faz a ligação (código real):

```python
USE_REDIS_FOR_SESSION = True       # chave didática
USE_MONGODB_FOR_EVENTS = True
USE_CASSANDRA_FOR_METRICS = True   # chave didática

def build_session_store():
    if USE_REDIS_FOR_SESSION:
        return RedisSessionStore(
            host="localhost", port=6379, session_ttl_seconds=30 * 60
        )
    return InMemorySessionStore()
```

### Passo a passo: adicionar um banco novo ao sistema

Para futuras implementações com bancos de dados NoSQL, o processo envolve:

1. **Criar um adaptador específico** para a nova tecnologia, onde a lógica de comunicação com o banco de dados será implementada. Na MiniShop, foi assim que nasceram `session_redis.py`, `event_mongodb.py` e `metrics_cassandra.py` — cada um implementando o mesmo contrato da versão em memória.
2. **Ajustar os Ports, se necessário,** para incluir novas cláusulas contratuais que aproveitem as capacidades do novo banco de dados.
3. **Modificar ou criar novos services** para utilizar as novas capacidades dos contratos.
4. **Eventualmente, ajustar o app** para refletir novas ações ou opções. No arquivo `main`, declarar qual adaptador será utilizado para cada tipo de implementação, permitindo uma fácil troca de infraestrutura.

A essência é que a aplicação mantém seu comportamento, mas a forma como os dados são armazenados e gerenciados muda, permitindo escalar e evoluir o sistema sem grandes reescritas no core.

### Resultado esperado

Você consegue apontar, no código da MiniShop, onde termina o núcleo (`core/` + `services/`) e onde começa a infraestrutura (`adapters/` + `main.py`) — e trocar um adaptador pelo outro mudando só a chave no `main.py`.

### Erros comuns

- **Importar o banco dentro do service:** se `session_service.py` importasse `redis`, o núcleo passaria a conhecer a tecnologia e a troca deixaria de ser simples. Quem conhece o banco é só o adaptador.
- **Port falando a língua do banco:** um contrato com métodos como `hset` ou `insert_one` vaza a tecnologia para dentro do núcleo. O Port fala `create_session`, `append`, `write`.
- **Esquecer de declarar no `main`:** adaptador criado mas não ligado no `main.py` é código morto — o sistema continua usando o antigo.

### Checklist do Tema 02

- [ ] Sei explicar Port e Adaptador com minhas palavras
- [ ] Localizei os quatro Ports em `core/ports.py`
- [ ] Entendi o papel das chaves `USE_*` no `main.py`
- [ ] Sei os 4 passos para plugar um banco novo sem tocar no core

---

## Tema 03 · Redis: velocidade, TTL, hashes e listas

### Objetivo

Operar o Redis pela linha de comando (Redis CLI) e pelo Python: guardar e recuperar valores, expirar chaves com TTL, usar contadores atômicos, agrupar atributos em hashes e manter históricos ordenados em listas.

### Antes de começar

- Redis rodando e acessível. No código da MiniShop e das demos, ele é acessado em `localhost`, porta `6379` (porta padrão do Redis).
- Biblioteca Python `redis` instalada para rodar as demos de `redis-python-test-3-1/` (no `requeriments.txt` da MiniShop consta `redis==7.2.0`).

> **Como o Redis foi subido no curso:** no Windows com WSL/Ubuntu — instala-se o pacote do servidor (`sudo apt-get install redis-server`) e sobe-se o serviço com `sudo service redis-server start`. O CLI abre com `redis-cli` (prompt `127.0.0.1:6379>`; teste com `PING`). Não é via Docker.

### Conceito central: tudo em memória, pensado para velocidade

O Redis é um banco de dados NoSQL em memória, otimizado para velocidade e eficiência, armazenando dados diretamente na RAM para acessos quase instantâneos. Sua arquitetura de fio único (*single-thread*) simplifica a execução de operações, contribuindo para seu alto desempenho ao evitar problemas de concorrência.

**Persistência (durabilidade mesmo em memória):**

- **RDB (Redis Database):** cria snapshots dos dados em intervalos.
- **AOF (Append-Only File):** registra todas as operações de escrita.
- Ambos podem ser usados em conjunto para diferentes níveis de segurança.

**TTL (Time to Live):** permite definir um tempo de expiração para os dados, *ideal para informações temporárias como sessões de usuário ou tokens de autenticação*, garantindo o uso eficiente da memória. Na MiniShop, a sessão vive 30 minutos no Redis (`session_ttl_seconds=30 * 60`) e o carrinho usa o mesmo TTL.

**Casos de uso práticos em que o Redis se destaca:**

- **Cache** para dados frequentemente acessados.
- **Sessões de usuários** com expiração automática.
- **Rate limiting** para prevenir abusos.
- **Contadores** para eventos como cliques.

> **Importante — limitações:** o Redis não é recomendado para armazenar dados críticos que exigem consistência total, para modelar relações complexas como em bancos de dados relacionais, ou para guardar dados históricos de longo prazo. Ele é mais adequado para dados temporários e de alta frequência de consulta. Também não permite operações de joins e não deve ser usado como base de dados principal para guardar dados a longo prazo, pois tudo está em memória.

A interação com o Redis é feita através do **Redis CLI**, uma interface de linha de comando. Os comandos abaixo são os das anotações originais; logo depois de cada bloco, o equivalente em Python retirado das demos reais.

### Passo 1 — Guardar e recuperar valores (SET, GET, KEYS)

- **SET**: armazena um valor associado a uma chave. Se a chave já existir, o valor é atualizado.
- **GET**: recupera o valor associado a uma chave específica.
- **KEYS**: exibe todas as chaves armazenadas. Pode-se usar padrões (como `KEYS *`) para filtrar chaves.

```shell
set nome "Felipe"
get nome
keys *
```

**Resultado esperado:** o `get nome` devolve `"Felipe"`. O `keys *` lista as chaves existentes — incluindo `nome`.

> **Cuidado prático (exemplo de boa prática):** `KEYS *` varre a base inteira. Em base pequena de estudo, tudo bem; em produção com milhões de chaves, ele pode travar o Redis enquanto varre. Para estudo, use e abuse; para produção, prefira padrões específicos como `keys usuario:*`.

### Passo 2 — Dados temporários e expiração (EXPIRE, TTL)

Uma característica importante do Redis é a capacidade de definir um tempo de vida para as chaves, tornando os dados temporários.

- **EXPIRE [chave] [segundos]**: define um tempo de expiração para uma chave em segundos. Após esse período, a chave é automaticamente removida.
- **TTL [chave]**: retorna o tempo restante para a expiração de uma chave, também em segundos. Se a chave não tiver expiração, pode retornar `-1`.

```shell
expire status 60
ttl status
```

**Resultado esperado:** logo após o `expire`, o `ttl status` mostra um número próximo de 60, diminuindo a cada consulta. Passados os 60 segundos, a chave some sozinha — um `get status` passa a não encontrar nada.

O mesmo fluxo em Python, da demo real `redis-python-test-3-1/src/demos/demo_strings_ttl.py` (chave `demo:status`, expiração de 5 segundos, espera de 6 para ver sumir):

```python
import time
from redis_client import get_client

r = get_client()  # localhost:6379, decode_responses=True

key = "demo:status"
r.set(key, "ativo")
print(r.get(key))          # "ativo"

r.expire(key, 5)           # expira em 5 segundos
print(r.ttl(key))          # TTL agora, em segundos

time.sleep(6)              # espera passar da expiração
print(r.get(key))          # None = chave não existe mais

# SET com expiração no mesmo comando (ex=10 segundos)
r.set("demo:token", "<valor-do-token>", ex=10)
print(r.ttl("demo:token"))
```

> **Atalho que vale guardar:** `r.set(chave, valor, ex=segundos)` grava e já define a expiração num comando só. É o jeito usado para token na demo — e o mesmo espírito do TTL de sessão na MiniShop.

### Passo 3 — Contadores atômicos (INCR, DECR) e remoção (DEL)

O Redis é excelente para implementar contadores, garantindo que as operações de incremento e decremento sejam **atômicas** (seguras mesmo com múltiplos acessos simultâneos — ninguém lê um valor "no meio" da atualização de outro).

- **INCR [chave]**: incrementa o valor numérico de uma chave em 1. Se a chave não existir, ela é criada com o valor 0 e depois incrementada para 1.
- **DECR [chave]**: decrementa o valor numérico de uma chave em 1.
- **DEL [chave]**: apaga uma ou mais chaves do banco de dados.

```shell
incr acessos
incr acessos
decr acessos
del acessos
```

**Resultado esperado:** os comandos devolvem o valor já atualizado a cada passo (`1`, `2`, `1`). Depois do `del`, a chave deixa de existir — um novo `incr acessos` recomeça do 1.

### Passo 4 — Hashes: vários atributos sob uma chave só

Um hash pode ser entendido como um conjunto de campos e valores agrupados sob uma única chave. É como um objeto ou registro com vários atributos. Em vez de criar várias chaves separadas para informações relacionadas, podemos agrupá-las em um único hash.

- **Criação e atualização — HSET**: cria ou atualiza campos do hash.
- **Visualização — HGET chave campo** (um campo) e **HGETALL chave** (todos os campos e valores).
- **Incremento numérico — HINCRBY chave campo valor**: incrementa um campo numérico dentro do hash.

```shell
hset usuario:100 nome "Carlos" email "carlos@gmail.com" status "ATIVO"
hget usuario:100 nome
hgetall usuario:100
hincrby usuario:100 saldo 50
```

**Resultado esperado:** o `hgetall usuario:100` mostra os pares campo/valor do usuário de uma vez; o `hincrby` cria o campo `saldo` (se não existir) já com o valor incrementado.

O equivalente em Python, da demo real `demo_hashes.py` (chave `demo:user:100`):

```python
r.hset("demo:user:100", mapping={
    "nome": "Carlos",
    "email": "carlos@email.com",
    "status": "ativo",
    "acessos": 0
})

print(r.hgetall("demo:user:100"))        # dict Python com tudo
print(r.hget("demo:user:100", "nome"))   # só o campo nome
print(r.hincrby("demo:user:100", "acessos", 1))  # acessos agora = 1

r.hset("demo:user:100", "status", "premium")      # sobrescreve só o campo
```

> **Onde isso vive na MiniShop:** o adaptador de sessão (`adapters/session_redis.py`) guarda a sessão como hash e aplica `expire` com o TTL de 30 minutos — hash para os atributos, TTL para a sessão morrer sozinha. O carrinho (`adapters/cart_redis.py`) segue a mesma ideia, com TTL alinhado ao da sessão.

### Passo 5 — Listas: valores em ordem (LPUSH, LRANGE)

As listas permitem armazenar valores mantendo uma ordem definida, sendo ideais para representar filas, pilhas ou históricos.

- **Adição — LPUSH chave valor**: adiciona elementos no **início** da lista.
- **Visualização — LRANGE chave inicio fim**: por exemplo, `LRANGE historico:acoes 0 -1` mostra todos os elementos da lista (`0` é o primeiro, `-1` é o último).

```shell
lpush historico:acoes "Compra de Ação" "Venda de Ação" "Divíde" "Aporte" "Saque"
lrange historico:acoes 0 -1
```

**Resultado esperado:** a lista volta na ordem inversa da inserção em bloco — como cada elemento entra pelo início, o último a entrar (`Saque`) aparece primeiro na leitura. É exatamente o comportamento de um histórico "mais recente primeiro".

A demo real `demo_lists.py` mostra o uso como "ações recentes" e ainda corta a lista para manter só as 3 últimas, com **LTRIM**:

```python
key = "demo:recent_actions:100"
r.delete(key)  # limpa lista anterior

r.lpush(key, "login")
r.lpush(key, "view_product:A100")
r.lpush(key, "add_to_cart:A100")
r.lpush(key, "checkout")

print(r.lrange(key, 0, -1))  # lista completa, mais recente primeiro

r.ltrim(key, 0, 2)           # mantém apenas as 3 ações mais recentes
print(r.lrange(key, 0, -1))
```

### Passo 6 — Organização de chaves: padrão de nomenclatura

A organização das chaves é crucial, pois a base de dados não possui um esquema. É fundamental criar padrões claros de nomenclatura para as chaves, utilizando prefixos e separadores (ex.: `usuario:100`, `historico:acoes`, `status:sistema`). Isso torna o ambiente mais legível e fácil de manter, agrupando dados de forma lógica e facilitando a busca e o gerenciamento.

Padrões que aparecem no código real:

| Chave | Onde aparece | Leitura do padrão |
|---|---|---|
| `demo:status`, `demo:token` | `demo_strings_ttl.py` | `demo:` = contexto, depois o nome |
| `demo:user:100` | `demo_hashes.py` | contexto : entidade : id |
| `demo:recent_actions:100` | `demo_lists.py` | contexto : o que é : id do dono |
| `demo:stock:SKU-001`, `demo:reserved:SKU-001` | `demo_pipeline_transaction.py` | contexto : papel : SKU |

### Passo 7 — Rodar as demos em Python (uma por vez)

A pasta `redis-python-test-3-1/` tem quatro demos. O `main.py` ativa **apenas uma por vez** (as outras ficam comentadas) — ative a que quer estudar, rode, observe a saída, depois troque:

```python
from demos import demo_strings_ttl, demo_hashes, demo_lists, demo_pipeline_transaction

def main():
    # Ative apenas UMA demo por vez (para entender melhor)
    # demo_strings_ttl.run()
    # demo_hashes.run()
    # demo_lists.run()
    demo_pipeline_transaction.run()
```

A quarta demo, `demo_pipeline_transaction.py`, vai além dos comandos do CLI anotados: ela reserva estoque de forma atômica usando **WATCH** (vigia a chave; se outro cliente mexer nela antes do fim, a transação falha e o código tenta de novo) e **pipeline com transação** (`MULTI`/`EXEC` por baixo), decrementando o estoque e incrementando o reservado como uma unidade lógica:

```python
pipe = r.pipeline(transaction=True)
pipe.decrby(stock_key, qty)      # decrementa o estoque
pipe.incrby(reserved_key, qty)   # incrementa o reservado
pipe.execute()                   # aplica tudo de uma vez (EXEC)
```

**Resultado esperado:** reservando 3 unidades de um estoque inicial de 5 (`demo:stock:SKU-001`, criado com `setnx` só se não existir), a demo imprime reserva realizada, estoque restante `2` e reservado `3`.

> Confirmado no curso: pipeline/transação (WATCH, MULTI/EXEC) é conteúdo de aula (Aula 03, tarefa 3 — Redis + Python: Listas e Pipelines), não material complementar. O pipeline com `transaction=True` agrupa os comandos em MULTI/EXEC, e `watch`/`unwatch` protegem a leitura, com nova tentativa em erro de concorrência ao reservar estoque.

### Erros comuns

- **`ttl` retornando `-1`:** a chave existe, mas está sem expiração definida. Faltou o `expire` (ou o `ex=` no `set`).
- **`get` retornando vazio/`None` logo depois de gravar:** confira se o TTL não era curto demais e a chave já expirou — na demo, esperar 6 segundos com TTL de 5 faz o `get` voltar `None` de propósito.
- **Lista "ao contrário":** `LPUSH` insere no início. Se a ordem saiu invertida em relação ao que você esperava, é o comportamento normal — o mais recente fica na frente.
- **Hash x chaves soltas:** criar `usuario:100:nome`, `usuario:100:email` como chaves separadas funciona, mas perde o agrupamento. Atributos do mesmo objeto vão num hash só: `usuario:100`.
- **Conexão recusada ao rodar as demos:** o código espera o Redis em `localhost:6379`. Se o serviço não estiver de pé, nada conecta — suba o Redis antes de rodar.

### Checklist do Tema 03

- [ ] Gravei e li um valor com `SET`/`GET` e listei chaves com `KEYS`
- [ ] Defini expiração com `EXPIRE`, conferi com `TTL` e vi a chave sumir
- [ ] Usei `INCR`/`DECR` e apaguei uma chave com `DEL`
- [ ] Criei um hash com `HSET`, li com `HGET`/`HGETALL` e incrementei com `HINCRBY`
- [ ] Montei uma lista com `LPUSH` e li com `LRANGE 0 -1`
- [ ] Rodei pelo menos uma demo de `redis-python-test-3-1/` e entendi a saída
- [ ] Sei explicar RDB, AOF e TTL — e por que o Redis não guarda histórico de longo prazo

---

## Tema 04 · MongoDB: documentos flexíveis e consultas

### Objetivo

Guardar eventos da MiniShop como documentos, consultar com filtros (inclusive em campos aninhados e por período), ordenar, projetar campos, atualizar um ou vários documentos e remover documentos — primeiro no Playground, depois pelo Python com PyMongo.

### Antes de começar

- Acesso a um MongoDB para praticar. Nas anotações originais, os comandos foram executados num **Playground** (ambiente interativo em JavaScript, com `use("minishop")` para entrar no banco).
- Para a parte em Python: biblioteca `pymongo` instalada (no `requeriments.txt` da MiniShop consta `pymongo==4.16.0`) e a string de conexão do seu cluster.

> **Ambiente do Playground no curso:** extensão MongoDB for VS Code conectada ao MongoDB Atlas. A conexão é criada em **Add Connection > Connect**, colando a connection string do Atlas (obtida após criar usuário/senha e liberar o IP); depois, **Create New Playground**, com `use("minishop")` para entrar no banco e `db.runCommand({ping:1})` para validar a conexão.
>
> **Segurança (vale para o código real):** a string de conexão do MongoDB carrega usuário e senha. Nunca cole a sua em anotação, print ou commit público — nos trechos abaixo ela aparece como `<sua-string-de-conexao>`. Se uma credencial já foi exposta em repositório, o certo é trocá-la no provedor.

### Conceito central: documento em vez de linha de tabela

Os bancos de dados orientados a documentos, como o MongoDB, *se destacam por armazenar dados em documentos*, oferecendo uma estrutura muito mais flexível em comparação com as tabelas rígidas dos bancos de dados relacionais.

- A unidade básica de armazenamento é o **documento**, que geralmente utiliza o formato `JSON` ou `BSON`.
- Os campos podem variar dentro dos documentos de uma mesma coleção, e é possível incluir novos campos ou arrays sem a necessidade de um esquema global.
- Um documento pode conter informações detalhadas e variadas, como dados de usuário, preferências, histórico de compras e múltiplos endereços, tudo em um único lugar.
- Os documentos são organizados em **collections** (coleções), agrupamentos lógicos de documentos. Uma collection é semelhante a uma tabela, mas não exige uma estrutura fixa para todos os documentos que a compõem. Isso facilita a adição ou eliminação de campos sem migrações complexas.

> A flexibilidade é a principal vantagem dessa abordagem, pois a estrutura de um documento pode evoluir ao longo do tempo sem impactar outros documentos ou exigir mudanças globais no banco de dados.

Embora a flexibilidade seja um grande benefício, ela também exige responsabilidade na organização e consistência dos dados: sem esquema imposto pelo banco, quem garante que os documentos fazem sentido é a aplicação. O modelo orientado a documentos é ideal para cenários que demandam flexibilidade e escalabilidade, como o registro de eventos, logs de aplicação, históricos de transações e catálogos de e-commerce, onde os atributos dos itens podem variar bastante.

**O exemplo do curso:** os eventos da MiniShop na coleção `events`. Repare como cada tipo de evento tem os campos que fazem sentido para ele — o evento de carrinho ganha um campo `meta` aninhado que os outros não têm, e nada quebra por isso.

### Passo 1 — Entrar no banco e preparar a coleção

```js
// Seleciona o banco de dados.
// Aqui estou dizendo para o Playground que os próximos comandos vão ser
// executados dentro do database "minishop". Isso é como "entrar" no banco.
use("minishop");

// Limpando o ambiente.
db.events.drop();

// Recriando a collection.
db.createCollection("events");
```

> **Cuidado:** `db.events.drop()` apaga a coleção inteira, com todos os documentos. Aqui ele serve para começar o exercício do zero — em base de verdade, esse comando não se digita sem pensar duas vezes.

**Resultado esperado:** coleção `events` vazia e pronta para receber os documentos do próximo passo.

### Passo 2 — Inserir documentos (insertOne)

Três eventos da MiniShop, um de cada tipo. Note a evolução dos campos: no primeiro, `user_id` é `null` (ninguém logado ainda); no segundo, já tem valor; no terceiro, aparece o objeto aninhado `meta`.

```js
use("minishop");

// Evento 1: inicialização da aplicação.
db.events.insertOne({
  event_type: "APP_STARTED",
  message: "MiniShop iniciada",
  user_id: null,
  session_id: "s-001",
  created_at: new Date("2026-01-28T10:00:00Z")
});

// Evento 2: login do usuário.
// Repare que agora o campo user_id já possui um valor,
// indicando que um usuário foi autenticado.
db.events.insertOne({
  event_type: "LOGIN",
  message: "Usuário autenticado",
  user_id: "u-100",
  session_id: "s-001",
  created_at: new Date("2026-01-28T10:02:10Z")
});

// Evento 3: adição de item ao carrinho.
// Além dos campos que já vimos, aparece um novo campo chamado meta:
// um objeto JSON aninhado, com informações específicas desse tipo
// de evento, como o SKU do produto e a quantidade.
db.events.insertOne({
  event_type: "ADD_TO_CART",
  message: "Adicionou item ao carrinho",
  user_id: "u-100",
  session_id: "s-001",
  created_at: new Date("2026-01-28T10:03:25Z"),
  meta: { sku: "SKU-001", qty: 2 }
});
```

**Resultado esperado:** três documentos na coleção, cada um com um `_id` gerado automaticamente pelo MongoDB (é esse `_id` que identifica o documento de forma única — ele volta no Passo 5).

### Passo 3 — Consultar com filtros (find)

**Filtro simples** — todos os documentos cujo `event_type` seja `LOGIN`:

```js
use("minishop");
db.events.find({ event_type: "LOGIN" });
```

**Filtro em campo aninhado** — usa-se a notação de ponto para acessar o `sku` dentro do objeto `meta`. Repare nas aspas: `"meta.sku"` é o nome do caminho, não uma variável:

```js
use("minishop");
db.events.find({ "meta.sku": "SKU-001" });
```

**Mais de um valor ao mesmo tempo — `$in`** (equivalente a um "OU" dentro do mesmo campo):

```js
use("minishop");
db.events.find({
  event_type: { $in: ["LOGIN", "ADD_TO_CART"] }
});
```

**Combinando filtros** — quando colocamos mais de um campo no filtro, o MongoDB aplica automaticamente um **AND** lógico: ambos os critérios precisam ser verdadeiros:

```js
use("minishop");
db.events.find({
  user_id: "u-100",
  event_type: "ADD_TO_CART"
});
```

**Filtrando por período de tempo** — `$gte` é "maior ou igual" e `$lte` é "menor ou igual":

```js
use("minishop");
db.events.find({
  created_at: {
    $gte: new Date("2026-01-28T10:02:00Z"),
    $lte: new Date("2026-01-28T10:04:00Z")
  }
});
```

**Resultado esperado:** cada consulta devolve só os documentos que casam com o filtro — por exemplo, a de período retorna os eventos de login (10:02:10) e de carrinho (10:03:25), mas não o de inicialização (10:00:00).

### Passo 4 — Ordenar e projetar campos (sort e projeção)

**Ordenando pelo tempo** — `sort({ created_at: -1 })` ordena de forma decrescente, do mais recente para o mais antigo (`1` seria crescente):

```js
use("minishop");
db.events.find().sort({ created_at: -1 });
```

**Listando só os campos relevantes (projeção)** — o segundo objeto do `find` diz quais campos queremos ver no resultado, deixando a visualização mais limpa e focada em logs. `1` significa "mostra este campo":

```js
use("minishop");
db.events.find(
  {},
  {
    event_type: 1,
    message: 1,
    user_id: 1,
    created_at: 1
  }
);
```

**Resultado esperado:** os documentos voltam só com os campos pedidos (o `_id` continua aparecendo, pois ele é incluído por padrão), na ordem definida quando o `sort` é usado.

### Passo 5 — Atualizar documentos (updateOne e updateMany)

**Atualizar um documento** — `updateOne` altera apenas o primeiro documento que corresponder ao filtro. Aqui o filtro usa o `_id` para identificar exatamente qual documento deve ser atualizado; o `ObjectId` garante que estamos apontando para um documento único. O operador **`$set`** indica quais campos devem ser criados ou atualizados — neste caso, adicionando o campo `status` com o valor `confirmed`:

```js
use("minishop");

db.events.updateOne(
  { _id: ObjectId("697abbe90565f31c96052380") },
  { $set: { status: "confirmed" } }
);

// Após o update, consultamos para verificar o resultado
// da alteração nos eventos de ADD_TO_CART.
db.events.find({ event_type: "ADD_TO_CART" });
```

> **Atenção ao copiar:** o `ObjectId("697abbe90565f31c96052380")` acima é o do ambiente em que a anotação foi feita. No seu banco, o `_id` será outro — copie o `_id` real do documento que a sua consulta retornou.

**Atualizar vários documentos** — `updateMany` aplica a alteração em todos os que casam com o filtro. Aqui, todos os eventos da sessão `s-001` ganham a etiqueta `session_tag`:

```js
use("minishop");

db.events.updateMany(
  { session_id: "s-001" },
  { $set: { session_tag: "aula-4-3" } }
);
```

**Resultado esperado:** os documentos atualizados passam a ter os campos novos (`status`, `session_tag`) sem perder os campos que já tinham — `$set` mexe só no que foi indicado.

### Passo 6 — Apagar documentos (deleteMany)

Removendo todos os eventos do tipo `APP_STARTED`, simulando uma limpeza de logs antigos:

```js
use("minishop");

db.events.deleteMany(
  { event_type: "APP_STARTED" }
);
```

**Resultado esperado:** uma nova consulta por `APP_STARTED` não retorna mais nada; os demais eventos continuam na coleção.

> **Cuidado:** `deleteMany` apaga **todos** os documentos do filtro, sem pedir confirmação. Confira o filtro com um `find` antes de trocar para `deleteMany` — é o mesmo cuidado do `WHERE` no SQL.

### Passo 7 — O mesmo fluxo em Python (PyMongo)

A pasta `mongodb-python-test-5-2/` executa o mesmo roteiro pelo Python, organizado em services (`setup`, `insert`, `query`, `update`, `delete`). A tradução é quase palavra por palavra: `insertOne` vira `insert_one`, `updateMany` vira `update_many`, e os filtros continuam sendo dicionários com os mesmos operadores (`$in`, `$gte`, `$lte`, `$set`).

Conexão (arquivo `src/mongo_client.py`, com a credencial omitida):

```python
from pymongo import MongoClient

def get_db():
    client = MongoClient("<sua-string-de-conexao>")
    return client["minishop"]
```

Consultas equivalentes às do Playground (de `src/services/query_service.py`):

```python
print(list(db.events.find({"event_type": "LOGIN"})))
print(list(db.events.find({"meta.sku": "SKU-001"})))
print(list(db.events.find({"event_type": {"$in": ["LOGIN", "ADD_TO_CART"]}})))
print(list(db.events.find({"user_id": "u-100", "event_type": "ADD_TO_CART"})))
print(list(db.events.find().sort("created_at", -1)))
```

Atualização e remoção (de `update_service.py` e `delete_service.py`) — repare que, no Python, o `_id` é pego do próprio documento encontrado, em vez de digitado na mão:

```python
db.events.update_one({"_id": event["_id"]}, {"$set": {"status": "confirmed"}})
db.events.delete_many({"event_type": "APP_STARTED"})
```

E o `main.py` roda o roteiro na ordem (o reset da coleção fica comentado, para não apagar a base a cada execução):

```python
def main():
    db = get_db()
    # reset_collection(db)
    insert_events(db)
    run_queries(db)
    update_events(db)
    delete_events(db)
```

> **Onde isso vive na MiniShop:** o adaptador `adapters/event_mongodb.py` implementa o Port `EventStore` gravando cada evento como documento na coleção `events`, com um campo `expire_at` calculado a partir de uma retenção de 7 dias, e lê os últimos eventos com `find(...).sort("ts", DESCENDING).limit(n)` — o mesmo `sort` decrescente do Passo 4.
>
> Confirmado no curso: **não** é criado índice TTL para o `expire_at` — o campo sozinho não expira nada. A limpeza é manual, com `delete_many` filtrando `expire_at <= agora` no logout/exclusão de sessão. O índice criado no MongoDB é o composto `session_id` + `ts`.

### Erros comuns

- **Filtro aninhado sem aspas:** `db.events.find({ meta.sku: "SKU-001" })` quebra. O caminho com ponto vai entre aspas: `{ "meta.sku": "SKU-001" }`.
- **`ObjectId` copiado da anotação:** o `_id` de outro ambiente não existe no seu banco, e o `updateOne` simplesmente não encontra documento para atualizar. Sempre pegue o `_id` da sua própria consulta.
- **Atualizar sem `$set`:** sem o operador, o documento pode ser substituído pelo objeto informado, perdendo os outros campos. Para criar/alterar campos mantendo o resto, use `{ $set: { ... } }`.
- **`deleteMany` com filtro errado:** apaga tudo que casar, sem volta. Rode o `find` com o mesmo filtro antes e confira o que voltaria.
- **Esperar esquema rígido:** documento novo com campo a mais não gera erro — é a flexibilidade do modelo. O outro lado da moeda: campo digitado errado (`event_typo`) também não gera erro, só cria um documento "torto" que as consultas não encontram. A consistência é responsabilidade da aplicação.

### Checklist do Tema 04

- [ ] Entrei no banco `minishop` e preparei a coleção `events`
- [ ] Inserí os três eventos com `insertOne` e vi o `_id` gerado
- [ ] Consultei por campo simples, campo aninhado (`"meta.sku"`), `$in`, AND de filtros e período (`$gte`/`$lte`)
- [ ] Ordenei com `sort({ created_at: -1 })` e projetei só os campos relevantes
- [ ] Atualizei um documento com `updateOne` + `$set` e vários com `updateMany`
- [ ] Apaguei com `deleteMany` depois de conferir o filtro com `find`
- [ ] Rodei o fluxo equivalente em Python (`mongodb-python-test-5-2/`)
- [ ] Sei explicar documento, collection e por que a flexibilidade exige responsabilidade

---

## Tema 05 · Cassandra: escala, partição e séries temporais

### Objetivo

Entender o modelo Wide-Column, criar keyspace e tabelas com CQL, inserir métricas e consultar do jeito que o Cassandra gosta: sempre pela chave de partição, com a chave de agrupamento ordenando o resultado.

### Antes de começar

- Cassandra rodando e acessível. Nas anotações originais, o acesso foi pelo container Docker: `docker exec -it cassandra-minishop cqlsh`.
- Para a parte em Python: driver `cassandra-driver` instalado (no `requeriments.txt` da MiniShop consta `cassandra-driver==3.29.3`) e o Cassandra exposto em `127.0.0.1`, porta `9042` (porta padrão do protocolo nativo; no Docker, é a porta mapeada).

> **Como o Cassandra foi subido no curso:** `docker run --name cassandra-minishop -d -p 9042:9042 cassandra:4.1` (imagem `cassandra:4.1`, container `cassandra-minishop`, porta `9042` mapeada). O acesso ao `cqlsh` é com `docker exec -it cassandra-minishop cqlsh`.

### Conceito central: modelar pela consulta, distribuir pela partição

O Cassandra é um banco de dados NoSQL projetado para lidar com grandes volumes de dados distribuídos, focando na escalabilidade horizontal e no acesso rápido. Sua arquitetura difere dos bancos de dados relacionais, pois não prioriza relações complexas ou normalização.

- Um conceito chave é o modelo **Wide-Column**, onde as tabelas não possuem uma estrutura rígida. Cada linha pode ter um conjunto distinto de colunas, permitindo flexibilidade e eficiência para dados que evoluem. As colunas podem ser adicionadas dinamicamente.

A organização e distribuição dos dados são garantidas por duas chaves principais, que juntas formam a **Primary Key (chave primária)**:

1. **Partition Key (Chave de Partição)**: é a responsável por determinar em qual nó do cluster o dado será armazenado. Um algoritmo de hash é aplicado a essa chave para definir a partição. Todos os dados com a mesma chave de partição são agrupados na mesma partição física. A escolha da Partition Key é crucial para uma distribuição equilibrada, evitando sobrecarga em nós específicos e garantindo o desempenho.
2. **Clustering Key (Chave de Agrupamento)**: define a ordem dos dados dentro de uma mesma partição. Ela não afeta a distribuição, mas sim a organização interna dos registros — e permite que as consultas sejam rápidas, pois os dados já estão organizados em uma sequência predefinida. Por exemplo, se a Partition Key for o ID do usuário, a Clustering Key pode ser um timestamp para ordenar os eventos desse usuário ao longo do tempo.

Ao inserir dados, é crucial fornecer os valores para todos os campos da chave primária, pois eles são essenciais para o Cassandra determinar onde e como os dados serão gravados.

**Limitações e boas práticas:**

> *O Cassandra não suporta joins, como nos bancos de dados relacionais. Para contornar isso, é comum desnormalizar os dados ou duplicá-los em tabelas diferentes. Ele também não é adequado para varreduras completas de tabelas. As consultas devem sempre se basear na Partition Key e, idealmente, na Clustering Key para filtros e ordenação.*

> *A normalização tradicional, que é fundamental em bancos de dados relacionais para a integridade, não se aplica bem ao Cassandra. Aqui, a desnormalização e a redundância de dados são práticas recomendadas para otimizar a leitura e reduzir a latência em sistemas distribuídos.*

Compreender esses conceitos de Wide-Column, Partition Key e Clustering Key é essencial para trabalhar eficientemente com o Cassandra e aproveitar ao máximo sua capacidade.

> **Leitura prática:** no relacional, você cria a tabela uma vez e inventa a consulta depois. No Cassandra é o contrário: primeiro você decide a consulta ("quero os pontos da métrica X no dia Y, do mais recente para o mais antigo"), e a tabela nasce desenhada para responder exatamente isso — mesmo que isso signifique duplicar dado em outra tabela para outra consulta.

### Passo 1 — Entrar no cqlsh e criar o keyspace

O **keyspace** é o agrupamento de tabelas do Cassandra (papel parecido com o de um banco de dados), e é nele que se define como os dados serão replicados entre os nós.

```shell
docker exec -it cassandra-minishop cqlsh
```

Já dentro do `cqlsh`:

```sql
-- Lista os keyspaces existentes
DESCRIBE KEYSPACES;

-- Cria o keyspace do projeto
CREATE KEYSPACE minishop_plataform
WITH replication = {
  'class': 'SimpleStrategy',
  'replication_factor': 1
};

-- Confere se ele apareceu
DESCRIBE KEYSPACES;

-- Entra no keyspace: os próximos comandos valem para ele
USE minishop_plataform;
```

Sobre a replicação deste exemplo: `SimpleStrategy` com `replication_factor: 1` significa uma única cópia de cada dado — configuração simples e didática, adequada para ambiente local de um nó só.

> **Os dois nomes de keyspace existem, em contextos diferentes:** no laboratório manual de CQL (Aula 06) cria-se `minishop_plataform` (com essa grafia); na integração do projeto (Aula 07), o adaptador usa/cria `minishop_metrics` — é esse o nome do projeto integrado. São keyspaces diferentes: dado gravado em um não aparece no outro.
>
> Confirmado no curso: a configuração de replicação para ambiente real (mais nós, fator maior, outra estratégia) **não** é mostrada. Há a explicação conceitual de distribuição/partição e a criação do keyspace de laboratório com `SimpleStrategy` e `replication_factor: 1`, como acima.

**Resultado esperado:** o segundo `DESCRIBE KEYSPACES;` lista o keyspace recém-criado, e o prompt do `cqlsh` passa a trabalhar dentro dele após o `USE`.

### Passo 2 — Primeira tabela: métricas simples

```sql
CREATE TABLE simple_metrics (
  metric_name text,
  metric_time timestamp,
  metric_value int,
  PRIMARY KEY (metric_name, metric_time)
);

INSERT INTO simple_metrics (metric_name, metric_time, metric_value)
VALUES ('page_views', toTimestamp(now()), 120);

INSERT INTO simple_metrics (metric_name, metric_time, metric_value)
VALUES ('page_views', toTimestamp(now()), 135);

INSERT INTO simple_metrics (metric_name, metric_time, metric_value)
VALUES ('orders_created', toTimestamp(now()), 5);

SELECT * FROM simple_metrics WHERE metric_name = 'page_views';
```

Como ler essa tabela:

- `PRIMARY KEY (metric_name, metric_time)`: o primeiro campo, `metric_name`, é a **Partition Key** — todos os pontos de `page_views` moram na mesma partição. O segundo, `metric_time`, é a **Clustering Key** — dentro da partição, os pontos ficam ordenados pelo tempo.
- `toTimestamp(now())` gera o instante atual já no formato de `timestamp` da coluna.
- A consulta filtra por `metric_name = 'page_views'`, ou seja, vai direto à partição certa. É esse o padrão de consulta que o Cassandra espera.

**Resultado esperado:** o `SELECT` devolve as duas linhas de `page_views` (valores 120 e 135), ordenadas pelo `metric_time`. A linha de `orders_created` não aparece, pois está em outra partição.

### Passo 3 — Modelagem de séries temporais: métrica por dia

A tabela principal do projeto guarda pontos de métrica agrupados por **métrica + dia**, ordenados do mais recente para o mais antigo:

```sql
CREATE TABLE IF NOT EXISTS metric_points_by_day (
  metric text,
  day date,
  ts timestamp,
  value double,
  tags map<text, text>,
  PRIMARY KEY ((metric, day), ts)
) WITH CLUSTERING ORDER BY (ts DESC);
```

Como ler essa chave — atenção aos parênteses duplos, eles são a parte mais importante:

- `PRIMARY KEY ((metric, day), ts)`: a **Partition Key é composta** por `metric` **e** `day` juntos (é o que os parênteses internos indicam). Todos os pontos de uma métrica num mesmo dia ficam na mesma partição — e o dia novo começa uma partição nova, o que evita partições gigantes crescendo para sempre.
- `ts` é a **Clustering Key**, e o `WITH CLUSTERING ORDER BY (ts DESC)` já grava os pontos do mais recente para o mais antigo. A consulta "últimos pontos do dia" lê o começo da partição, sem precisar ordenar nada na hora.
- `tags map<text, text>` é uma coluna do tipo mapa (pares chave-valor dentro da própria linha) para etiquetas livres como `{'name': 'logins'}` ou `{'op': 'view_catalog'}`.

Inserindo pontos e consultando:

```sql
INSERT INTO metric_points_by_day (metric, day, ts, value, tags)
VALUES ('counter', '2026-02-02', toTimestamp(now()), 1, {'name':'logins'});

INSERT INTO metric_points_by_day (metric, day, ts, value, tags)
VALUES ('latency_ms', '2026-02-02', toTimestamp(now()), 150.44, {'op':'view_catalog'});

INSERT INTO metric_points_by_day (metric, day, ts, value, tags)
VALUES ('counter', '2026-02-02', toTimestamp(now()), 1, {'name':'catalog_views'});

SELECT ts, metric, value, tags
FROM metric_points_by_day
WHERE metric = 'counter'
  AND day = '2026-02-02'
LIMIT 10;
```

Repare que o `WHERE` informa **as duas** colunas da Partition Key (`metric` e `day`) — é assim que o Cassandra sabe em qual nó/partição procurar. O `LIMIT 10` pega só os 10 pontos mais recentes, graças à ordenação decrescente já gravada.

**Resultado esperado:** as duas linhas de `counter` do dia `2026-02-02` (tags `logins` e `catalog_views`), da mais recente para a mais antiga. O ponto de `latency_ms` fica de fora por ser de outra partição.

### Passo 4 — Tabela de snapshot de contadores

Para ler o valor atual de um contador sem varrer a série temporal inteira, o projeto mantém uma segunda tabela enxuta — é a desnormalização/duplicação recomendada no Cassandra: cada tabela serve a uma consulta.

```sql
CREATE TABLE IF NOT EXISTS counters_snapshot (
  name text PRIMARY KEY,
  value bigint,
  updated_at timestamp
);

INSERT INTO counters_snapshot (name, value, updated_at)
VALUES ('logins', 1, toTimestamp(now()));

INSERT INTO counters_snapshot (name, value, updated_at)
VALUES ('catalog_views', 1, toTimestamp(now()));

SELECT * FROM counters_snapshot;
```

Aqui a Primary Key é só `name`: cada contador é a sua própria partição, e a leitura do valor atual é direta.

**Resultado esperado:** duas linhas, `logins` e `catalog_views`, cada uma com valor `1` e o instante da gravação.

### Passo 5 — O mesmo fluxo em Python (driver oficial)

A pasta `cassandra-python-test-7-1/` executa os Passos 3 e 4 pelo Python. A conexão fica em `src/cassandra_client.py` e os comandos CQL, como constantes em `src/cql_steps.py`:

```python
from cassandra.cluster import Cluster

def get_session(host: str = "127.0.0.1", port: int = 9042):
    cluster = Cluster([host], port=port)
    session = cluster.connect()
    return cluster, session
```

O `main.py` roda o roteiro completo e imprime os `SELECT`s no terminal: derruba o keyspace se existir (`DROP KEYSPACE IF EXISTS`, para o teste ser reproduzível), recria o keyspace `minishop_metrics`, cria `metric_points_by_day`, insere os três pontos, consulta os contadores, cria `counters_snapshot`, insere os dois snapshots e consulta a tabela — fechando sessão e cluster no `finally`.

> **Cuidado:** o `DROP KEYSPACE` do roteiro apaga o keyspace inteiro com todas as tabelas. Ele existe para o exercício rodar do zero quantas vezes for preciso — não é comando para ambiente com dado de verdade.

> **Onde isso vive na MiniShop:** o adaptador `adapters/metrics_cassandra.py` implementa o Port `MetricsStore` sobre as mesmas duas tabelas (`metric_points_by_day` e `counters_snapshot`, keyspace `minishop_metrics`, com `ensure_schema=True` criando o esquema se não existir). Ao gravar um ponto, ele deriva o `day` a partir do timestamp do ponto — ou seja, quem escreve já entrega a Partition Key completa, como manda o modelo.

### Erros comuns

- **Consultar sem a Partition Key:** um `SELECT` filtrando só por `value` ou por `ts` obriga o Cassandra a varrer tudo — ele não foi feito para varredura completa de tabela. A consulta certa sempre informa a Partition Key (e, na tabela por dia, as duas colunas: `metric` **e** `day`).
- **Esquecer os parênteses duplos:** `PRIMARY KEY (metric, day, ts)` e `PRIMARY KEY ((metric, day), ts)` são modelos diferentes. Sem os parênteses internos, a Partition Key é só `metric`, e `day` vira parte do agrupamento — a partição de uma métrica cresce para sempre.
- **Inserir sem algum campo da Primary Key:** todos os campos da chave são obrigatórios na escrita, pois é deles que o Cassandra tira onde e como gravar. Faltou um, o `INSERT` é recusado.
- **Procurar join:** não há. Se a leitura precisa de dado de duas tabelas juntas, a resposta no Cassandra é desnormalizar — duplicar o dado na tabela da consulta, como o `counters_snapshot` faz ao lado da série temporal.
- **Keyspace trocado:** gravar em `minishop_plataform` pelo `cqlsh` e consultar `minishop_metrics` pelo Python (ou o contrário) faz o dado "sumir" — ele está no outro keyspace. Confira sempre em qual keyspace você está (`USE` no `cqlsh`, parâmetro no código).
- **Conexão recusada no Python:** o código espera o Cassandra em `127.0.0.1:9042`. Container parado ou porta não mapeada = nada conecta.

### Checklist do Tema 05

- [ ] Entrei no `cqlsh` e criei o keyspace com `SimpleStrategy` e fator 1
- [ ] Criei `simple_metrics` e sei dizer qual coluna é Partition Key e qual é Clustering Key
- [ ] Inserí pontos com `toTimestamp(now())` e consultei filtrando pela partição
- [ ] Criei `metric_points_by_day` com Partition Key composta `((metric, day), ts)` e ordem `ts DESC`
- [ ] Consultei informando `metric` e `day`, com `LIMIT`
- [ ] Criei e consultei `counters_snapshot`
- [ ] Rodei o fluxo equivalente em Python (`cassandra-python-test-7-1/`)
- [ ] Sei explicar por que desnormalizar e duplicar é o caminho no Cassandra — e por que join e varredura completa não são

---

## Tema 06 · Juntando tudo: a MiniShop com os três bancos

### Objetivo

Ver o sistema inteiro funcionando com cada dado no seu banco — e provar, trocando as chaves do `main.py`, que o núcleo não percebe a troca.

### Antes de começar

- Os três serviços acessíveis nos endereços que o código espera: Redis em `localhost:6379`, MongoDB pela string de conexão do adaptador de eventos e Cassandra em `127.0.0.1:9042`.
- Dependências instaladas a partir do `minishop/requeriments.txt` (entre elas: `redis`, `pymongo` e `cassandra-driver`).

> **Ordem oficial de integração no curso:** primeiro o Redis (Aula 03), depois o MongoDB (Aula 05) e por fim o Cassandra (Aula 07) — a integração é incremental, sem uma aula única final plugando tudo de uma vez. O fechamento vem na Aula 07, com as análises dos modelos do Redis, do MongoDB e do Cassandra.

### Passo a passo

1. Abra `minishop/src/main.py` e confira as três chaves didáticas: `USE_REDIS_FOR_SESSION`, `USE_MONGODB_FOR_EVENTS` e `USE_CASSANDRA_FOR_METRICS`.
2. Com as três em `True`, rode a aplicação: sessão e carrinho vão para o Redis (TTL de 30 minutos), eventos para o MongoDB (coleção `events`, retenção de 7 dias) e métricas para o Cassandra (keyspace `minishop_metrics`).
3. Faça o caminho feliz da loja: login, ver catálogo, adicionar ao carrinho, finalizar a compra, ver eventos e ver métricas. Cada ação exercita um banco diferente sem a tela saber disso.
4. Agora a prova dos Ports & Adapters: mude uma chave para `False` (por exemplo, `USE_CASSANDRA_FOR_METRICS = False`) e rode de novo. As métricas passam a viver em memória e o comportamento da aplicação é o mesmo — só o adaptador mudou.
5. Volte as chaves para `True` ao terminar, para o projeto ficar no estado "com bancos de verdade".

### Resultado esperado

A MiniShop funciona igual nos dois modos (banco real ou memória). O que muda é onde o dado mora e o que acontece com ele: sessão expira em 30 minutos no Redis, evento fica consultável como documento no MongoDB e métrica fica na série temporal do Cassandra.

### Erros comuns

- **Um dos serviços parado:** com a chave em `True` e o banco fora do ar, a aplicação quebra na subida ou na primeira operação daquele papel. Ou suba o serviço, ou volte a chave para `False` enquanto estuda outra parte.
- **Achar que trocou o banco e não trocou:** confira se salvou o `main.py` e se está rodando o arquivo certo — a pasta tem também `mainInMemory.py` e `mainRedis.py`, de etapas anteriores do projeto.

### Checklist do Tema 06

- [ ] Rodei a MiniShop com os três bancos ligados
- [ ] Fiz login, comprei e vi eventos e métricas
- [ ] Desliguei uma chave `USE_*`, rodei em memória e confirmei o mesmo comportamento
- [ ] Sei dizer, para cada dado da loja, qual banco guarda e por quê

---

## Glossário rápido

| Termo | Significado |
|---|---|
| **NoSQL** | Família de bancos que não seguem o modelo relacional de tabelas e joins; cada tipo resolve um problema |
| **Key-Value** | Modelo chave-valor: chave única apontando para um valor (Redis) |
| **Document** | Modelo de documentos semiestruturados em JSON/BSON (MongoDB) |
| **Wide Column** | Modelo em que cada linha pode ter um conjunto variável de colunas, distribuído entre nós (Cassandra) |
| **Port** | Contrato/interface que diz **o que** a aplicação precisa, sem dizer como |
| **Adaptador** | Implementação concreta de um Port para uma tecnologia específica |
| **TTL (Time to Live)** | Tempo de vida de um dado; vencido o prazo, ele é removido automaticamente |
| **RDB** | Persistência do Redis por snapshots periódicos |
| **AOF** | Persistência do Redis registrando cada operação de escrita |
| **Hash (Redis)** | Conjunto de campos e valores agrupados sob uma única chave, como um objeto |
| **Operação atômica** | Operação que acontece por inteiro ou não acontece; segura com acessos simultâneos |
| **Documento** | Unidade básica do MongoDB: um registro em JSON/BSON, com campos que podem variar |
| **Collection** | Agrupamento lógico de documentos no MongoDB; parecida com tabela, sem estrutura fixa |
| **Projeção** | Escolher quais campos a consulta devolve |
| **Keyspace** | Agrupamento de tabelas no Cassandra, onde se define a replicação |
| **Partition Key** | Parte da chave primária que decide em qual nó/partição o dado mora |
| **Clustering Key** | Parte da chave primária que ordena os dados dentro da partição |
| **CQL** | Linguagem de consulta do Cassandra, parecida com SQL na sintaxe, diferente no modelo |
| **cqlsh** | Interface de linha de comando do Cassandra |
| **Desnormalização** | Duplicar dado de propósito para a leitura ficar rápida, sem join |
| **Série temporal** | Dados organizados pelo tempo (métricas, logs), consultados por período |

---

## Modelo para as próximas aulas

Copie esta estrutura a cada novo tema. É assim que vamos manter o padrão:

```markdown
## Tema XX · Nome do tema

### Objetivo
O que consigo fazer ao final, em uma ou duas frases.

### Antes de começar
- O que precisa estar pronto (serviço no ar, biblioteca, arquivo).

### Passo a passo
1. Ação concreta, na ordem de execução.
2. Próxima ação, com o comando exato.

### Código
Comandos prontos para copiar, com comentário do que cada um faz.

### Resultado esperado
Como confirmar que funcionou (o que aparece na tela).

### Erros comuns
- Erro provável: causa e como resolver.

### Checklist
- [ ] Item executado e conferido
```
