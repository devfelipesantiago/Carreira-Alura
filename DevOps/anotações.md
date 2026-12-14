# DevOps: Docker e API AllBooks (JSONServer + JWT)

> **Objetivo destas anotações:** ser um guia prático de consulta. Quem ler deve conseguir entender os conceitos e executar os passos mesmo sem ter assistido às aulas.
>
> **Fontes destas anotações:** o código que já está nesta pasta — `Docker/` (`Dockerfile` + `app.py`) e `GitHub/allbooks-aula-01/` (servidor Node com JSONServer + JWT e o `anotações.md` original do projeto, cujo conteúdo foi preservado e reorganizado aqui) — conferido com os cursos oficiais da Alura **Containers e Docker: empacotamento, isolamento e gestão** e **DevOps: trabalhando com repositórios no GitHub**.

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

| Tema | Assunto | Fonte nesta pasta | Status |
|---|---|---|---|
| 01 | Docker: imagem, container e Dockerfile | `Docker/Dockerfile`, `Docker/app.py` | Anotado |
| 02 | AllBooks: subir a API mockada (JSONServer) | `GitHub/allbooks-aula-01/` | Anotado |
| 03 | Registro, login e JWT | `src/routes/publicRoutes.js`, `src/services/authService.js` | Anotado |
| 04 | Rotas públicas × protegidas e testes | `src/server.js`, `src/middleware/`, `src/test/` | Anotado |

> **Cursos oficiais:** Docker — (1) Fundamentos e instalação do Docker; (2) Comandos e Ciclo de Vida; (3) Dockerfile Básico e Instruções; (4) Persistência e Volumes no Docker; (5) Docker Redes e Comunicação. GitHub — (1) Conhecendo os comandos iniciais; (2) Trabalhando com branches; (3) Conflitos, Issues e Pull Requests; (4) Integração contínua com GitHub; (5) Dependabot. As anotações seguem organizadas por tema, a partir do código.

## O contexto: dois projetos pequenos, dois conceitos grandes

Esta pasta guarda dois exercícios diferentes, mas que se complementam no mundo DevOps:

- **`Docker/`** — um programa Python de uma linha (`print("Hello World")`) empacotado num **container**. O objetivo não é o programa: é aprender a transformar "funciona na minha máquina" em uma **imagem** que roda igual em qualquer máquina com Docker.
- **`GitHub/allbooks-aula-01/`** — a **AllBooks**, loja virtual que vende livros da Casa do Código. É um MVP que está só começando e ainda tem muitas funcionalidades novas para serem desenvolvidas. O que existe aqui é o **back-end mockado** dela: uma API REST feita com **json-server** (que transforma um arquivo JSON em rotas REST) mais **autenticação JWT** escrita à mão. Serve para o front-end ser desenvolvido e testado antes de existir um back-end de verdade.

A ligação entre os dois: em um pipeline de entrega, você constrói a aplicação (tema 02–04), empacota em imagem Docker (tema 01) e publica. Aqui cada metade foi estudada separada.

### Mapa rápido dos arquivos

```text
DevOps/
├── Docker/
│   ├── Dockerfile          # receita da imagem
│   └── app.py              # programa empacotado (Hello World)
└── GitHub/
    └── allbooks-aula-01/
        ├── anotações.md    # notas originais do projeto (preservadas aqui)
        ├── package.json    # scripts e dependências Node
        └── src/
            ├── server.js                       # sobe o servidor na porta 8000
            ├── routes/publicRoutes.js          # /registrar, /login, /lancamentos, /mais-vendidos
            ├── middleware/authenticationMiddleware.js  # confere o token JWT
            ├── services/authService.js         # cria e verifica tokens
            ├── services/userService.js         # emailExiste / usuarioExiste
            ├── config/database.js              # lê os arquivos JSON de dados
            ├── data/database.json              # livros, autores, categorias, pedidos
            ├── data/usuarios.json              # usuários registrados
            └── test/userService.spec.js        # testes com Jest
```

---

## Tema 01 · Docker: imagem, container e Dockerfile

### Objetivo

Entender a diferença entre imagem e container, ler um `Dockerfile` linha a linha e conseguir construir a imagem do `app.py` e executá-la, conferindo o resultado.

### Antes de começar

- Docker instalado e rodando na máquina (Docker Desktop no Windows/Mac ou Docker Engine no Linux).
- Terminal aberto na pasta `DevOps/Docker/` — é lá que estão o `Dockerfile` e o `app.py`.

Confira se o Docker responde:

```bash
docker --version
docker ps
```

**Resultado esperado:** a versão é impressa e `docker ps` lista os containers em execução (pode ser uma lista vazia, só com o cabeçalho). Se der erro de conexão com o daemon, o Docker não está rodando — abra o Docker Desktop primeiro.

### Conceito central: imagem × container

- **Imagem** é o pacote fechado e imutável: sistema operacional mínimo + runtime (aqui, Python) + seu código + o comando de partida. É como uma "foto" do ambiente pronto. Imagens são construídas uma vez e podem ser copiadas para qualquer máquina.
- **Container** é uma **instância em execução** de uma imagem. Da mesma imagem você pode subir vários containers, como vários processos do mesmo programa. Quando o programa termina, o container para (mas continua existindo parado até ser removido).
- **Dockerfile** é a receita em texto que descreve como construir a imagem, passo a passo. Cada instrução vira uma **camada** (layer) da imagem, e o Docker reaproveita camadas em cache quando nada mudou — por isso builds repetidos são rápidos.

Analogia: a imagem é a receita já executada e congelada (o bolo pronto na caixa); o container é o bolo sendo servido. O Dockerfile é a receita escrita.

### Passo a passo

#### Passo 1 — Ler o Dockerfile real desta pasta

```dockerfile
FROM python:3.12-alpine

WORKDIR /app

COPY app.py .

ENTRYPOINT ["python"]

CMD ["app.py"]
```

Linha a linha:

| Instrução | O que faz |
|---|---|
| `FROM python:3.12-alpine` | Parte de uma imagem base pronta: Python 3.12 sobre Alpine Linux, uma distribuição mínima — imagem final pequena e rápida de baixar. O `3.12-alpine` é a **tag**, a versão exata da imagem base. |
| `WORKDIR /app` | Cria (se não existir) e entra na pasta `/app` dentro da imagem. Os comandos seguintes rodam a partir dela. |
| `COPY app.py .` | Copia o `app.py` da sua máquina (contexto de build) para dentro da imagem, na pasta atual (`/app`). |
| `ENTRYPOINT ["python"]` | Define o executável fixo do container: sempre que ele subir, roda `python`. |
| `CMD ["app.py"]` | Define o argumento padrão passado ao ENTRYPOINT. Juntando os dois: o container executa `python app.py`. |

E o programa empacotado, `app.py`, é uma linha só:

```python
print("Hello World")
```

**ENTRYPOINT × CMD — a diferença que cai em prova e em entrevista:**

- `ENTRYPOINT` é o comando principal e **não** é substituído pelo que você digita depois do nome da imagem no `docker run`.
- `CMD` é o argumento **padrão** e **é substituído** se você passar outro argumento no `docker run`.

Exemplo prático com esta imagem: `docker run hello-python -c "print('oi')"` executa `python -c "print('oi')"` — o `-c ...` tomou o lugar do `app.py` do CMD, mas o `python` do ENTRYPOINT continuou.

#### Passo 2 — Construir a imagem (build)

Na pasta `DevOps/Docker/`:

```bash
docker build -t hello-python .
```

- `docker build` constrói a imagem a partir do `Dockerfile`.
- `-t hello-python` dá um nome (tag) à imagem, para você chamá-la pelo nome depois.
- O `.` final é o **contexto de build**: a pasta que será enviada ao Docker e de onde o `COPY` tira os arquivos. Esquecer o `.` é o erro mais comum de quem está começando.

**Resultado esperado:** o Docker baixa a imagem base `python:3.12-alpine` (só na primeira vez), executa cada instrução mostrando os passos, e termina com algo como `naming to docker.io/library/hello-python` / `DONE`. Confira que a imagem existe:

```bash
docker images
```

Deve aparecer uma linha `hello-python` com tamanho na casa das dezenas de MB (o Alpine é enxuto).

#### Passo 3 — Executar o container (run)

```bash
docker run --rm hello-python
```

- `docker run` cria e inicia um container a partir da imagem.
- `--rm` apaga o container automaticamente quando ele termina — ideal para programas curtos como este, para não acumular containers parados.

**Resultado esperado:** o terminal imprime exatamente:

```text
Hello World
```

E o container encerra sozinho, porque o programa acabou. Isso é normal: container vive enquanto o processo principal vive.

#### Passo 4 — Inspecionar e limpar

```bash
docker ps        # containers rodando agora
docker ps -a     # todos, inclusive os parados
docker images    # imagens baixadas/construídas
```

Como usamos `--rm`, o `docker ps -a` não deve mostrar o container do Hello World. Se rodar sem `--rm`, ele fica listado como `Exited (0)` — o `0` é o código de saída do programa, indicando sucesso. Para remover um container parado e uma imagem:

```bash
docker rm <id-ou-nome-do-container>
docker rmi hello-python
```

### Código — resumo dos comandos do tema

```bash
cd DevOps/Docker
docker build -t hello-python .   # constrói a imagem a partir do Dockerfile
docker images                    # confirma que a imagem existe
docker run --rm hello-python     # executa: imprime Hello World e encerra
docker ps -a                     # confere containers (parados inclusive)
```

### Resultado esperado

- Imagem `hello-python` listada em `docker images`.
- `docker run --rm hello-python` imprime `Hello World`.
- Você sabe explicar, sem olhar: imagem × container, para que serve cada linha do Dockerfile e a diferença entre `ENTRYPOINT` e `CMD`.

### Erros comuns

- **`docker build` sem o `.` no final** → erro pedindo o contexto. O `.` é obrigatório: é a pasta enviada para o build.
- **`COPY app.py .` falhando com "file not found"** → você rodou o build de outra pasta. O `app.py` precisa estar dentro do contexto (a pasta do `.`).
- **Erro de conexão com o daemon** (`Cannot connect to the Docker daemon`) → Docker Desktop fechado ou serviço parado. Abra o Docker e tente de novo.
- **Container "some" depois de rodar** → não é erro: o programa terminou e, com `--rm`, o container foi removido. Sem `--rm`, ele aparece parado em `docker ps -a`.
- **Alterar o `app.py` e o resultado não mudar** → a imagem é imutável: depois de mudar o código, rode `docker build` de novo para gerar uma imagem nova. O cache de camadas faz isso ser rápido.

### Checklist

- [ ] `docker --version` e `docker ps` respondem sem erro.
- [ ] Build feito com `docker build -t hello-python .` a partir da pasta `Docker/`.
- [ ] `docker run --rm hello-python` imprimiu `Hello World`.
- [ ] Testei sobrescrever o CMD: `docker run --rm hello-python -c "print('oi')"`.
- [ ] Sei explicar imagem × container e ENTRYPOINT × CMD com minhas palavras.

> **Além deste Dockerfile, o curso de Docker cobre** comandos e ciclo de vida, instruções do Dockerfile, persistência/volumes e redes/comunicação entre containers. **Docker Compose e Docker Hub não fazem parte** da lista oficial desse curso. Nesta pasta só há o exemplo mínimo, então volumes e redes não têm código anotado aqui.

---

## Tema 02 · AllBooks: subir a API mockada (JSONServer)

### Objetivo

Instalar as dependências do projeto `allbooks-aula-01`, subir o servidor e confirmar que a API responde na porta 8000.

### Antes de começar

- Node.js e npm instalados (`node --version` e `npm --version` respondem).
- Terminal na pasta `DevOps/GitHub/allbooks-aula-01/`.

### Conceito central: API mockada com json-server

Um **mock** é uma imitação funcional de algo que ainda não existe. Aqui, o back-end real da AllBooks ainda não existe, então o **json-server** faz o papel dele: ele lê um arquivo JSON (`src/data/database.json`) e expõe cada chave de primeiro nível como uma rota REST completa (GET, POST, PUT, DELETE) automaticamente.

O `database.json` deste projeto tem quatro coleções:

| Coleção | Conteúdo | Rota gerada |
|---|---|---|
| `livros` | 10 livros (título, slug, ISBN, autor, opções de compra…) | `/livros` |
| `autores` | 10 autores | `/autores` |
| `categorias` | 6 categorias | `/categorias` |
| `pedidos` | 2 pedidos | `/pedidos` (protegida — tema 04) |

Por cima disso, o projeto adiciona o que o json-server não faz sozinho: **registro e login de usuários com token JWT** (tema 03). É por isso que existem dois jeitos de subir o servidor, nos scripts do `package.json`:

```json
"scripts": {
  "start": "json-server --watch ./src/data/database.json",
  "start-auth": "node src/server.js",
  "test": "jest --passWithNoTests --silent --noStackTrace --runInBand"
}
```

- `npm start` — sobe **só** o json-server puro, sem autenticação (porta padrão 3000).
- `npm run start-auth` — sobe o `src/server.js`, que junta json-server + rotas públicas + middleware de autenticação na **porta 8000**. É o modo usado nas anotações originais e neste guia.
- `npm test` — roda os testes com Jest (tema 04).

As dependências (`package.json`): `json-server`, `jsonwebtoken` (cria/verifica o JWT), `body-parser` (lê o corpo JSON das requisições) e `jest` (testes).

### Passo a passo

#### Passo 1 — Instalar as dependências

```bash
cd DevOps/GitHub/allbooks-aula-01
npm install
```

Isso lê o `package.json` e baixa tudo para a pasta `node_modules/` (que está no `.gitignore` — dependência instalada não se versiona; o que se versiona é a receita, `package.json` + `package-lock.json`).

#### Passo 2 — Subir o servidor com autenticação

```bash
npm run start-auth
```

**Resultado esperado:** o terminal mostra a mensagem definida no `src/server.js`:

```text
API disponível em http://localhost:8000
```

Deixe esse terminal aberto — fechar o terminal ou apertar `Ctrl + C` derruba a API. Use **outro terminal** (ou o navegador/Postman/Insomnia) para fazer as requisições dos próximos passos.

#### Passo 3 — Confirmar que a API responde

Em outro terminal:

```bash
curl http://localhost:8000/livros
curl http://localhost:8000/categorias
curl http://localhost:8000/public/lancamentos
```

**Resultado esperado:** JSON com a lista de livros, a lista de categorias e os lançamentos, respectivamente — sem pedir token, porque essas rotas são públicas (tema 04 explica o porquê).

### Código — como o servidor é montado (`src/server.js`)

```js
const bodyParser = require('body-parser')
const jsonServer = require('json-server')
const server = jsonServer.create()
const router = jsonServer.router('./src/data/database.json')
const publicRoutes = require('./routes/publicRoutes')
const authenticationMiddleware = require('./middleware/authenticationMiddleware')

server.use(bodyParser.urlencoded({ extended: true }))
server.use(bodyParser.json())
server.use(jsonServer.defaults());

server.use('/public', publicRoutes) // rotas públicas: registrar, login etc.

server.use(/^(?!\/(public|livros|autores|categorias)).*$/, authenticationMiddleware);

server.use(router) // rotas geradas do database.json

server.listen(8000, () => {
  console.log("API disponível em http://localhost:8000")
})
```

Leitura guiada:

1. `jsonServer.router('./src/data/database.json')` cria as rotas REST a partir do arquivo de dados.
2. `bodyParser.json()` permite ler o corpo das requisições POST como JSON (`req.body`).
3. `server.use('/public', publicRoutes)` pendura as rotas de registro/login/lançamentos sob o prefixo `/public`.
4. A linha do `authenticationMiddleware` é o "porteiro": toda rota que **não** começa com `/public`, `/livros`, `/autores` ou `/categorias` passa pela conferência de token antes de chegar ao router. (Detalhes no tema 04.)
5. `server.listen(8000)` — a API inteira, pública e protegida, fica na mesma porta 8000.

### Resultado esperado

- `npm install` termina sem erro e cria `node_modules/`.
- `npm run start-auth` imprime `API disponível em http://localhost:8000`.
- `curl http://localhost:8000/livros` devolve a lista de livros em JSON.

### Erros comuns

- **`EADDRINUSE: address already in use :::8000`** → já há algo usando a porta 8000 (provavelmente o próprio servidor aberto em outro terminal). Feche o outro ou pare com `Ctrl + C`.
- **`Cannot find module 'json-server'`** → faltou o `npm install`, ou você está na pasta errada. Rode os comandos de dentro de `allbooks-aula-01/`.
- **Servidor cai ao subir com erro de arquivo não encontrado (`ENOENT`)** → confira os caminhos em `src/config/database.js`: ele lê `src/data/usuarios.json` e um arquivo de teste. No estado atual da pasta, o arquivo de teste está em `src/teste.json`, mas o código procura em `src/data/teste.json` — divergência observada no código que pode derrubar a subida até ser corrigida (mover o arquivo ou ajustar o caminho).
- **Requisição POST chegando com `req.body` vazio** → faltou o header `Content-Type: application/json` no cliente (curl, Postman etc.). Sem ele, o `body-parser` não interpreta o corpo.

### Checklist

- [ ] `npm install` rodou dentro de `allbooks-aula-01/`.
- [ ] `npm run start-auth` subiu e imprimiu a mensagem da porta 8000.
- [ ] `curl http://localhost:8000/livros` devolveu JSON.
- [ ] Sei a diferença entre `npm start` (sem auth, porta 3000) e `npm run start-auth` (com auth, porta 8000).

---

## Tema 03 · Registro, login e JWT

### Objetivo

Registrar um usuário, fazer login, receber o token JWT e usá-lo para autenticar as próximas requisições — entendendo o que acontece em cada etapa do código.

### Antes de começar

- API rodando com `npm run start-auth` (tema 02).
- Um cliente HTTP: `curl` no terminal, Postman ou Insomnia.

### Conceito central: o que é JWT e por que ele existe

HTTP não tem memória: cada requisição chega "sem saber" quem você é. O **JWT (JSON Web Token)** resolve isso como uma pulseira de evento: no login, o servidor entrega um token assinado; nas próximas requisições, você apresenta o token e o servidor confere a assinatura sem precisar guardar sessão.

Um JWT tem três partes separadas por ponto — `header.payload.assinatura` — codificadas em Base64. A assinatura é gerada com uma **chave secreta** que só o servidor conhece: se alguém alterar o payload, a assinatura não bate mais e o token é rejeitado.

Neste projeto, quem cuida disso é o `src/services/authService.js`, usando a biblioteca `jsonwebtoken`:

```js
const jwt = require('jsonwebtoken');

const SECRET_KEY = '<chave-secreta-do-servidor>'; // valor real omitido de propósito

function createToken(payload, expiresIn = '12h') {
    return jwt.sign(payload, SECRET_KEY, { expiresIn });
}

function verifyToken(token) {
    return jwt.verify(token, SECRET_KEY, (err, decode) => (decode !== undefined ? decode : err));
}

module.exports = { createToken, verifyToken };
```

- `createToken(payload)` assina um token com os dados do usuário e validade padrão de **12 horas**.
- `verifyToken(token)` confere assinatura e validade; devolve os dados decodificados ou o erro.

> ⚠️ **Segurança (vale para qualquer projeto real):** a chave secreta está escrita direto no código-fonte. Em produção isso nunca se faz — a chave vai para variável de ambiente e fica fora do repositório, porque quem tem a chave consegue forjar tokens válidos. Aqui é um mock de estudo, mas o hábito certo é esse.

### Passo a passo

#### Passo 1 — Registrar um usuário

Requisição `POST` para `/public/registrar` com os dados do usuário. Exemplo fictício:

```bash
curl -X POST http://localhost:8000/public/registrar \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Maria Exemplo",
    "email": "maria.exemplo@email.com",
    "senha": "senha-exemplo",
    "endereco": "Rua Exemplo, 100",
    "complemento": "Centro",
    "cep": "00000-000"
  }'
```

**Resultado esperado:** resposta `200` com um token:

```json
{ "access_token": "<ACCESS_TOKEN>" }
```

O que o código faz por trás (`src/routes/publicRoutes.js`):

1. Recebe `email, senha, nome, endereco, complemento, cep` do corpo da requisição.
2. Chama `emailExiste(email)` (de `src/services/userService.js`): se o e-mail já estiver cadastrado, responde **401** com `"E-mail já foi utilizado!"`. **O e-mail é campo único — usuários com e-mails duplicados não serão persistidos.**
3. Se estiver livre, lê `src/data/usuarios.json`, adiciona o novo usuário com `id` seguinte ao último e grava o arquivo de volta.
4. Devolve um `access_token` já válido — ou seja, registrar já deixa o usuário "logado".

> Observação de estudo: a senha é gravada no JSON do jeito que chegou, sem hash. Num sistema real, senha nunca é guardada em texto puro — usa-se hash com salt (bcrypt, argon2). Mock de estudo não é modelo de produção.

#### Passo 2 — Fazer login

```bash
curl -X POST http://localhost:8000/public/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "maria.exemplo@email.com",
    "senha": "senha-exemplo"
  }'
```

**Resultado esperado:** resposta `200` com token e os dados do usuário (sem a senha — o código faz `delete user.senha` antes de responder):

```json
{
   "access_token": "<ACCESS_TOKEN>",
   "user": { "id": 1, "nome": "Maria Exemplo", "email": "maria.exemplo@email.com" }
}
```

Se e-mail ou senha não conferirem, `usuarioExiste(email, senha)` retorna falso e a API responde **401** com `"E-mail ou senha incorretos!"` — repare que a mensagem não diz qual dos dois errou, o que é a prática correta (não entrega pista para quem está tentando invadir).

Detalhe do código que vale notar: em `usuarioExiste`, a comparação de senha usa `Number(user.senha) === Number(senha)`, ou seja, compara como número. Funciona para senhas só de dígitos, mas é uma simplificação do mock — senha com letras viraria `NaN` dos dois lados. Não copie esse padrão para projeto real.

#### Passo 3 — Autenticar as próximas requisições

Guarde o `access_token` recebido e envie no header `Authorization`, com o prefixo `Bearer`:

```text
Authorization: Bearer <ACCESS_TOKEN>
```

Exemplo chamando uma rota protegida (tema 04):

```bash
curl http://localhost:8000/pedidos \
  -H "Authorization: Bearer <ACCESS_TOKEN>"
```

**Resultado esperado:** a lista de pedidos em JSON. Sem o header, ou com token inválido/expirado, a resposta é **401**.

### Código — o fluxo completo em resumo

```text
POST /public/registrar  ──► emailExiste? ──sim──► 401 "E-mail já foi utilizado!"
                              │ não
                              ▼
                        grava em usuarios.json ──► 200 { access_token }

POST /public/login      ──► usuarioExiste? ──não──► 401 "E-mail ou senha incorretos!"
                              │ sim
                              ▼
                        200 { access_token, user }   (user sem a senha)

GET /pedidos            ──► header Authorization: Bearer <token>
                              │ middleware verifica a assinatura
                              ▼
                        válido ──► 200 dados   |   inválido ──► 401
```

### Resultado esperado

- Registro de e-mail novo devolve `200` + `access_token`; repetir o mesmo e-mail devolve `401`.
- Login correto devolve `200` + token + usuário sem senha; senha errada devolve `401`.
- Requisição protegida com `Authorization: Bearer <token>` funciona; sem token, `401`.

### Erros comuns

- **401 no registro** → e-mail já cadastrado (o campo é único). Use outro e-mail ou faça login.
- **401 no login logo após registrar** → confira se digitou a mesma senha; e lembre da comparação numérica do mock (senhas com letras podem não conferir).
- **401 em rota protegida mesmo com token** → faltou o prefixo `Bearer ` antes do token, o token foi copiado incompleto, ou passaram as 12 horas de validade — faça login de novo para gerar outro.
- **Token colado com aspas ou espaços** → o header deve ser exatamente `Authorization: Bearer <token>`, sem aspas em volta do token.

### Checklist

- [ ] Registrei um usuário novo e recebi `access_token`.
- [ ] Tentei registrar o mesmo e-mail de novo e recebi 401.
- [ ] Fiz login e recebi token + dados do usuário sem a senha.
- [ ] Chamei uma rota protegida com o header `Authorization: Bearer ...`.
- [ ] Sei explicar o que são as três partes do JWT e para que serve a chave secreta.

---

## Tema 04 · Rotas públicas × protegidas e testes

### Objetivo

Saber quais rotas da AllBooks exigem token e quais não exigem, entender como o middleware decide isso, e rodar os testes automatizados do projeto.

### Antes de começar

- API rodando (tema 02) e um token válido em mãos (tema 03) para comparar os comportamentos.

### Conceito central: middleware como porteiro

**Middleware** é uma função que roda **no meio do caminho** da requisição, antes de ela chegar à rota final. Ele pode deixar passar (`next()`) ou barrar com um erro. O porteiro desta API é o `src/middleware/authenticationMiddleware.js`:

```js
const { verifyToken } = require('../services/authService');

function authenticationMiddleware(req, res, next) {
    if (req.headers.authorization === undefined || req.headers.authorization.split(' ')[0] !== 'Bearer') {
        const status = 401;
        const message = 'Token inválido';
        res.status(status).json({ status, message });
        return;
    }

    try {
        const verifyTokenResult = verifyToken(req.headers.authorization.split(' ')[1]);

        if (verifyTokenResult instanceof Error) {
            const status = 401;
            const message = 'Token de autenticação não encontrado';
            res.status(status).json({ status, message });
            return;
        }
        next(); // token válido: pode passar
    } catch (err) {
        const status = 401;
        const message = 'Token revogado';
        res.status(status).json({ status, message });
    }
}
```

Leitura guiada:

1. Sem header `Authorization`, ou sem o prefixo `Bearer` → **401 "Token inválido"**.
2. Com token, ele separa o que vem depois do `Bearer` e chama `verifyToken` para conferir assinatura e validade.
3. Token válido → `next()`, a requisição segue para a rota. Inválido/expirado → **401**.

E quem decide **quais** rotas passam pelo porteiro é aquela linha com expressão regular no `src/server.js`:

```js
server.use(/^(?!\/(public|livros|autores|categorias)).*$/, authenticationMiddleware);
```

Traduzindo: aplique o middleware em toda rota que **não** comece com `/public`, `/livros`, `/autores` ou `/categorias`. O `?!` é a negação ("não seguido de") dentro da regex.

### Mapa de rotas da API

**Públicas (sem token):**

| Rota | Método | O que devolve |
|---|---|---|
| `/public/registrar` | POST | Cria usuário e devolve `access_token` |
| `/public/login` | POST | Devolve `access_token` + dados do usuário |
| `/public/lancamentos` | GET | Lista fixa de livros em lançamento (definida no código) |
| `/public/mais-vendidos` | GET | Lista fixa dos mais vendidos (definida no código) |
| `/livros`, `/livros/:id` | GET | Livros do `database.json` |
| `/autores`, `/autores/:id` | GET | Autores do `database.json` |
| `/categorias`, `/categorias/:id` | GET | Categorias do `database.json` |

**Protegidas (exigem `Authorization: Bearer <token>`):**

| Rota | Método | O que devolve |
|---|---|---|
| `/pedidos`, `/pedidos/:id` | GET | Pedidos do `database.json` |
| Qualquer outra rota do json-server | GET/POST/PUT/DELETE | Conforme a coleção |

Faz sentido de negócio: vitrine da loja (livros, autores, categorias, lançamentos) é pública para qualquer visitante; pedido é dado do cliente, então exige login.

> **Sobre o front-end:** ele não aparece nos cursos de Docker nem de GitHub. A AllBooks entra no curso de GitHub (aula 2) como a aplicação onde são adicionados testes, seguindo nas aulas de branch/testes — o consumo das rotas pelo front não está neste código nem nesses cursos.

### Passo a passo — testar o porteiro

Com a API rodando:

```bash
# 1. Rota pública, sem token: deve funcionar
curl http://localhost:8000/livros

# 2. Rota protegida, sem token: deve dar 401
curl http://localhost:8000/pedidos

# 3. Rota protegida, com token válido: deve funcionar
curl http://localhost:8000/pedidos \
  -H "Authorization: Bearer <ACCESS_TOKEN>"
```

**Resultado esperado:** (1) lista de livros; (2) `401` com `"Token inválido"`; (3) lista de pedidos. Se os três se comportarem assim, o fluxo inteiro — registro, login, token, middleware — está funcionando.

### Testes automatizados (Jest)

O projeto tem testes em `src/test/userService.spec.js` cobrindo as duas funções de `src/services/userService.js`:

- `emailExiste` — e-mail inválido, inexistente e vazio retornam `false`; e-mail válido retorna `true`.
- `usuarioExiste` — combinações de e-mail/senha inexistentes ou inválidos retornam `false`; par válido retorna `true`.

Os testes usam um banco de dados de teste separado (`testeDB`, lido por `src/config/database.js`), passado como parâmetro para as funções — é por isso que `emailExiste(email, database = userDB)` aceita o banco como argumento: em produção usa o real, no teste usa o falso. Esse é o padrão de **injeção de dependência** aparecendo de forma simples.

Para rodar:

```bash
npm test            # silencioso, um arquivo por vez
npm run test:verbose  # mostrando detalhes
```

**Resultado esperado:** Jest lista os testes de `userService.spec.js` como aprovados (`PASS`). Se der erro de arquivo não encontrado ao carregar `src/config/database.js`, é a divergência de caminho do arquivo de teste mencionada no tema 02 — o código procura `src/data/teste.json` e o arquivo está em `src/teste.json`.

### Resultado esperado

- Você sabe listar as rotas públicas e as protegidas e explicar a regra da regex no `server.js`.
- Os três testes com `curl` (pública sem token, protegida sem token, protegida com token) se comportam como descrito.
- `npm test` roda a suíte do `userService`.

### Erros comuns

- **401 em `/livros`** → você provavelmente subiu com `npm start` em outra porta ou está chamando a porta errada. Com `start-auth`, tudo é na 8000 e `/livros` é pública.
- **401 "Token inválido" mesmo enviando token** → header sem o prefixo `Bearer` ou com o nome errado (`Authorization`, com z).
- **Testes falhando ao carregar o banco de teste** → divergência de caminho do `teste.json` descrita acima.
- **Alterar `database.json` com o servidor rodando** → o json-server relê o arquivo; se o JSON ficar inválido (vírgula sobrando etc.), as rotas quebram. Valide o JSON ao editar na mão.

### Checklist

- [ ] Testei rota pública sem token, protegida sem token (401) e protegida com token (200).
- [ ] Sei explicar o papel do middleware e da regex que escolhe as rotas protegidas.
- [ ] Rodei `npm test` e vi o resultado da suíte.
- [ ] Sei por que as funções de `userService` recebem o banco como parâmetro.

---

## O que esta pasta ainda não cobre

Para não confundir "anotado" com "curso inteiro": o material presente é um Dockerfile mínimo e a aula 01 do AllBooks. Ficou de fora, por não estar no código:

- **Docker além do primeiro container:** comandos/ciclo de vida, Dockerfile, volumes/persistência e redes/comunicação (aulas 2–5); Compose e Hub não são desse curso.
- **GitHub:** branches (criar, merge, GitFlow/Trunk Based, tags), conflitos, issues, pull requests e templates, integração contínua com proteção de branch e Dependabot. Comandos da aula de branch: `git branch`, `git checkout -b testes`, `git status`, `git add .`, `git commit -m "Adiciona testes"`, `git push origin testes` e `npm test`.

- **AllBooks:** nos cursos de Docker/GitHub ela é a aplicação dos testes (a partir da aula 2 do GitHub); front-end, carrinho e finalização de pedido não estão nesses cursos.
- **Divergência do `teste.json`:** vem da instrução ambígua do próprio curso — colar a pasta `test` dentro de `src` e o `teste.json` na pasta `data`, sem enunciar um caminho completo único. Por isso o caminho local pode divergir do que o código procura (`src/data/teste.json`).

## Glossário rápido

| Termo | Significado |
|---|---|
| **Imagem (Docker)** | Pacote imutável com sistema, runtime, código e comando de partida. |
| **Container** | Instância em execução de uma imagem; vive enquanto o processo principal vive. |
| **Dockerfile** | Receita em texto para construir uma imagem, uma instrução por camada. |
| **Tag** | Rótulo de versão de uma imagem (ex.: `python:3.12-alpine`, `hello-python`). |
| **Contexto de build** | Pasta enviada ao Docker no `build` (o `.`), de onde o `COPY` tira arquivos. |
| **ENTRYPOINT × CMD** | Comando fixo do container × argumento padrão substituível no `docker run`. |
| **API REST** | Interface HTTP em que recursos (livros, pedidos) são acessados por rotas e verbos (GET, POST…). |
| **Mock** | Imitação funcional de algo que ainda não existe, para desenvolver/testar contra ela. |
| **json-server** | Biblioteca que transforma um arquivo JSON em rotas REST automaticamente. |
| **JWT** | Token assinado (`header.payload.assinatura`) que prova a identidade sem guardar sessão no servidor. |
| **Bearer token** | Forma de enviar o token: header `Authorization: Bearer <token>`. |
| **Middleware** | Função que intercepta a requisição antes da rota; pode barrar (401) ou deixar passar (`next()`). |
| **401** | Código HTTP de "não autorizado": falta autenticação ou ela é inválida. |
| **Chave secreta** | Segredo do servidor usado para assinar o JWT; em produção vai em variável de ambiente, nunca no código. |
| **Hash de senha** | Transformação irreversível da senha para armazenamento seguro (ausente neste mock — de propósito, é estudo). |
| **Injeção de dependência** | Passar o que a função precisa (ex.: o banco) como parâmetro, facilitando teste com dados falsos. |

## Modelo para as próximas aulas

```markdown
## Tema XX · Nome do tema

### Objetivo
O que você vai conseguir fazer ao final.

### Antes de começar
Pré-requisitos e como conferir que estão prontos.

### Passo a passo
Ações na ordem, com código copiável e resultado esperado em cada passo.

### Resultado esperado
Como confirmar que deu certo.

### Erros comuns
Sintoma → causa provável → correção.

### Checklist
- [ ] Executei, não só assisti.
```
