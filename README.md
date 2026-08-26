# Lab: Web Fuzzing — Diretórios, Arquivos Ocultos e Parâmetros

Laboratório prático de reconhecimento web, focado em técnicas de **fuzzing** com ferramentas como `ffuf`, `gobuster` e `wfuzz`.

## Objetivo

Encontrar **5 flags** escondidas na aplicação, cada uma exercitando uma técnica diferente de fuzzing:

1. Directory fuzzing
2. Hidden files
3. Parameter fuzzing
4. Vhost fuzzing
5. Calibração de filtros contra falsos positivos

Cada flag segue o formato `flag{...}`.

## Pré-requisitos

- Docker
- Docker Compose
- Ferramentas de fuzzing de sua preferência: `ffuf`, `gobuster`, `wfuzz`, `feroxbuster`, etc.
- Wordlists (ex: [SecLists](https://github.com/danielmiessler/SecLists))

## Setup

Clone o repositório e suba o container:

```bash
git clone <url-do-repositorio>
cd lab-web-fuzzing
docker compose up --build
```

A aplicação ficará disponível em:

```
http://localhost:8081
```

> **Atenção:** a porta usada é `8081`, não `8080` (que normalmente é a porta padrão do proxy do Burp Suite).

Para derrubar o ambiente:

```bash
docker compose down
```

## Como usar

Configure seu proxy de interceptação (Burp Suite, por exemplo) apontando o navegador para `http://localhost:8081`, e utilize suas ferramentas de fuzzing contra esse alvo.

Não há dicas de solução neste README — a descoberta faz parte do exercício. Bom fuzzing!
