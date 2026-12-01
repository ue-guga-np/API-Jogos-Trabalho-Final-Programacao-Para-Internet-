# Trabalho Final de Programação Para Internet

## Sobre
Objetivo do projeto: Aprender como funciona uma API, o tipo de resposta que ela geralmente retorna (JSON), como criar uma API e como utilizar essa API.

Tema: Jogos. Cria uma API sobre informações de jogos, montando um gerenciador de jogos já jogados e organizando em um só lugar essas conquistas e o status do jogo (zerado e platinado).

Stack utilizada: 
- Python 3.15.2
- Django 6.1.3
- Django Jazzmin 3.0.5
---

## Como executar o projeto
Baixe o repositório, entre na pasta raiz dele, crie e entre em um ambiente virtual Python:

``` bash
python -m venv .venv

# Windows
.\.venv\bin\activate

# Linux/MacOs
source .venv/bin/activate
```

Instale as bibliotecas com o arquivo 'requirements.txt':

``` bash
pip -r install requirements.txt
```

Crie as tabelas dos dados, uma conta Super User e rode o servidor:

``` bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Rotas
| Método | URL | Descrição | Respostas |
|--------|-------------------|----------------------|---------------|
| GET | /api/jogos/ | Lista os filmes | 200 |
| POST | /api/jogos/ | Cadastra um filme | 201, 400 |
| GET | /api/jogos/(id)/ | Busca um filme | 200, 404 |
| PUT | /api/jogos/(id)/ | Altera um filme | 200, 400, 404 |
| DELETE | /api/jogos/(id)/ | Exclui um filme | 204, 404 |

## Registros de teste
Para fins de verificação dos testes feitos ao criar o projeto, o arquivo do banco de dados `db.sqlite3` está disponível no repositório.

## Comandos para testar no console
Acesse `http://127.0.0.1:8000/api/jogos/` (GET), aperte a tecla `F12` e selecione `Console` para poder testar os seguintes scripts (aperte `F5` para verificar o resultado a cada execução):

POST:
``` javascript
const resposta = await fetch("/api/jogos/", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
        "nome": "Grand Theft Auto 67",
        "desenvolvedora": "Rockstar",
        "ano": 2067,
        "preco_pago": 670,
        "porcentagem_completo": 0,
        "conquistas_total": 67,
        "conquistas_realizadas": 0,
        "zerado": false,
        "platinado": false
    })
});
console.log(resposta.status, await resposta.json());
```

PUT:
``` javascript
await fetch("/api/jogos/5/", {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ zerado: true })
});
```

DELETE:
``` javascript
await fetch("/api/jogos/5/", { method: "DELETE"});
```