# Banco relacional: PostgreSQL e API

A parte que roda do trabalho do grupo em Fundamentos de Software e Arquitetura (repositório
[`Trabalho-Pratico-Integracao-de-Sistemas`](https://github.com/HenriqueSantiagoUSP/Trabalho-Pratico-Integracao-de-Sistemas)),
copiada do commit `ab4fcf2` (2026-12-07). Lá ficam o desenvolvimento, os testes (pytest e Postman), a documentação
e o relatório daquela disciplina. Aqui fica só o que a central usa.

| Aqui | De onde veio | Quem usa |
|---|---|---|
| `api/` | `api/`, sem os testes | serviço `api` do [`docker-compose.yml`](../docker-compose.yml) |
| `sql/api_postgres.sql` | `sql/` | serviço `postgres`, que cria as tabelas na primeira subida; MER do relatório do Q2 |
| `sql/controlador_sqlite.sql` | `sql/` | a fila de cada quarto na ponte; MER do relatório do Q2 |
| `hub/banco_local.py`, `hub/envio.py` | `controlador/hub/` | a ponte ([`../ponte/`](../ponte/)): fila em SQLite e envio com o HTTPie |

**O que mudou na cópia** (só na fila de envio; o resto é idêntico ao commit de origem):
- `hub/registros.py` é novo: as classes `Leitura` e `Alerta`, iguais às de lá. Lá elas ficavam no simulador do
  controlador (`controlador/hub/simulacao.py`), que usa o Faker e não veio;
- `hub/banco_local.py` importa as duas classes de `registros` (uma linha);
- `hub/__init__.py` tem outra descrição.

Os comentários do código citam documentos de lá (`docs/api.md`, `docs/arquitetura.md`, `controlador/...`): eles
estão no repositório de Fundamentos.

**Para atualizar** depois de uma mudança lá:
1. copie de novo os mesmos arquivos, a partir de um clone do repositório de Fundamentos:
   `git -C <clone> archive <commit> api/Dockerfile api/requirements.txt api/.dockerignore api/servidor sql controlador/hub/banco_local.py controlador/hub/envio.py`
   (a saída é um `tar`);
2. refaça as mudanças da fila listadas acima e troque o commit no topo deste arquivo;
3. rode `docker compose up -d --build api ponte`;
4. se o esquema mudou: ele só vale num banco novo, porque o PostgreSQL só roda o DDL na criação do volume
   `postgres-data`. Gere de novo os MER do relatório (`relatorios/Semestre 2/Projeto 3/Final/relatorio/gerar_mer.py`).

## A API em resumo

O contrato completo é o `docs/api.md` do repositório de Fundamentos. No Compose, a API fica em `http://api:5000`
para os outros serviços e em `http://127.0.0.1:5001` na máquina.

- **JSON** em UTF-8, com os campos em português e os nomes das colunas de `sql/api_postgres.sql`. Instantes em ISO
  8601 com fuso; na saída, sempre em UTC.
- **Erros** no corpo `{"erro": "..."}`:
  - 400: dado inválido;
  - 401: sem chave, ou chave errada;
  - 403: o papel da chave não permite a operação;
  - 404: o recurso da URL não existe;
  - 409: conflito (valor duplicado, registro em uso, quarto cheio, alerta já encerrado);
  - 413: corpo maior que 64 KiB.
- **Chave** no cabeçalho `X-API-Key`, com um papel por chave:

  | Papel | Variável no `.env` | Pode | Quem usa na central |
  |---|---|---|---|
  | administração | `API_KEY` | tudo | o `banco-cadastro`; o cuidador, para encerrar alertas |
  | controlador | `API_KEY_CONTROLADOR` | só `POST /leituras` e `POST /alertas` | a ponte |
  | consulta | `API_KEY_CONSULTA` | só `GET` | quem só acompanha |

| Rota | Para quê |
|---|---|
| `POST /leituras`, `POST /alertas` | ingestão, idempotente: um reenvio dá 200 e não duplica; o encerramento atualiza o mesmo alerta |
| `GET /alertas`, `GET /leituras` | consulta, com filtros (`estado`, `id_quarto`, `tipo`, `desde`, `limite`) |
| `POST /alertas/<id>/resolucao` | um cuidador da mesma ILPI encerra o alerta (`id_cuidador`) |
| `GET /relatorios/alertas-ativos`, `/atendimentos`, `/temperatura` | alertas em aberto; atendimentos e tempo médio por cuidador; temperatura por quarto |
| `/ilpis`, `/quartos`, `/sensores`, `/idosos`, `/cuidadores`, `/pulseiras` | cadastro (`GET`, `POST`, `PUT`, `DELETE`) |
| `POST /idosos/<id>/transferencia` | troca de quarto, mantendo o histórico |
| `GET /saude` | a API está no ar e fala com o banco (sem chave) |

Exemplos com o HTTPie estão no [`README.md`](../README.md) da central, seção 8.
