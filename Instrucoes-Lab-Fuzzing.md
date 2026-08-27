# Lab: Web Fuzzing — Instruções de Acesso

## Repositório

```
https://github.com/Exxxecutioner/lab-web-fuzzing
```

## Objetivo

Encontrar **5 flags** escondidas na aplicação, cada uma exercitando uma técnica diferente de reconhecimento web:

1. Directory fuzzing
2. Hidden files
3. Parameter fuzzing
4. Vhost fuzzing
5. Falso positivo / calibração de filtros

Cada flag segue o formato `flag{...}`.

## Pré-requisitos

- Docker e Docker Compose instalados
- Uma ferramenta de fuzzing: `ffuf`, `gobuster`, `wfuzz` ou similar
- Wordlists (recomendado: [SecLists](https://github.com/danielmiessler/SecLists))
- Opcional: Burp Suite para interceptar e analisar requisições

## Como subir o ambiente

```bash
git clone https://github.com/Exxxecutioner/lab-web-fuzzing.git
cd lab-web-fuzzing
docker compose up --build
```

A aplicação estará disponível em:

```
http://localhost:8081
```

> **Atenção:** a porta é `8081`, não `8080` — o Burp Suite usa `8080` como proxy padrão, então evitamos conflito.

Para derrubar o ambiente ao final:

```bash
docker compose down
```

> **Atenção:** as flags são geradas automaticamente quando o container sobe, e são únicas para a sua execução — elas não são as mesmas que aparecem em capturas de tela ou anotações de outros colegas. Evite derrubar o container (`docker compose down`) no meio do exercício: reiniciar gera flags novas.

## Roteiro sugerido

Os cenários são independentes entre si, mas recomendamos seguir esta ordem:

1. Fuzzing de diretórios na raiz da aplicação
2. Fuzzing de arquivos/extensões comuns deixadas por erro de deploy
3. Fuzzing de parâmetros GET em rotas já conhecidas
4. Fuzzing do header `Host` (vhost)
5. Atenção a respostas "boas demais para ser verdade" — calibre seus filtros de tamanho/palavras antes de descartar caminhos como falso positivo

## Registro do aprendizado

Este lab não tem entrega — o objetivo é você praticar e consolidar as técnicas de fuzzing.

Recomendamos documentar seu processo em uma ferramenta de anotações (Notion, Obsidian, Joplin, etc.), registrando por cenário:

- Ferramenta e comando utilizado (ex: `ffuf`, `gobuster`, `wfuzz`)
- Wordlist escolhida e por quê
- Filtros aplicados (tamanho de resposta, código HTTP, palavras) e o motivo
- A flag encontrada
- O que você erraria ou faria diferente numa próxima vez

Essas anotações viram uma base de consulta pessoal para revisar antes de CTFs, provas de certificação (ex: eJPT, OSCP) ou engajamentos reais de pentest.

Bom fuzzing!
