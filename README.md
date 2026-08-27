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

Para derrubar o ambiente:

```bash
docker compose down
```

> **Atenção:** as flags são geradas automaticamente quando o container sobe, e são únicas para a sua execução — elas não são as mesmas que aparecem em capturas de tela ou anotações de outros colegas. Evite derrubar o container (`docker compose down`) no meio do exercício: reiniciar gera flags novas. Não é necessário nenhum arquivo de configuração antes do `docker compose up --build`.

