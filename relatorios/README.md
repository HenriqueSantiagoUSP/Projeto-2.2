# Relatórios e enunciados

Enunciados e entregas de cada projeto da disciplina, organizados por semestre. Para cada projeto: o que o
enunciado pediu, o que foi entregue e o que dessa entrega ainda vale. O que mudou entre as entregas está em
[`docs/decisoes.md`](../docs/decisoes.md).

Para acrescentar uma entrega, coloque os PDFs na pasta do projeto e atualize a seção correspondente.

| Semestre | Disciplina | Docentes |
|---|---|---|
| 1 | 0323220 — Projeto Integrativo 2 | Marco Isaías Alayo Chávez, Wesley Beccaro |
| 2 | 0323221 — Projeto Integrativo 3 | — |

## Semestre 1

### Projeto 1 — tema, requisitos e ambiente (entrega final 25/03/2026)

[Enunciado](<Semestre 1/Projeto 1/EnunciadoProjeto 1.pdf>)

| Quesito | Pedido | Prazo |
|---|---|---|
| Q1 | tema: problema, tipo de rede e topologia, sensores e atuadores, cenário | 11/03 |
| Q2 | instituição externa contatada e sua demanda | 11/03 |
| Q3 | requisitos do projeto | 18/03 |
| Q4 | ambientes computacionais: hardware, IDE, RTOS, simulação, backend | 18/03 |
| Q5 | entregáveis e demonstração do fim do semestre | 25/03 |
| Q6 | como os desempenhos do protótipo serão avaliados | 25/03 |

**Entregas:** [`Entrega Quesitos 1 e 2.pdf`](<Semestre 1/Projeto 1/Entrega Quesitos 1 e 2.pdf>) (11/03),
[`Entrega Quesitos 3 e 4.pdf`](<Semestre 1/Projeto 1/Entrega Quesitos 3 e 4.pdf>) (18/03),
[`Entrega Quesitos 5 e 6.pdf`](<Semestre 1/Projeto 1/Entrega Quesitos 5 e 6.pdf>) (25/03).
[`Projeto1.pdf`](<Semestre 1/Projeto 1/Projeto1.pdf>) tem o mesmo texto da entrega dos quesitos 5 e 6; só o
título muda.

- **Ainda vale:**
  - o cenário (ILPI Butantã, residentes grau I e II, turno noturno);
  - a base dos requisitos, revista em [`docs/requisitos.md`](../docs/requisitos.md);
  - as regras de porta (15/40 min, 22h–06h) e os cenários de demonstração;
  - Telegram para o cuidador;
  - InfluxDB + Grafana.
- **Superado:** Modbus RTU/RS-485, ESP32 DevKit V1, firmware em C++, um nó por sensor, pulseira em Wi-Fi
  alimentada por USB, tópicos `asilo/quarto01/…`, queda = 2,5 g por 100 ms, Node-RED.

### Projeto 2 — sensores, caracterização, condicionamento e aquisição (entrega 20/05; relatório 25/05/2026)

[Enunciado](<Semestre 1/Projeto 2/EnunciadoProjeto 2.pdf>) · Entrega: [`Projeto 2.pdf`](<Semestre 1/Projeto 2/Projeto 2.pdf>)

| Quesito | Pedido | Prazo |
|---|---|---|
| Q1 | sensores e atuadores: faixa, precisão, interface, consumo, compatibilidade | 08/04 |
| Q2 | caracterização elétrica e funcional dos sensores (datasheet + experimento) | 15/04 e 22/04 |
| Q3 | circuito de condicionamento: projeto, simulação SPICE e protótipo | 29/04 e 06/05 |
| Q4 | aquisição pelo sistema embarcado: firmware, taxa de amostragem, armazenamento/transmissão | 13/05 e 20/05 |

- **Ainda vale:**
  - calibração do LM35DZ: sensor α = 9,2246 mV/°C, β = 27,1227 mV; cadeia condicionada
    `T = (V_mV − 144,739) / 51,3335`;
  - LM358 não inversor com G = 5,5 (ganho medido: 5,56);
  - MPU-6050 em ±8 g e 200 Hz;
  - os 18 ensaios em 5 cenários (métricas da Tabela 14);
  - o LED de status como atuador.
- **Superado:** 5 nós em RS-485; pinos da DevKit (PIR 4, reed 5, I²C 8/9, LM35 no GPIO1); temporização do
  MPU com `vTaskDelay`.

### Projeto 3 — firmware em RTOS, CAN, interface, PCB e relatório final (entrega 01/07/2026)

[Enunciado](<Semestre 1/Projeto 3/EnunciadoProjeto 3.pdf>)

| Quesito | Pedido | Prazo |
|---|---|---|
| Q1 | aquisição com RTOS, curva de transferência, testes pela serial | 12/06 |
| Q2 | rede cabeada CAN: programação e testes no barramento | 19/06 |
| Q3 | interface de apresentação dos dados | — |
| Q4 | integração do sistema em placa | 26/06 |
| Q5 | relatório final e apresentação | 01/07 |

**Entregas:** [`Entrega Q1.pdf`](<Semestre 1/Projeto 3/Entrega Q1.pdf>) (12/06) e
[`Projeto3.pdf`](<Semestre 1/Projeto 3/Projeto3.pdf>), o relatório final do semestre.

- **Ainda vale:** a arquitetura de tasks (ISR mínima → task), a curva do LM35 no firmware, a migração para
  CAN e a PCB *single-layer* feita no Multisim/Ultiboard.
- **Superado:** o mapa de pinos da PCB, que tinha conflitos ([`hardware/README.md`](../hardware/README.md)), e
  o limiar instantâneo como critério final de queda (hoje é provisório).

## Semestre 2

### Projeto 1 — interface aberta, rede CAN e rede sem fio (entrega 28/08/2026)

[Enunciado](<Semestre 2/Projeto 1/EnunciadoProjeto 1.pdf>)

| Quesito | Pedido | Prazo |
|---|---|---|
| Q1 | interfaces abertas para disponibilizar, receber e exibir dados em tempo real; ao menos um protocolo de transporte | 14/08 |
| Q2 | rede CAN com comunicação entre todos os módulos da sala | 21/08 (apresentar em 28/08) |
| Q3 | topologia da rede sem fio, papel de cada nó, modos do ESP32-S3 (Station, SoftAP, AP+STA, ESP-NOW) | 28/08 |

**Entregas:** [`Entrega Q1.pdf`](<Semestre 2/Projeto 1/Entrega Q1.pdf>) (MQTT + Mosquitto) e
[`Entrega Q2 Q3.pdf`](<Semestre 2/Projeto 1/Entrega Q2 Q3.pdf>). Este último era o antigo `Q1_Q3.pdf` e
contém Q1, Q2 e Q3.

- **Ainda vale:**
  - MQTT + Mosquitto como interface aberta;
  - CAN validado com o professor em 28/08;
  - hub + pulseira em duas estrelas (ESP-NOW e Wi-Fi);
  - uso dos dois núcleos.
- **Superado:**
  - hub em AP+STA (agora STA com `WIFI_PS_NONE`);
  - struct ESP-NOW com strings, canal fixo e sem criptografia;
  - regras no Node-RED (agora no hub);
  - a cascata com rede neural (vira o modelo preditivo futuro).

### Projeto 2 — implementação da interface e PCB

**Parcial (18/09/2026)** — [Enunciado](<Semestre 2/Projeto 2/EnunciadoProjeto 2_parcial.pdf>) ·
Entrega: [`Entrega 1.pdf`](<Semestre 2/Projeto 2/Entrega 1.pdf>)

- Q1: implementar a interface de dados proposta no Projeto 1, apresentada em sala. O enunciado permite
  ajustar a proposta nesta etapa.
- O enunciado lista as arquiteturas dos outros grupos: Mosquitto com WebSocket, Telegram, InfluxDB + Grafana,
  ThingsBoard, Node-RED.
- **Ainda vale:** Mosquitto com listeners 1883/9001; a separação origem / transporte / visualização.
- **Superado:** painel e simulador viram ferramentas provisórias. O formato das mensagens (`ts` em uptime,
  presença como evento, broker anônimo) foi substituído pelo de [`docs/protocolo.md`](../docs/protocolo.md).

**PCB (16/10/2026)** — [Enunciado](<Semestre 2/Projeto 2/EnunciadoProjeto 2_PCB.pdf>)

- Q1: PCB com esquema elétrico, layout, visualização 3D, Gerber e furação, ERC/DRC e apresentação. Parte do
  pressuposto de que sensores, condicionamento, CAN e interface sem fio já existem.
- **Entregue.** A placa é a PCB v1, com os arquivos em [`hardware/placas/v1/`](../hardware/placas/v1/README.md)
  e as decisões em [`hardware/`](../hardware/README.md). Ela define o mapa de pinos definitivo.
- A PCB v1 foi fabricada e está em mãos.

### Projeto 3 — modelos, relatório técnico e comunicação sem fio (entregas em novembro de 2026)

[Enunciado](<Semestre 2/Projeto 3/EnunciadoProjeto 3.pdf>)

| Quesito | Pedido | Prazo |
|---|---|---|
| Q1 | desenvolvimento do modelo autorregressivo e/ou dos modelos de classificação; apresentação em sala e relatório | 10/11 |
| Q2 | relatório com sensores, condicionamento de sinais, interface CAN, interface sem fio e a placa desenvolvida (primeira interação de entrega) | 17/11 |
| Q3 | apresentação em sala da comunicação sem fio funcionando com os sensores | 24/11 |

**Q1: entregue e apresentado.**
- Os modelos foram desenvolvidos e comparados no PC, em [`modelo/`](../modelo/README.md), com a SisFall e 18
  ensaios próprios.
- **Relatório em LaTeX:** [`Q1/latex/main.tex`](<Semestre 2/Projeto 3/Q1/latex/main.tex>), com o PDF em
  [`Q1/latex/main.pdf`](<Semestre 2/Projeto 3/Q1/latex/main.pdf>). Segue o modelo de layout dos relatórios do
  grupo: capa, contracapa e pastas `figuras/`, `imagens/` e `tabelas/`.
  - Tabelas e figuras são geradas por `modelo/experimentos/08_relatorio_latex.py`.
  - Compila com `pdflatex main.tex`, duas vezes.
- **Apresentação em LaTeX Beamer** (16:9, 22 slides, ~15 min):
  [`Q1/apresentacao/main.tex`](<Semestre 2/Projeto 3/Q1/apresentacao/main.tex>), com o PDF em
  [`Q1/apresentacao/main.pdf`](<Semestre 2/Projeto 3/Q1/apresentacao/main.pdf>).
  - Conteúdo:
    - objetivo e dados;
    - o pipeline (o filtro aparece só como um bloco dele), o gatilho, a janela e os atributos;
    - visão geral dos métodos e resultados;
    - o Random Forest a fundo: árvore, floresta, votos, importância e por que foi escolhido;
    - a versão que foi para a pulseira.
  - Figuras, tabelas e números (`numeros.tex`) são gerados por `modelo/experimentos/10_figuras_apresentacao.py`,
    em tamanho de slide. As figuras do filtro (`ap_filtro_*.png`) continuam sendo geradas, mas os slides não as
    usam desde 2026-11-13.
  - Compila com `pdflatex main.tex`, duas vezes. A fala, slide a slide, fica em
    [`Q1/roteiro-apresentacao.md`](<Semestre 2/Projeto 3/Q1/roteiro-apresentacao.md>).
- Rascunho do relatório em Markdown: [`Q1/relatorio.md`](<Semestre 2/Projeto 3/Q1/relatorio.md>).
- Guia de estudo para a apresentação: [`Q1/explicacao-modelos.md`](<Semestre 2/Projeto 3/Q1/explicacao-modelos.md>),
  com o funcionamento de cada método testado, os números, por que deu cada resultado e respostas para as
  perguntas prováveis.
- Os números saem de `modelo/resultados/resumo.md` e, para a pulseira, de `modelo/resultados/pulseira.json`.

**Q2: primeira versão do relatório final** (17/11; o professor considera o Q2 o relatório final). O relatório
continuou a ser revisado até a entrega final e, desde 2026-12-08, fica em
[`Final/relatorio/`](<Semestre 2/Projeto 3/Final/relatorio/main.tex>) (abaixo). As versões anteriores, inclusive
a de 17/11, estão no histórico do git, na pasta `Q2/latex`.

**Q3: demonstração em sala, apresentada em 24/11:** a comunicação sem fio com os sensores, sem a PCB (ainda não soldada na época), em duas
DevKits. A pulseira tem só o MPU-6050, e o hub só o PIR. O caminho é pulseira → ESP-NOW → hub → Wi-Fi + MQTT →
central.
- **Roteiro:** [`Q3/roteiro-demonstracao.md`](<Semestre 2/Projeto 3/Q3/roteiro-demonstracao.md>), com a
  preparação, a ordem de ligar, a sequência com o que dizer e os planos B.
- **Perfis de firmware:**
  - `firmware/room/sdkconfig.demo.defaults`: só o PIR;
  - na pulseira, o perfil de demonstração com o MAC do hub, no build `build/dupla`.

**Entrega final: relatório** (dezembro de 2026). LaTeX em
[`Final/relatorio/main.tex`](<Semestre 2/Projeto 3/Final/relatorio/main.tex>), com o PDF em
[`Final/relatorio/main.pdf`](<Semestre 2/Projeto 3/Final/relatorio/main.pdf>). O título é "Projeto 3 — Entrega
final" desde 2026-12-08; antes, "Entrega Q2".
- **Layout:** o mesmo do Q1 (capa, contracapa, `figuras/`, `imagens/`, `tabelas/`). Um arquivo por seção em
  `secoes/` e os diagramas em TikZ e circuitikz em `diagramas/`.
- **Conteúdo** (~96 páginas):
  - a instituição parceira (ILPI Butantã: perfil, residentes, atividades, demanda) e o caráter social do projeto,
    com:
    - a tabela que liga a demanda dela ao sistema;
    - a proteção dos dados (LGPD).

    Entrou em 2026-12-08, a partir das entregas do primeiro semestre. O retorno para a instituição está nas
    conclusões;
  - revisão bibliográfica (desde 2026-12-08):
    - quedas e ILPIs (OMS, RDC 283);
    - detecção de queda;
    - redes de sensores e protocolos, com a comparação MQTT × HTTP × WebSocket × CoAP;
    - condicionamento e tempo real;
  - requisitos e arquitetura, com as topologias comparadas, o papel de cada nó e os ambientes computacionais;
  - sensores, com os critérios de seleção, a tabela de parâmetros elétricos e funcionais e a caracterização do
    LM35 e do MPU-6050;
  - condicionamento do LM35 (circuito, simulação, validação, filtro RC) e condicionamento digital;
  - PCB v1 (pinos, alimentação, esquema, layout, regras, ERC/DRC);
  - firmware e testes no PC;
  - interface CAN;
  - interface sem fio (ESP-NOW e MQTT);
  - detecção de queda (resumo do Q1), com a métrica explicada: de onde vêm as horas de atividade, a conta dos
    alarmes falsos por hora e por que ela foi escolhida;
  - central;
  - banco de dados relacional e interface (desde 2026-12-07, pedido do professor na avaliação; detalhada no mesmo
    dia), com:
    - os três bancos da central;
    - a arquitetura (contêineres, ligações, camadas da API);
    - o modelo (MER gerado do DDL de `interface/banco/sql`) e as regras de integridade;
    - o ciclo de vida do alerta;
    - a API (convenções, todas as rotas, papéis das chaves);
    - a ponte MQTT → API (tradução dos tópicos, o SQLite de cada quarto com o seu MER, o caminho de uma mensagem,
      a decisão por resposta, o diagrama de sequência);
    - o painel de alertas e atendimentos;
    - os testes, o ensaio alerta por alerta e as limitações;
  - o que foi verificado e o plano de testes em bancada;
  - custo do sistema: quanto custa equipar um quarto (hub e pulseira), por grupo, e o que pesa;
  - conclusões, com as contribuições técnicas e o retorno para a instituição;
  - apêndices: esquema completo, pinos, lista de materiais com o custo item por item, reprodução.
- **Geração:** gráficos, tabelas, números (`tabelas/numeros.tex`) e exportações da PCB saem de
  `modelo/experimentos/12_relatorio_q2.py`. Compila com `pdflatex main.tex`, duas vezes.
- **Fotos a acrescentar:** cada uma tem um quadro tracejado com o nome do arquivo esperado. Basta salvar a foto
  em `Final/relatorio/imagens/` com esse nome e recompilar. A lista fica no topo do `main.tex`; desde 2026-12-07 não
  falta nenhuma (a do serial do ESP-NOW saiu do plano).
- **MER da seção do banco relacional** (hoje a 13): `diagramas/mer_postgres.tex` (PostgreSQL) e `diagramas/mer_sqlite.tex` (fila da ponte),
  gerados dos DDL de `interface/banco/sql` por `Final/relatorio/gerar_mer.py`. Ele traz o gerador do relatório de
  Fundamentos (de onde veio o banco), com dois ajustes:
  - caminhos próprios para as setas pulseira → idoso (em linha reta, passava por cima da tabela `alerta`) e
    historico_quarto → quarto, que sobem pelo meio dos vãos entre as tabelas;
  - as tabelas do SQLite mais afastadas, porque em 12pt elas se sobrepunham.

  Rode de novo se o esquema mudar. Os outros diagramas da seção (`banco_arquitetura`, `banco_alerta_estados`,
  `banco_sequencia`) são TikZ feitos à mão.
- **Capa:** a data é a da compilação (`\today`), e a contracapa traz os docentes.
- **Repositório:** os Apêndices C e D citam `https://github.com/HenriqueSantiagoUSP/Projeto-2.2`.

**Apresentação final** (semana de 07/12/2026). O enunciado do Projeto 3 não fala dela; o formato veio do grupo:
15 min de slides, depois ~5 min de demonstração nas PCBs, com a placa em exposição.
- **Slides:** [`Final/apresentacao/main.tex`](<Semestre 2/Projeto 3/Final/apresentacao/main.tex>), com o PDF em
  [`Final/apresentacao/main.pdf`](<Semestre 2/Projeto 3/Final/apresentacao/main.pdf>).
  - Beamer 16:9, com o tema do Q1: 21 slides, só com tópicos, figuras e diagramas (a explicação fica no roteiro).
  - Conteúdo, das motivações aos resultados:
    - o problema (com a estatística da OMS) e a ILPI Butantã, com o caráter social;
    - objetivos e metas;
    - o que a literatura mostra (revisão bibliográfica);
    - arquitetura;
    - sensores (com os critérios), condicionamento e PCB;
    - firmware, regras, CAN, sem fio (com as alternativas ao MQTT e a topologia) e queda;
    - central e banco relacional;
    - o caminho de uma queda, a verificação com as metas conferidas, e as conclusões (resultados com o custo,
      contribuições e limitações).

    Sem "o que falta" nem "próximos passos": o projeto termina nesta apresentação.
  - Os diagramas, as figuras e os números vêm do relatório final (`Final/relatorio`) por `\input` e `\graphicspath`, sem
    cópia: basta recompilar se o relatório mudar. A foto da ILPI (`Final/relatorio/imagens/ilpi_butanta.jpg`) veio da entrega dos
    quesitos 1 e 2 do S1 P1.
  - Compila com `pdflatex main.tex`, duas vezes.
- **Roteiro:** [`Final/roteiro-apresentacao.md`](<Semestre 2/Projeto 3/Final/roteiro-apresentacao.md>), com:
  - a fala de cada slide, com o tempo e os cortes possíveis;
  - as perguntas prováveis;
  - a demonstração nas PCBs: preparação, montagem, a sequência de 5 min e os planos B.
- **Antes do dia:** gravar o hub e a pulseira nas PCBs e ensaiar a demonstração
  ([`docs/pendencias.md`](../docs/pendencias.md)).
