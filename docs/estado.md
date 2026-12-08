# Estado do projeto

**O único lugar que diz em que etapa estamos.** O plano está em [`roadmap.md`](roadmap.md); aqui fica o que já
foi feito e **como foi verificado**. Atualize ao fim de cada tarefa, com uma entrada no diário.

Níveis de verificação usados abaixo:

| Nível | Significa |
|---|---|
| **build** | compila no ESP-IDF 6.0.1 sem erros nem avisos |
| **testes no PC** | testes automáticos rodando no PC (lógica pura, sem placa) |
| **ponta a ponta (sem placa)** | central real em Docker + simulador no lugar do hub |
| **bancada** | rodando na placa, com os sensores |

## Etapa atual

**Fases 1 a 7 com código pronto, revisado nos moldes das aulas; a bancada começou em 2026-11-24** (ensaio do Q3,
em duas DevKits sem a PCB: Wi-Fi, MQTT, ESP-NOW, heartbeat e offline). O firmware
das duas placas agora segue os slides de [`aulas/`](../aulas/README.md) e o ESP-IDF v6.0.1:
- componentes comuns em `firmware/common/`;
- tasks com prioridade nomeada e núcleo fixo;
- event group no lugar de variáveis compartilhadas;
- CAN e MQTT nas duas placas (na pulseira, como opção);
- ESP-DSP na pulseira.

O próximo passo é completar a verificação em bancada (ver [`pendencias.md`](pendencias.md)). O mapa de pinos é o da
**PCB única** das duas placas ([`hardware/README.md`](../hardware/README.md)). A **PCB v1** está desenhada,
conferida (ERC e DRC sem erros) e com os arquivos de fabricação em
[`hardware/placas/v1/`](../hardware/placas/v1/README.md). Ela foi fabricada, e as duas placas foram montadas
com todas as peças e passaram no teste de hardware (`firmware/hwtest`) em 2026-12-07. Em 2026-12-08, o grupo
informou que o hub, com todos os sensores, e a pulseira foram gravados nelas e que o sistema completo funcionou:
uma queda real da pulseira chegou por ESP-NOW ao hub e dele ao Grafana, ao celular e ao banco. Os outros itens
de bancada de [`pendencias.md`](pendencias.md) (latências, 24 h, casos de falha, CAN entre as placas) não
foram confirmados um a um.

**Central:** além do Mosquitto, do InfluxDB, do Grafana e do notificador (com o bot do Telegram desde 2026-12-02),
tem desde 2026-12-07 o **banco relacional**: PostgreSQL com a API REST (a parte que roda do trabalho de Fundamentos,
em `interface/banco`), a ponte MQTT → API e o painel "Alertas e atendimentos". Verificado ponta a ponta com o
simulador, inclusive com a API e a ponte paradas, e com uma queda da pulseira real nas PCBs em 2026-12-08
(informado pelo grupo).

**S2 P3:**
- **Q1 (modelos):** entregue e apresentado.
- **Q2 (relatório, 17/11):** entregue como primeira versão. A versão final está pronta, com 96 páginas, em
  `relatorios/Semestre 2/Projeto 3/Final/relatorio/` desde 2026-12-08, com o título "Projeto 3 — Entrega final". Ela
  tem:
  - o banco relacional pedido na avaliação;
  - desde 2026-12-08, a instituição parceira, o caráter social e o que faltava dos enunciados (revisão
    bibliográfica, critérios, ferramentas, topologias, parâmetros dos sensores, contribuições e LGPD).

  Desde 2026-12-08, traz também o sistema completo nas PCBs. Falta a revisão do grupo.
- **Q3 (24/11):** a comunicação sem fio com os sensores, em duas DevKits sem a PCB. Está preparada, com o roteiro
  em [`relatorios/Semestre 2/Projeto 3/Q3/`](<../relatorios/Semestre 2/Projeto 3/Q3/roteiro-demonstracao.md>):
  apresentado em 2026-11-24.
- **Apresentação final** (semana de 07/12): 15 min de slides e ~5 min de demonstração nas PCBs. Os slides e o
  roteiro estão prontos desde 2026-12-08, em
  [`relatorios/Semestre 2/Projeto 3/Final/`](<../relatorios/Semestre 2/Projeto 3/Final/roteiro-apresentacao.md>).
  O ensaio da demonstração nas PCBs foi feito em 2026-12-08. No mesmo dia, o grupo informou que o projeto acabou e
  que só falta entregar o relatório final.

**Modelo de queda:**
- **2026-11-09 (S2 P3 Q1):** o pipeline e 22 métodos foram desenvolvidos e comparados **no PC**
  ([`modelo/`](../modelo/README.md)), com a SisFall e 18 ensaios próprios, validação cruzada por pessoa.
- **2026-11-11:** o pipeline foi para a pulseira, com o Random Forest (`fall_pipeline`, no lugar do detector
  provisório). Foi verificado nos testes de host, com paridade C × Python, e no build. Em 2026-11-17, rodou na
  placa (perfil de demonstração), com quedas detectadas.
- O modelo foi treinado na SisFall (cintura) e precisa ser retreinado com os dados do pulso.

## Situação por fase

| Fase | O quê | Situação | Verificado por |
|---|---|---|---|
| 0 | Estrutura do repositório e documentação | feito | — |
| 1 | Contrato em código (`firmware/common/protocol`, agora com `protocol_can.h`) e componentes comuns (`rtos_util`, `sys_events`, `net`, `mqtt_link`, `can`, `indicators`) | feito | build (hub e pulseira) |
| 2 | Hub: debounce corrigido, portas modulares, LM35 com `adc_cali` + curva MMQ (a cada 60 s, publicada só quando muda, desde 2026-11-17), aquecimento do PIR | código pronto | build; envio por mudança em testes no PC (`report`, 28 verificações) |
| 3 | Hub: Wi-Fi STA + `WIFI_PS_NONE` + backoff, SNTP, MQTT 3.1.1 com senha, Last Will, outbox, config em NVS, watchdog de 30 s | código pronto | build; validação da config em testes no PC (60 verificações) |
| 4 | Hub: motor de regras, `alerta`, buzzer, LED de status | código pronto | build; regras em testes no PC (87 verificações) |
| 5 | Central: Mosquitto com ACL (agora com os usuários `pulseira` e `ponte`), Telegraf, InfluxDB, Grafana, notificador, simulador novo; desde 2026-12-07, o banco relacional (PostgreSQL, API, ponte, painel de alertas e atendimentos) | feito | ponta a ponta (sem placa), com o banco incluído; Telegram real (1,43 s); notificador, ponte e cadastro em testes no PC (22, 12 e 7 testes) |
| 6 | Pulseira: MPU-6050 a 200 Hz pelo FIFO, modo de coleta, ESP-NOW com varredura e heartbeat; MQTT e CAN opcionais | código pronto | build (padrão e com MQTT + CAN + coleta ligados) |
| 7 | Pulseira: pipeline de queda (filtro, gatilho de 2,0 g, 23 atributos, Random Forest ou regressão logística) + cooldown, botão (dois toques = "estou bem"; segurar 3 s = pedido de ajuda, desde 2026-11-17), bateria. Até 2026-11-10 era o detector provisório com histerese | código pronto, **sem light sleep**; modelo provisório (SisFall, cintura) | build; `fall_pipeline` (885 verificações, com paridade C × Python em 26 janelas), `signal_proc` (25) e `button_gesture` (42) no PC |
| 8 | Coleta de dados | protocolo escrito ([`coleta-de-dados.md`](coleta-de-dados.md)); SisFall e 18 ensaios próprios (cintura, ±2 g, fora do protocolo) descritos em [`dados/README.md`](../dados/README.md); falta a coleta no pulso | leitura e contagem pelo `modelo/` |
| 9 | Avaliação | não iniciada | — |

### O que a verificação "ponta a ponta (sem placa)" cobriu (2026-10-20)

- `docker compose up` sobe os 5 serviços.
- O broker recusa conexão anônima e senha errada; a ACL impede o `notificador` de ler portas.
- O simulador publicou estados, heartbeats e episódios de alerta:
  - o notificador formatou cada episódio;
  - o InfluxDB recebeu as 6 medidas, com as tags `site`, `quarto` e `id`;
  - as 12 consultas do painel Grafana rodaram sem erro e devolveram dados.
- `config/desejada` publicada pelo usuário `painel` voltou em `config/aplicada`.
- Não coberto: o envio real ao Telegram (falta um bot) e a aparência do painel no navegador.

## O que falta

A lista de pendências e próximos passos fica em [`pendencias.md`](pendencias.md), com caixas de marcar.
Ela é atualizada ao fim de toda tarefa, junto com este arquivo.

## Diário

### 2026-12-08 — o relatório final na pasta da entrega final

- **Pedido:** pôr o relatório dentro da pasta `Final/` e trocar o título, porque não é mais o Q2: é a entrega
  final.
- **Feito:**
  - `git mv` de `relatorios/Semestre 2/Projeto 3/Q2/latex` para `Final/relatorio`. A pasta `Q2/` só tinha o
    `latex/`, então deixou de existir. As versões anteriores, inclusive a de 17/11, ficam no histórico do git;
  - capa e contracapa:
    - "PROJETO 3 — ENTREGA FINAL" no lugar de "ENTREGA Q2";
    - o subtítulo virou "Rede de sensores para o monitoramento não invasivo de idosos em ILPIs". O de antes listava
      só o escopo do Q2;
    - a contracapa fala da entrega final, com o banco relacional e o PostgreSQL;
    - o título do PDF virou "Projeto Integrativo 3 - Projeto 3 - Relatório final";
  - os caminhos novos em:
    - os slides (`../relatorio`, no lugar de `../../Q2/latex`) e o roteiro;
    - `12_relatorio_q2.py` (a constante `LATEX` e a docstring; o nome do script ficou);
    - o uso do `gerar_mer.py` (ele acha a raiz pela profundidade da pasta, que é a mesma) e o Apêndice D;
    - `CLAUDE.md`, `README.md`, `modelo/README.md`, `interface/banco/README.md` e `pendencias.md`;
  - `relatorios/README.md`: o Q2 virou "primeira versão do relatório final", e a descrição do relatório foi para
    uma seção nova, "Entrega final: relatório", antes da apresentação.
- **Verificado:**
  - o relatório compilado na pasta nova, com `pdflatex` duas vezes: 96 páginas, sem *overfull* e com o título novo
    nos metadados. A capa e a contracapa foram conferidas na imagem;
  - os slides compilados numa pasta temporária com os caminhos novos, sem erro nem *overfull*, com 21 slides. O
    PDF foi copiado para `Final/apresentacao/`;
  - `py_compile` do `12_relatorio_q2.py` e do `gerar_mer.py`; o script de figuras não foi rodado;
  - `git grep` sem o caminho antigo, fora as menções históricas.

### 2026-12-08 — revisão final do relatório para a entrega

- **Pedido:** "o projeto já acabou, preciso só entregar o relatório". Revisar o conteúdo, o que falta atualizar e a
  formatação.
- **Conteúdo:**
  - a linha do tempo (Seção 4.5, Tabela 8) parava no Q1. Ganhou duas linhas:
    - nov/26, Q2 e Q3: a primeira versão deste relatório, com os gestos do botão, e a interface sem fio em sala;
    - dez/26, a versão final: o banco relacional pedido na avaliação, o bot, as PCBs montadas e o sistema nelas;
  - na Seção 14, saíram duas frases no futuro:
    - "a avaliação final repete o ensaio" virou "a média e o máximo pedem a repetição do ensaio", com o plano;
    - "o PIR ainda será ajustado" virou um ajuste que ficou nos próximos passos;
  - os próximos passos ficam: o enunciado do relatório final os pede.
- **Formatação:**
  - a primeira página do sumário e a da lista de figuras saíam sem o cabeçalho, com o número embaixo. A causa: o
    `\thispagestyle{fancy}` depois de `\tableofcontents` só pega a última página da lista, e as duas listas têm
    duas páginas. O estilo `plain` foi redefinido com o mesmo cabeçalho;
  - as Referências não estavam no sumário. Entrou o `\addcontentsline`, como no relatório do Q1, depois de um
    `\clearpage`, para dar a página certa (86);
  - no Apêndice D, o título "Modelo de queda e este relatório" e a borda da caixa ficavam no pé da página, e os
    comandos na seguinte. Entrou o `needspace`, e os comentários que quebravam linha em dois blocos ficaram mais
    curtos;
  - a Lista de Tabelas continua fora, como no modelo do Q1.
- **Verificado:**
  - 96 páginas, renderizadas e conferidas na imagem em folhas de 12 páginas; o sumário, a lista de figuras, a
    linha do tempo e o Apêndice D também em resolução maior;
  - `pdflatex` duas vezes, sem erros, sem *overfull* e sem aviso;
  - o `conferir_relatorio.py`: 28 de 28 referências citadas, nenhuma referência cruzada quebrada;
  - os caminhos do repositório citados no texto existem (script novo no scratchpad,
    `conferir_caminhos_tex.py`);
  - os três "parágrafos cortados" de sempre são células de tabela.

### 2026-12-08 — o sistema completo nas PCBs (informado pelo grupo)

- **Informado:** "já foi feito todos os testes práticos e tá funcionando". Isso responde ao ensaio da demonstração
  final nas PCBs, pedido na entrada abaixo.
- **Indícios no disco** (sem valores):
  - o hub foi compilado hoje às 13:59, pelo build padrão (`firmware/room/build`), com Wi-Fi, broker, MAC da
    pulseira, ESP-NOW cifrado e todos os sensores;
  - a pulseira foi compilada às 14:02 (`firmware/gadget/build`), com o MAC do hub e o ESP-NOW cifrado;
  - o `PULSEIRA_REAL` está preenchido no `.env`.

  Não são os builds `build/pcb` e `build/dupla` do roteiro. O roteiro passou a dizer isso.
- **O que foi registrado como visto:** a sequência do roteiro da demonstração:
  - o hub e a pulseira nas PCBs, com a porta e o PIR no painel;
  - a queda real por ESP-NOW até o Grafana, o celular e o banco, com o residente;
  - o atendimento pela API.

  Os outros itens de bancada não foram registrados como feitos: latências, 24 h de disponibilidade, CAN entre as
  placas, MQTT da pulseira, casos de falha, temperatura contra o termômetro e o ajuste do PIR. A data, a ordem e os
  números deles não foram informados, e o teste de 24 h não cabe desde a gravação de hoje.
- **Relatório final:**
  - na Seção 14, uma linha "Sistema nas PCBs" na tabela do que foi verificado e o parágrafo "O sistema nas PCBs".
    O parágrafo do ESP-NOW de 24/11 aponta para ele, e o fim da introdução do plano ficou mais curto;
  - a Seção 13 (banco) e a Seção 12 (central) citam a queda real nas PCBs;
  - nas conclusões: o texto da situação, as linhas da interface sem fio, do histórico e do banco na tabela dos
    objetivos, e o primeiro próximo passo (completar o plano nas PCBs: latências, 24 h, ajuste do PIR);
  - no resumo: as placas rodam o hub e a pulseira, e a queda real chega ao celular e ao banco.
- **Slides:** no slide 18, o quadro "Nas placas" passou a "PCBs aprovadas", "Hub e pulseira nas PCBs" e "Queda real
  até o banco". Com quatro itens, ele transbordava.
- **Roteiro:**
  - a fala do slide 18 acompanha o quadro, e a nota de "depois do ensaio" saiu;
  - o aviso "Ainda não testado nas PCBs" virou "Ensaiado nas PCBs em 2026-12-08", com os builds usados;
  - o passo "Depois do ensaio" e a seção "Depois da apresentação" ficaram só com o que ainda vale.
- **Verificado:**
  - o relatório compilado com `pdflatex` duas vezes, sem erros, sem *overfull* e sem referência indefinida, com
    96 páginas;
  - o `conferir_relatorio.py` limpo;
  - comparado página a página com o PDF anterior: as primeiras versões criavam duas páginas quase vazias (a tabela
    do plano empurrada e cinco linhas das conclusões), e o texto foi enxugado até elas sumirem;
  - as páginas 81, 82 e 86 conferidas na imagem;
  - os slides compilados, sem *overfull*, com o slide 18 conferido na imagem;
  - a fala com ~15,1 min.

### 2026-12-08 — o relatório final está pronto? O que falta

- **Pergunta:** falta algo no relatório final, ou ele já está na versão final?
- **Conferido:**
  - o PDF é posterior a todos os fontes, e tudo está no commit `e3403a3`;
  - o relatório está coerente com o estado da bancada. A Seção 14 e as conclusões tratam o hub e a pulseira nas
    PCBs, e a queda real até o banco, como próximo passo, e é isso que falta na bancada.
- **Resposta:** em conteúdo, é a versão final. Falta a revisão do grupo, com a conferência das 13 referências
  novas.
- **Feito:** a pendência do ensaio da apresentação final ganhou o que muda no relatório se a queda chegar ao banco
  (Seção 14, próximos passos, recompilação). Antes, ela só citava o slide 18.
- **Verificado:** só leitura e a pendência editada; nada recompilado.

### 2026-12-08 — slide 15: o print do Telegram legível

- **Pedido:** no slide 15, o print do Telegram estava pequeno demais para ser lido projetado. As saídas
  propostas eram recortar e ampliar, mudar de slide ou tirar.
- **Feito:**
  - o print foi recortado no próprio LaTeX (`trim` e `clip`, sem cópia da imagem): ficaram as duas últimas
    mensagens, a saída noturna e a queda detectada com a confiança do modelo. O PNG não tem dpi gravado, então
    1 px = 1 bp no recorte;
  - novo layout: à esquerda, três tópicos e o recorte na largura da coluna, com o texto quase do tamanho dos
    tópicos; à direita, o painel do Grafana, um pouco maior que antes;
  - a fala do slide 15 aponta o Grafana à direita e as mensagens à esquerda. "Não perde alertas" virou trecho de
    corte, e a fala ficou em 43 s.
- **Verificado:** slides com `pdflatex` duas vezes, sem erros e sem *overfull*; o slide 15 conferido na imagem; a
  fala total com ~15,0 min.

### 2026-12-08 — slide 18: espaço entre os quadros

- **Pedido:** os três quadros do slide 18 ("No computador", "Central, sem placa", "Nas placas") estavam quase
  colados.
- **Feito:**
  - as colunas passaram de 32 % para 30 % da largura, o que deixa ~5 % de vão entre os quadros;
  - uma `minipage` de 2,2 cm dá aos três a mesma altura, já que o texto quebra de forma diferente em cada um.
- **Verificado:** `pdflatex` duas vezes, sem erros e sem *overfull*. O slide foi conferido na imagem: os quadros
  estão separados, têm a mesma altura e a tabela de metas não encosta no rodapé.

### 2026-12-08 — apresentação final sem "o que falta" nem "próximos passos"

- **Pedido:** tirar da apresentação o que falta e os próximos passos, porque o projeto termina nela, e realocar o
  tempo para outros tópicos.
- **Feito nos slides:**
  - **slide 18:** o quadro "Falta medir" virou a tabela "Meta conferida". Ela mostra:
    - o alerta no celular em 1,43 s (meta ≤ 5 s);
    - os 11 de 11 alertas no banco com a API ou a ponte paradas;
    - 200 Hz por 16 min;
    - o offline em 91 s (regra de 90 s);
  - **slide 19, agora "Conclusões":** a coluna "Próximos passos" deu lugar às "Contribuições" (as do relatório), e
    "Situação" virou "Resultados";
  - **slide 14:** o quadro "Provisório" virou "Limitação" ("Treinado na cintura, não no pulso"). O modelo continua
    apresentado como provisório na fala, como pede o `CLAUDE.md`.
- **Feito no roteiro:**
  - a fala dos slides 14, 18 e 19 sem "falta" nem "próximos passos";
  - as respostas sobre o LED e a bateria e a nota da demonstração, sem prometer trabalho futuro ("fora do
    escopo");
  - o tempo liberado foi para as metas conferidas, as contribuições e o detalhe da classificação na placa (2 ms e
    paridade, que eram trecho de corte);
  - os tempos-alvo e a tabela de blocos refeitos.
- **Não mexido:** o relatório continua com os próximos passos, porque o enunciado do relatório final (S1 P3) pede
  os desdobramentos.
- **Verificado:**
  - slides com `pdflatex` duas vezes, sem erros e sem *overfull*, com 21 slides;
  - os slides 14, 18 e 19 conferidos na imagem;
  - a fala: ~1.950 palavras, ~15,0 min (14,0 sem os trechos ✂);
  - nenhuma menção a "falta" ou "próximos passos" nos slides.

### 2026-12-08 — apresentação final: os slides acompanham o relatório revisado

- **Pedido:** saber se os slides foram atualizados e o que faltava neles. O grupo escolheu incluir a revisão
  bibliográfica e as escolhas técnicas. O retorno para a ILPI e a LGPD não entraram nos slides.
- **Feito:**
  - **slide 5 novo, "O que a literatura mostra":**
    - as três abordagens de detecção (vestível e ambiente usados; câmera descartada pela privacidade);
    - limiar × classificador;
    - quedas simuladas e o sensor na cintura;
    - as fontes no pé do slide;
  - **slide 7 (sensores):** os critérios (sem câmera, 3,3 V, baixo consumo, varejo);
  - **slide 13 (sem fio):** "Escolhido sobre HTTP, WebSocket e CoAP" e "Topologia: duas estrelas, sem malha";
  - **custo:** o slide saiu, para manter o tempo, e o custo virou um tópico nas conclusões (slide 19);
  - **roteiro:**
    - a fala do slide 5;
    - a renumeração dos slides 5 a 17 antigos para 6 a 18;
    - a fala dos slides alterados;
    - para manter o tempo, cortes de detalhe: as regras de pinos, a lista de componentes, a frase do envio por
      mudança;
    - a tabela de blocos;
    - a nota do slide 18 (antigo 17).
  - `pendencias.md` e o índice de `relatorios/` acompanharam.
- **Verificado:**
  - slides com `pdflatex` duas vezes, sem erros e sem *overfull*, ainda com 21 slides;
  - os slides 5, 7, 13 e 19 conferidos na imagem;
  - a fala: ~1.960 palavras, ~15,1 min a 130 palavras/min (13,9 sem os trechos ✂).

### 2026-12-08 — revisão de coerência depois das seções novas do relatório

- **Pedido:** conferir no relatório e no repositório se algo deixou de ser atualizado com as mudanças do dia
  (instituição, caráter social, revisão bibliográfica, critérios, ferramentas, topologias, parâmetros, LGPD).
- **Como:**
  - um script no scratchpad (`conferir_relatorio.py`) procura no relatório números de seção, tabela, figura e
    apêndice escritos à mão, confere citações contra referências e `\ref` contra `\label`;
  - busca no repositório inteiro por números de seção, figura, tabela e página do relatório;
  - leitura das seções que deveriam citar as partes novas.
- **Achado e corrigido no relatório:**
  - a Tabela 11 ("Por que cada sensor") não era citada no texto;
  - os comentários com "Seção 12" para o banco, que agora é a 13: `main.tex`, `gerar_mer.py` e três diagramas. Nos
    comentários de código, a seção passou a ser citada pelo arquivo;
  - o cabeçalho do `main.tex` não citava as partes novas;
  - estas partes passaram a citar as seções novas:
    - o resumo cita a instituição e a revisão;
    - os requisitos partem da demanda da instituição (Tabela 1);
    - os sensores remetem aos critérios;
    - na linha do tempo, a ILPI aparece como instituição parceira;
    - o custo é ligado ao caráter social;
    - as limitações do banco apontam a proteção dos dados.
- **Achado e corrigido no repositório:**
  - `relatorios/README.md`: "MER da Seção 12" passou para a seção do banco (hoje a 13);
  - `pendencias.md`: "seção de verificação (hoje a 13)" passou para 14;
  - `decisoes.md`, nas inconsistências entre relatórios:
    - três linhas novas: a instituição, a estatística de quedas e a sensibilidade pela posição do sensor;
    - duas linhas velhas corrigidas: os pinos "a confirmar", hoje o mapa da PCB v1 conferido, e o SQLite, hoje a
      fila da ponte;
  - o README da raiz não citava a instituição parceira;
  - `CLAUDE.md`: a regra do relatório final, com a estrutura do enunciado do S1 P3, a instituição, a conferência
    contra todos os enunciados e as referências conferíveis;
  - **slide 2:** a estatística da OMS, como no relatório, e a fala ajustada para caber no tempo.
- **Não mexido:** as tabelas antigas que nunca foram citadas no texto, como as de dispositivos, de tópicos, do que foi
  verificado e de pinos. Isso já era assim antes do dia.
- **Verificado:**
  - relatório: `pdflatex` duas vezes, 96 páginas, sem erros, sem referência indefinida e sem *overfull*;
  - os verificadores: os mesmos 3 falsos positivos de célula de tabela, nenhum float colado no texto;
  - o script: nenhum número escrito à mão; as 28 referências citadas; nenhum `\ref` sem rótulo;
  - slides sem erros e sem *overfull*, com o slide 2 conferido na imagem; a fala com ~15,1 min;
  - os links dos arquivos alterados, e todos os arquivos editados em LF.

### 2026-12-08 — relatório final: revisão de completude contra os enunciados

- **Pedido:** verificar se mais nada ficou de fora do relatório e, depois, incluir tudo o que foi achado.
- **Como:**
  - o texto de todos os enunciados dos dois semestres;
  - a estrutura sugerida para o relatório final no enunciado do S1 P3: tema, revisão bibliográfica, materiais e
    métodos com critérios, resultados e conclusões com as contribuições;
  - o relatório final do S1 (`Projeto3.pdf`), o do S1 P2 e a entrega do S2 P1, Q1, confrontados com o
    relatório atual.
- **Faltavam:**
  - a revisão bibliográfica;
  - a comparação das interfaces e dos protocolos (S2 P1, Q1);
  - os critérios de seleção;
  - os ambientes computacionais (S1 P1, Q4);
  - as topologias alternativas e o papel de cada nó (S2 P1, Q3);
  - os parâmetros dos sensores consolidados (S1 P2, Q1 e Q2).

  Como opcionais, as contribuições técnicas e a LGPD.
- **Feito:**
  - **Seção 2 nova, "Revisão bibliográfica" (`secoes/01b_revisao.tex`):**
    - quedas e o cuidado nas ILPIs: os 28 a 35 % da OMS e os cuidadores mínimos por grau da RDC 283;
    - detecção de queda: as fases (Noury), as três famílias (Mubashir, Igual), limiar (Bourke) × classificador, os
      dados (SisFall);
    - redes de sensores e protocolos (Akyildiz, Al-Fuqaha, RFCs): a tabela de protocolos vem da entrega de agosto;
    - condicionamento (Pallàs-Areny e Webster) e tempo real (Barry).
  - **Arquitetura:**
    - a Tabela 7 (estrela × ponto a ponto × malha), o porquê de não usar malha e o papel de cada nó;
    - "Ambientes computacionais", com as versões tiradas do repositório;
    - o parágrafo do MQTT aponta a tabela de protocolos.
  - **Sensores:** "Critérios de seleção" (os do S1, atualizados), o porquê de cada sensor (com o SW-420 que saiu
    em março) e "Parâmetros elétricos e funcionais" (folhas de dados, o S1 P2 e a caracterização do LM35).
  - **Introdução:** a estatística da OMS em "O problema", o parágrafo "Proteção dos dados" (LGPD) e a organização
    com as seções novas.
  - **Conclusões:** "Contribuições técnicas".
  - 13 referências novas; o relatório tem 28.
- **Não usado:**
  - o que o relatório do S1 atribuía a fontes que não deu para conferir: a estatística de 30 % e 50 %, e "81 % na
    coxa e 25 % na cintura";
  - versões das bibliotecas do modelo, que não se conferem com facilidade.
- **Efeito:** as seções do relatório a partir da 2 subiram um número, e as tabelas também. As citações de número em
  `pendencias.md` ganharam uma nota.
- **Verificado:**
  - `pdflatex` duas vezes, 96 páginas, sem erros, sem referência indefinida e sem *overfull*;
  - os verificadores: 3 falsos positivos de célula de tabela e nenhum float colado no texto;
  - as páginas novas conferidas na imagem, com as tabelas de protocolos e de topologias enxugadas para não deixar
    um vão no fim da página.
- **Para o grupo conferir antes da entrega:** as 13 referências novas, em especial os números da RDC 283 (cuidadores
  por grau) e da OMS.

### 2026-12-08 — relatório final: a instituição parceira e o caráter social

- **Pedido:** o relatório não falava da instituição nem do caráter social do projeto. A disciplina pede isso desde o
  S1 P1, Q2: a instituição externa contatada, com o perfil, as atividades e a demanda.
- **Causa:**
  - o relatório foi montado pela lista do enunciado do Q2 do S2 P3 (sensores, condicionamento, CAN, sem fio,
    placa), que não fala da instituição;
  - o índice de `relatorios/` só guardava da entrega de março o "cenário". A instituição virou uma frase em "O
    problema";
  - o relatório final do S1 (`Projeto3.pdf`) tinha essa parte, com a foto.
- **Feito:** só com o que está documentado (S1 P1, quesitos 1 e 2, e `Projeto3.pdf`). O grupo confirmou que não
  houve outro contato com a ILPI.
  - **Introdução, Seção 1.2 "A instituição parceira":**
    - perfil (filantrópica, 60+ anos, vulnerabilidade social, CREAS) e endereço;
    - residentes: ~60, graus I e II, com a definição da RDC 283/2005 da Anvisa (referência nova);
    - atividades e a demanda (o turno da noite);
    - a foto da fachada.
  - **Seção 1.3 "O caráter social do projeto":** os benefícios (tempo até o socorro, autonomia e dignidade, carga
    noturna, baixo custo e independência, registro do cuidado). A Tabela 1 liga cada situação da instituição à
    resposta do sistema, aos requisitos e às seções.
  - A introdução ("O que este relatório cobre", "Organização") e o resumo, com uma frase e a palavra-chave
    "extensão universitária".
  - **Conclusões, Seção 15.3 "O retorno para a instituição":** apresentar o protótipo, ajustar as regras com os
    cuidadores, um piloto com consentimento, treinar a equipe.
  - A foto passou de `Final/apresentacao/imagens/` para `Q2/latex/imagens/`; os slides a acham pelo
    `\graphicspath`.
  - **Slide 3:** o quadro "O sistema precisa ser" virou "Caráter social", e a fala do roteiro acompanhou.
- **Não usado:** a estatística de quedas do relatório do S1 (30 % e 50 %), atribuída lá a um artigo sobre
  classificação de detectores. Não deu para conferir essa fonte.
- **Efeito:** com a Figura 1 e a Tabela 1 novas, as figuras e tabelas seguintes subiram uma unidade. As citações
  de número em `pendencias.md` (Figuras 19, 35, 36 e 43) foram corrigidas, e o relatório foi a 90 páginas.
- **Verificado:**
  - relatório: `pdflatex` duas vezes, 90 páginas, sem erros, sem referência indefinida e sem *overfull*;
  - os dois verificadores como antes (os 4 falsos positivos de célula de tabela; nenhum float colado no texto);
  - as páginas 3, 7 a 9 e 80 conferidas na imagem;
  - slides compilados sem erros e sem *overfull*, e o slide 3 conferido na imagem;
  - a fala com ~15,1 min.

### 2026-12-08 — apresentação final: slides só com tópicos

- **Pedido:** os slides estavam poluídos de texto. Neles vão só os tópicos; o resto é a fala de quem apresenta.
- **Feito:**
  - os 19 slides de conteúdo reescritos em tópicos curtos (até 6 por slide, sem frases), mantendo os diagramas e
    as figuras. A classe do Beamer passou de 10pt para 11pt;
  - **tabelas:** as de sensores, regras e metas ficaram só com nome e valor;
  - **custo:** a tabela por grupo saiu, e ficaram os três valores (hub, pulseira, quarto) e o que pesa;
  - **verificação:** as contagens de testes viraram totais (1.208 verificações no firmware, 77 testes da central,
    30 do modelo);
  - **roteiro:** a fala não mudou e já cobria os detalhes que saíram dos slides. Ganhou uma linha dizendo que os
    slides têm só tópicos;
  - a preferência (slides só com tópicos, a explicação na fala) foi para a memória do assistente.
- **Verificado:**
  - `pdflatex` duas vezes, sem erros e sem *overfull*;
  - os 21 slides renderizados e conferidos na imagem. Isso pegou quebras de linha nos slides 7, 16 e 19,
    corrigidas;
  - os totais conferidos com a tabela de testes do relatório.

### 2026-12-08 — apresentação final sem os slides de reserva

- **Pedido:** tirar os slides de reserva e a frase "Perguntas?" do slide final.
- **Feito:**
  - saíram os 9 slides de reserva, e com eles o pacote `appendixnumberbeamer`;
  - o slide final ficou só com "Obrigado" e o link do repositório. O PDF tem 21 slides.
  - **Roteiro:** a seção dos slides de reserva virou "Perguntas prováveis", com as mesmas respostas curtas e sem
    apontar slides.
  - `relatorios/README.md` e `pendencias.md` acompanharam.
- **Verificado:**
  - `pdflatex` duas vezes, sem erros e sem *overfull*; o slide final conferido na imagem;
  - o tempo da fala, de novo por script (~15 min);
  - os links do roteiro.

### 2026-12-08 — slides e roteiro da apresentação final

- **Pedido:** os slides da apresentação final e o roteiro com o que dizer em cada um.
  - O formato: 15 min de slides, depois uma demonstração do projeto funcionando e a PCB em exposição.
  - O conteúdo: completo como o relatório, das motivações e da instituição aos detalhes técnicos, mostrando como
    tudo se encaixa.
  - **Respostas do grupo:** a demonstração roda nas PCBs montadas e dura uns 5 min; o roteiro não divide as falas
    entre os integrantes.
- **Feito:** em `relatorios/Semestre 2/Projeto 3/Final/`:
  - **`apresentacao/main.tex`:** Beamer 16:9, com o tema do Q1.
    - 21 slides: capa; o problema; a ILPI Butantã; objetivos e metas; arquitetura; sensores; condicionamento; PCB;
      firmware; regras; CAN; sem fio; queda; central; banco; o caminho de uma queda; verificação; custo;
      conclusões; demonstração; "Obrigado".
    - 9 slides de reserva para as perguntas, que não contam na numeração principal.
    - Os diagramas, as figuras e os números vêm do relatório final por `\input` e `\graphicspath`, sem cópia.
      Três diagramas foram desenhados só para os slides: os riscos, os estados do alerta e o caminho de uma
      queda.
    - A foto da fachada da ILPI foi extraída da entrega dos quesitos 1 e 2 do S1 P1, com `pdfimages`.
  - **`roteiro-apresentacao.md`:**
    - a fala de cada slide, com o tempo-alvo, o acumulado e os trechos que dá para cortar;
    - as perguntas prováveis, com o slide de reserva e a resposta curta;
    - a demonstração nas PCBs: a preparação, a montagem, a sequência de 5 min (a placa, a porta e o PIR, a queda até
      o celular, o alerta no banco, o atendimento pela API) e os planos B.
  - O roteiro avisa que o hub e a pulseira ainda não foram gravados nas PCBs, e que o ensaio é obrigatório.
  - `relatorios/README.md`, `pendencias.md` e `CLAUDE.md` apontam para a pasta nova.
- **Achado na conferência:** no slide do banco, os "~2 s" valiam para os 11 alertas do ensaio. Corrigido: valem para
  a rodada normal; com a API ou a ponte paradas, os alertas chegaram depois, sem perda nem duplicata.
- **Verificado:**
  - `pdflatex` duas vezes, sem erros e sem *overfull*;
  - os 30 slides renderizados com `pdftoppm` e conferidos um a um. Isso pegou:
    - conteúdo cortado no pé de seis slides;
    - a tabela de sensores sumida: um grupo `{...}` logo depois do título vira subtítulo no Beamer;
    - dois diagramas do relatório ilegíveis no tamanho do slide;
  - os números conferidos com o relatório final;
  - o tempo da fala por script: ~1.960 palavras, ~15 min a 130 palavras/min; a demonstração soma 5 min;
  - os links do roteiro conferidos por script.
- **Não verificado:** nada da demonstração rodou nas PCBs.

### 2026-12-07 — repositório de Fundamentos: o item do submódulo corrigido

- **Pedido:** corrigir, no repositório de Fundamentos, o item de Concluído que ainda dizia que o projeto usa aquele
  repositório como submódulo.
- **Feito lá** (commit `62c782c`, sem atribuição, como pedem as regras de lá): o item diz o que o projeto copia (a
  API sem os testes, os dois DDL e a fila de envio do controlador), de qual commit (`ab4fcf2`) e que uma mudança lá
  é copiada de novo para cá; o diário de lá registra a correção.
- **Verificado:** o diff sem nenhum termo proibido pelas regras de lá; antes do push, as buscas em todas as revisões
  (mensagens, nomes de arquivo, conteúdo, caminhos locais, valores do `.env`) voltaram vazias. Push feito.
- Aqui: a linha correspondente em `pendencias.md` (Banco relacional: melhorias) foi atualizada.

### 2026-12-07 — revisão final antes de seguir

- **Testes, todos de novo, e os números conferidos com o relatório (Tabela 15) e as docs:**
  - firmware no PC: `rules` 87, `hub_config` 60, `fall_pipeline` 885, `signal_proc` 25, `button_gesture` 42,
    `report` 28 e `hwtest_checks` 81 verificações, 0 falhas;
  - central: notificador 22, `visitante.py` 10, ponte 12, cadastro 7 e demonstração 26 testes, OK;
  - `modelo/`: 30 testes, OK.
- **Corrigido:**
  - a tabela de fases daqui ainda dizia `report` 23 e regras 82 (hoje 28 e 87);
  - em `pendencias.md`, o ensaio da demonstração com uma placa não registrava o de 2026-11-17 (boot, quedas na
    almofada, janela no relatório); faltam só o Grafana com `--mqtt-host` e o teste do cabo USB;
  - o ruído do LM35 com o CAN dizia que o `hwtest` corrigido "não rodou na placa". Agora diz o que falta:
    conferir com o CAN rápido (tecla `c`) que o aviso do *watchdog* não volta.
- **Conferido, sem nada a corrigir:**
  - links relativos dos `.md`: só os 3 PDFs do Projeto 2, já pendentes;
  - relatório: nenhum quadro de foto vazio, nenhum "??" e nenhum marcador; 88 páginas, sem erros nem *overfull*;
  - central: os 8 serviços no ar e a API respondendo em `/saude`; o repositório de Fundamentos sem nada pendente
    no git.
- **Fica em aberto, já nas pendências:** a revisão do grupo; o item do Concluído das pendências de Fundamentos que
  ainda cita o submódulo, que só se corrige lá, com o OK do usuário.

### 2026-12-07 — relatório do Q2: acabamento de seis diagramas

- **Pedido do usuário**, figura a figura:
  - **21** (`alerta_estados`): as voltas de "resolvido" e "cancelado" ao normal eram curvas; agora em ângulo reto,
    por cima e por baixo;
  - **27** (`sequencia_queda`): a pulseira foi afastada do hub (3,4 → 4,4), porque o rótulo do `FALL` cortava as
    linhas verticais. Os rótulos ficam 3 pt acima ou abaixo das setas, para o fundo branco não cobrir a linha, e
    as setas abaixo das notas desceram, para os rótulos não encostarem nelas;
  - **37** (`banco_arquitetura`): os blocos foram espaçados, e "chave do controlador" não invade mais a ponte nem
    a API;
  - **38** (`mer_postgres`): a seta pulseira → idoso subia rente à borda de `idoso` e chegava à ponta da seta;
    agora sobe pelo meio do vão entre `alerta` e `idoso`. A seta historico_quarto → quarto passava rente a
    `idoso`; agora sobe pelo meio do vão entre `idoso` e `leitura`. Os dois meios são calculados a partir das
    tabelas (calc do TikZ), no `gerar_mer.py`;
  - **39** (`banco_alerta_estados`): a nota "encerrado é final" invadia o bloco "resolvido"; foi afastada;
  - **41** (`banco_sequencia`): as linhas de vida mais afastadas (2,9 → 3,5) e os rótulos 3 pt acima das setas.
- **Causa de parte disso:** a prévia dos diagramas compilava em 10pt, e o relatório é em 12pt, onde a letra dos
  rótulos fica maior. Por isso as figuras 37 e 39 pareciam certas na prévia e não no PDF. A prévia agora usa
  12pt.
- **Verificado:** as seis prévias em 12pt e as páginas do PDF conferidas na imagem; relatório com `pdflatex` duas
  vezes, 88 páginas, cada figura na mesma página, sem erros, sem referência indefinida e sem *overfull*;
  verificadores como antes. O `mer_sqlite.tex` não mudou.
- Sem commit (o usuário não pediu).

### 2026-12-07 — revisão de coerência depois do banco relacional (relatório e repositório)

- **Pedido:** conferir se as mudanças do banco relacional (e da cópia no lugar do submódulo) pediam ajustes em
  outras partes do relatório e do repositório. O usuário citou o README da raiz, que não tinha o banco.
- **Relatório:**
  - resumo: o banco entre os assuntos cobertos, o resultado do ensaio (~2 s, sem perda) e uma palavra-chave;
  - introdução: objetivo específico do banco, "o que cobre" e a organização com a Seção 12;
  - requisitos: RF21, RF22 e RNF15 novos, a API na RNF09 e o PostgreSQL nas restrições. As duas tabelas ficaram
    mais largas para caber na página (sem isso, a seção ganhava duas páginas quase vazias);
  - outras seções:
    - arquitetura: o banco no papel da central;
    - firmware: a ponte (12) e o cadastro (7) na tabela de testes no computador;
    - sem fio: o usuário `ponte` no broker e na ACL; "ponte para a nuvem" virou *bridge*, para não confundir com
      a ponte do banco;
    - central: o banco na abertura;
    - banco: a frase dos requisitos cumpridos com o simulador;
    - verificação: "os 8 serviços"; os testes da ponte e do cadastro; "Queda no banco" no plano de bancada. A
      tabela ficou mais larga, e três procedimentos mais curtos, porque passava 41 pt da página;
  - conclusões: o banco na situação e nos próximos passos; o Apêndice D cita o `gerar_mer.py`.
- **Repositório:**
  - `README.md` da raiz refeito: a central com o banco, o diagrama com a ponte e a API, a árvore com `modelo/`,
    `dados/`, `firmware/hwtest/`, `pendencias.md` e as pastas novas da central;
  - `requisitos.md`: RF21, RF22, RNF15, RNF09, RR05 e uma linha no plano de avaliação; a decisão em
    `decisoes.md`;
  - `pendencias.md`: item aberto "Queda real da pulseira até o banco relacional"; "Backend + PostgreSQL" saiu de
    Futuro (fechado pelo banco na central);
  - frases velhas corrigidas:
    - `CLAUDE.md` (a central, o mapa de pinos);
    - `arquitetura.md` (o "backend" do futuro, a central na tabela, o mapa de pinos);
    - `protocolo.md` (quem reconstrói os alertas);
    - `decisoes.md` (usuários do broker, o reconhecimento pelo cuidador, o contrato MQTT);
    - `hardware/README.md` (o mapa de pinos não é mais proposta: a PCB v1 foi fabricada e testada);
    - `relatorios/README.md` (o Q3 "sem a PCB ainda não soldada na época");
    - `interface/README.md` e `.env.example` (a `ponte` na lista de usuários);
  - `estado.md`, "Etapa atual":
    - a central com o banco;
    - o Q2 com a versão final pronta;
    - a lista "até 06/12", já cumprida;
    - o pipeline que já rodou na placa em 17/11;
    - a fase 5 com o banco.
- **Verificado:** relatório com `pdflatex` duas vezes, 88 páginas, cada seção começando na mesma página de antes,
  sem erros, sem referência indefinida e sem *overfull*; verificadores como antes (4 suspeitas, células de
  tabela); páginas alteradas conferidas na imagem. Só documentação: nenhum código mudou.
- Sem commit (o usuário não pediu).

### 2026-12-07 — banco relacional: só a parte que roda no projeto (sai o submódulo)

- **Pedido:** o submódulo `interface/banco` trazia o repositório de Fundamentos inteiro (relatório, enunciado,
  docs, testes, Postman). O usuário quer no projeto só a parte funcional e escolheu copiá-la, sabendo dos custos:
  o código da API fica também neste repositório público, e as duas cópias podem divergir.
- **Feito:**
  - o submódulo saiu (`.gitmodules`, ponteiro e `.git/modules`);
  - `interface/banco` ganhou só o que roda, tirado do commit `ab4fcf2` de Fundamentos com `git archive`:
    - `api/` sem os testes;
    - `sql/` com os dois DDL;
    - `hub/` com `banco_local.py` e `envio.py`.
  - o `simulacao.py` de lá, que usa o Faker, não veio; as duas classes que a fila usa (`Leitura`, `Alerta`) foram
    para um `hub/registros.py` novo. É a única mudança no código copiado, além de uma linha de import e da
    descrição do pacote;
  - `interface/banco/README.md` novo, com a origem e o commit, o que mudou na cópia, como atualizar e um resumo da
    API;
  - na ponte:
    - o Dockerfile copia `banco/hub`;
    - as dependências são o HTTPie, nas versões do controlador de lá, e o paho, sem o Faker;
    - os imports e o `.dockerignore` foram ajustados;
  - o `gerar_mer.py` do relatório passou a ter o gerador dentro dele, porque não há mais o script de lá;
  - o texto do relatório (introdução da Seção 12, 12.1, 12.5, tabela de testes, Apêndice D sem o
    `--recursive`) e as docs: `CLAUDE.md`, `arquitetura.md`, `decisoes.md` (a linha do submódulo riscada e a nova
    decisão), `roadmap.md`, `pendencias.md`, `interface/README.md`, `relatorios/README.md`, comentários do compose,
    do `.env.example` e do script do PostgreSQL.
- **Verificado:**
  - testes no PC: ponte 12 e cadastro 7, passando (a ponte já não precisa do Faker);
  - `docker compose config` válido. A imagem da API construída da cópia saiu idêntica à anterior (o Compose nem
    recriou o contêiner). A ponte foi reconstruída, e as duas recriadas estão no ar;
  - ponta a ponta: um alerta de temperatura de teste, publicado no MQTT com o usuário `hub`, chegou ao PostgreSQL
    (201 no aviso, 200 no encerramento, residente do quarto 102 deduzido). Foi apagado depois pela API (204), e o
    banco voltou aos 24 alertas do ensaio;
  - os MER gerados pelo `gerar_mer.py` novo saíram idênticos aos de antes;
  - relatório: 88 páginas, sem erros, sem referência indefinida e sem *overfull*; verificadores como antes;
    paginação da Seção 12 conferida na imagem.
- **Pendente no repositório de Fundamentos:** o Concluído de lá ainda diz que o projeto usa aquele repositório como
  submódulo. Não foi mexido (o repositório de lá não muda a partir daqui sem pedido).
- Sem commit (o usuário não pediu).

### 2026-12-07 — Seção 12 do relatório do Q2 detalhada (banco relacional e interface)

- **Pedido:** o usuário perguntou por que os outros diagramas do banco (arquitetura, MER do SQLite) não estavam no
  relatório e pediu a seção tão detalhada quanto o resto.
- **Diagramas novos** em `Q2/latex/diagramas/`:
  - `banco_arquitetura`: contêineres, volumes, protocolos e credenciais. Substitui o `banco_fluxo`, apagado;
  - `banco_alerta_estados`: o ciclo de vida do alerta e quem muda cada estado;
  - `banco_sequencia`: uma queda do hub ao PostgreSQL e o atendimento;
  - `mer_sqlite`: a fila de cada quarto na ponte, gerada pelo `gerar_mer.py` como o `mer_postgres`.
- **Seção 12 reescrita** (páginas 60–71, 6 figuras, 11 tabelas):
  - os três bancos da central;
  - a arquitetura: serviços, camadas da API, ordem de subida e cada ligação;
  - o modelo e as regras de integridade do DDL;
  - o ciclo de vida do alerta: encerrado é final, os 409, o residente deduzido;
  - a API: convenções, todas as rotas, os papéis e a conferência da chave;
  - a ponte: a tradução dos tópicos, o SQLite, o caminho de uma mensagem e a decisão por resposta;
  - o painel: cada quadro e a rota equivalente;
  - a verificação: os testes, o ensaio e os 11 alertas um por um, tirados do PostgreSQL ainda no ar;
  - as limitações.
- **Conferido no código, e não só nos documentos:**
  - o papel de cada rota (`autenticacao.py`): a resolução de alerta pede a chave de administração, embora o
    `docs/api.md` do submódulo diga "consulta" (anotado nas pendências de lá, sem commit);
  - o *pool* (até 5 conexões), os `CHECK` e os índices do DDL;
  - a decisão do `envio.py` e o intervalo de 2 s da ponte;
  - a ACL do usuário `ponte` e as consultas do painel;
  - os testes do cadastro usam uma API falsa.
- **Defeitos achados na imagem e corrigidos:**
  - na arquitetura, o rótulo "chave do controlador" cobria as caixas; nos estados, o da resolução encostava nelas.
    As caixas foram afastadas;
  - no MER do SQLite, `leitura` e `alerta` se sobrepunham, porque este relatório é em 12pt e o de Fundamentos em
    10pt. O `gerar_mer.py` daqui ganhou posições próprias; o submódulo não mudou;
  - tabelas mais largas que a página: colunas ajustadas e os tópicos escritos a partir de `.../`;
  - páginas meio vazias antes de figuras e tabelas `[H]`: ordem do texto e tabelas mais baixas, medindo o espaço
    livre com `\pagegoal` − `\pagetotal`.
- **Verificado:**
  - `pdflatex` duas vezes: 88 páginas, sem erros, sem referência indefinida e sem *overfull*;
  - verificadores: parágrafo cortado só nas 4 suspeitas antigas, que são células de tabela; nenhum float colado no
    texto;
  - páginas 60–71 conferidas na imagem;
  - testes da ponte (12) e do cadastro (7) rodados de novo, todos passando;
  - o `gerar_mer.py` roda sem aviso, e o `mer_postgres.tex` não mudou.
- **Docs:**
  - `relatorios/README.md`: o conteúdo, as páginas e os MER;
  - `pendencias.md`: o item do Q2 e os números de figura e tabela que mudaram (o painel de alertas agora é a
    Figura 42);
  - o comentário do `main.tex`.
- Sem commit (o usuário não pediu).

### 2026-12-07 — Figura 34 (painel "Quartos") refeita com dados novos

- **Pedido:** atualizar a captura do painel "Quartos" no relatório, como a do painel de alertas.
- **Simulador:** o comando `t` publicava o alerta de 29,4 °C, mas a série de temperatura ficava presa em
  19–26 °C, e o gráfico contradizia o alerta. Agora `t` aquece o quarto (28,6–30,2 °C) e `r` o deixa esfriar
  0,3 °C por leitura. Conferido com um publicador falso: acima de 28 °C enquanto quente; de volta a ~26 °C depois.
- **Roteiro** (simulador no quarto101 por 45 min, em segundo plano, com temperatura a cada 5 s e pulseira a cada
  60 s): queda cancelada, pedido de ajuda em aberto, saída noturna e temperatura alta resolvidas pelo hub.
- **Painel "Quartos":** o primeiro print mostrou a tabela de alertas cortando a 7ª linha (a queda com a P(queda))
  e o eixo da bateria repetindo valores (4,10 V duas vezes). A tabela subiu de 8 para 10 linhas de grade e a
  bateria ganhou 3 casas decimais. Conferido no navegador como `visitante` antes do segundo print.
- **Relatório:** o segundo print entrou como Figura 34, com a legenda nova; a mensagem do notificador da Seção 11.2
  passou a ser a da queda da figura (07/12 18:36:38, P = 0,94); a tabela da central cita os dois painéis. 80
  páginas, sem erros, sem *overfull* nem parágrafo cortado.
- **MER (Figura 37), apontado pelo usuário:** a seta `pulseira` → `idoso` passava por cima da tabela `alerta`. O
  relatório passou a usar `diagramas/mer_postgres.tex`, gerado por `Q2/latex/gerar_mer.py`: ele importa o gerador do
  submódulo (mesmas posições, mesma leitura do DDL) e só acrescenta um caminho para essa seta, que sai pela direita
  da pulseira, sobe pelo vão entre `alerta` e `historico_quarto` e entra em `idoso` pela esquerda. O submódulo não
  mudou; o MER gerado difere do de lá só nessa linha (conferido com `diff`). O relatório do repositório de
  Fundamentos tem o mesmo defeito (pendências, Central). Conferido na imagem da página; o relatório também deixou
  de depender do submódulo para compilar.
- **Simulador parado** a pedido do usuário (a tarefa em segundo plano e o processo do simulador).

### 2026-12-07 — banco relacional na central e no relatório (pedido do professor)

- **Pedido:** a avaliação do Q2 pediu os resultados do banco de dados e da interface. O banco relacional estava no
  repositório do trabalho de Fundamentos de Software (PostgreSQL, API Flask, controladores simulados), sem ligação
  com o sistema. Avaliado: coerente com o protocolo, bem testado; as melhorias listadas em `pendencias.md` (Central)
  não bloqueiam a integração. O usuário escolheu submódulo, painel no Grafana e entrega na semana que vem.
- **Feito:**
  - submódulo `interface/banco` (commit `ab4fcf2` daquele repositório, sem mudança nele);
  - **central:** serviços `postgres` (DDL do submódulo + papel `grafana_leitura`), `api` (em `127.0.0.1:5001`, porque
    o compose de Fundamentos usa a 5000), `ponte` e `banco-cadastro`; usuário `ponte` no broker; variáveis novas no
    `.env.example` e, com valores aleatórios, no `.env` local; `.dockerignore` para o contexto da ponte;
  - **ponte** (`interface/ponte/ponte.py`): reaproveita `hub/banco_local.py` e `hub/envio.py` do submódulo; um
    SQLite por quarto; mapeamento puro testável; deduplicação de leituras repetidas e retidas;
  - **cadastro** (`interface/banco_central/cadastro.py`): a pulseira real (`PULSEIRA_REAL=471180`) entregue a um
    residente do `quarto101`;
  - **Grafana:** fonte PostgreSQL e painel "Alertas e atendimentos" (8 quadros, SQL dos relatórios da API);
  - **simulador:** o `seq` da pulseira começa aleatório, como no firmware, para duas rodadas não repetirem o `id`
    da queda;
  - **docs:** arquitetura, protocolo, decisões, roadmap, `CLAUDE.md`, `interface/README.md` (seção 8),
    pendências;
  - **relatório:** Seção 12 nova, diagramas da arquitetura e do fluxo da ponte, resumo, tabela da central,
    Tabela 27, conclusões, Apêndice D.
- **Verificado:**
  - testes no PC: ponte 12 e cadastro 7, todos passando; dois erros plantados na ponte (sem deduplicação; sem
    tirar a pulseira da `origem`) pegos; testes do submódulo: 125 passaram, e os 64 de integração foram pulados
    (pedem um PostgreSQL próprio);
  - central em Docker com o simulador (detalhes em `pendencias.md`, Concluído): rodada normal, API parada, ponte
    parada, atendimento pela API e painel; o PostgreSQL bateu com a fila da ponte (11 alertas, 21 leituras);
  - os exemplos HTTPie do `interface/README.md` rodados: sem terminal, o HTTPie leu a entrada padrão e trocou o GET
    por POST (403 com a chave de consulta); os exemplos ganharam `--ignore-stdin`;
  - relatório: `pdflatex` duas vezes, 80 páginas, sem erros, sem referência indefinida e sem *overfull*; nenhum
    parágrafo cortado (as 4 suspeitas do verificador são células de tabela); páginas novas conferidas na imagem.
- **Segunda rodada, para o painel:** dois simuladores ao mesmo tempo, `quarto101` com a pulseira `a1b2c3` e
  `quarto102` com a `d4e5f6`. O `simulador.py` ganhou a opção `--pulseira`: com a pulseira fixa, as quedas do 102
  sairiam com a pulseira do residente do 101. Resultado: 15 mensagens de alerta, nenhuma rejeitada pela ponte; dois
  atendimentos pela API (a queda do 101 e a ajuda do 102, por dois cuidadores); a última queda do 102 ficou em aberto
  para a captura. A legenda da Figura 39 e o texto dos resultados citam as duas rodadas.
- **Captura do painel:** o usuário mandou o print, que entrou como `imagens/grafana_alertas.png` (Figura 39). Ele
  mostrou três defeitos do painel, corrigidos depois do print:
  - a mensagem de tabela vazia ("nenhum alerta…") aparecia em cada célula sem valor, porque o Grafana aplica o
    `noValue` célula a célula; virou um traço;
  - o gráfico de barras escrevia "0" nos trechos zerados (agora nulos, com `NULLIF`);
  - o eixo de valores repetia números (0 0 1 1 1…); foi escondido, porque os números já vão nas barras.

  O Grafana recarregou o painel sozinho (versão 2), e as consultas rodam. O print na figura é o de antes da
  correção.
- **Segundo print do usuário:** as três correções apareceram, mas o gráfico de barras perdeu os nomes dos tipos: o
  `axisPlacement: hidden` dos *defaults* valia também para o campo do eixo das categorias. Um *override* no campo
  `tipo` devolve o eixo (versão 3 no Grafana). Conferido no navegador, como `visitante`: os tipos aparecem, sem os
  zeros e sem o eixo de valores. O terceiro print do usuário, com o painel corrigido, substituiu a Figura 39;
  relatório recompilado: 80 páginas, sem erros nem *overfull*, sem quadro vazio; a página conferida na imagem.
- **Não verificado:** uma queda da pulseira real chegando ao banco.

### 2026-12-07 — as duas PCBs passaram no `hwtest`; relatório fechado

- **Informado pelo usuário:** o `hwtest` rodou nas duas placas montadas, e as duas passaram. A foto do serial do
  ESP-NOW não vai entrar no relatório.
- **Relatório do Q2:**
  - Seção 12: a linha "PCB montada" da Tabela 27 e o parágrafo (agora "Placas montadas") dizem que as duas
    placas passaram em todos os itens, o PIR incluído; o ajuste do PIR para o quarto fica para depois;
  - Seções 8 e 14 e o resumo: "as duas placas" passaram no teste;
  - o bloco comentado da foto `serial_espnow` (Seção 9) e a linha dela no topo do `main.tex` foram apagados.
- **Docs:** em `pendencias.md`, a montagem e o teste da PCB foram para "Concluído", com um item novo para o que o
  `hwtest` não cobriu (ajuste do PIR, ruído do LM35 com o CAN, firmwares de verdade nas PCBs); a fiação de
  bancada com os pinos novos foi dispensada; no Q2 falta só a revisão do grupo. A etapa atual aqui, o
  `hardware/placas/v1/README.md` e o `relatorios/README.md` foram atualizados.
- **Interpretação registrada:** "ambas passaram" foi lido como os 8 itens OK nas duas placas, o PIR incluído.
- **Verificado:** `pdflatex` duas vezes, sem erros, sem referência indefinida, sem *overfull* e sem quadro de
  foto vazio; nenhum parágrafo cortado por figura ou tabela.

### 2026-12-07 — relatório do Q2: revisão de completude

- **Pedido:** garantir que o relatório está completo antes de o grupo calibrar o PIR.
- **Enunciado:** o Q2 pede sensores, condicionamento, a rede CAN, a interface sem fio e a placa; o relatório tem
  uma seção para cada (4, 5, 8, 9 e 6).
- **O que estava atrasado e entrou** (do que foi feito depois de 17/11):
  - **Seção 7:** o projeto `firmware/hwtest` na organização do firmware, e o `hwtest_checks` (81) e o
    `visitante.py` (10) na tabela de testes;
  - **Seção 8:** o eco do CAN pelo WCMCU-230 confirmado na PCB montada;
  - **Seção 11:** o "sem leitura" do estado atual (desde 23/11), o painel conferido com o hub de verdade em 24/11
    e o usuário de leitura do Grafana;
  - **Seção 12:** a linha "PCB montada" na Tabela 27 e o parágrafo "Placa montada" (o 5 V que faltava, as peças
    aprovadas, o PIR pendente);
  - **Seção 13:** as placas do protótipo têm todas as peças; a conta de custo considera só as de cada função;
  - **Seção 14:** a linha "PCB única" e o primeiro próximo passo;
  - **Apêndice D:** o comando do `hwtest` e os testes do `hwtest_checks` e da central.
- **Verificado:**
  - todos os testes rodados de novo: regras 87, `hub_config` 60, `fall_pipeline` 885, `signal_proc` 25,
    `button_gesture` 42, `report` 28, `hwtest_checks` 81, notificador 22, `visitante` 10 e demo 26, todos
    passando, com os números iguais aos do relatório;
  - `pdflatex` duas vezes: 75 páginas, sem erros, sem referência indefinida, sem *overfull* (a linha nova da
    Tabela 15 alargou a tabela, e o nome dela foi encurtado), sem quadro de foto vazio e sem `??`;
  - nenhum parágrafo cortado por figura ou tabela (as duas verificações; as 4 suspeitas do PDF são células de
    tabela); as páginas novas conferidas na imagem.
- **Falta:** o PIR calibrado (e a segunda placa, se o teste foi numa só), a foto `serial_espnow` se o grupo
  quiser, e a revisão do grupo.

### 2026-12-07 — `hwtest`: o aviso do *task watchdog* (defeito do teste, não da placa)

- **O que o usuário viu** gravando o `hwtest` na PCB: a cada 5 s, `task_wdt: ... IDLE0 (CPU 0)`, com a task
  `can_test` rodando no núcleo 0 e o *backtrace* no `vTaskDelay` dela.
- **Causa:** o tick do FreeRTOS é de 10 ms (`CONFIG_FREERTOS_HZ=100`, como no hub e na pulseira) e o
  `pdMS_TO_TICKS` arredonda para baixo. Os 5 ms do CAN rápido (tecla `c`) e da leitura das entradas viravam
  `vTaskDelay(0)`: a task não dormia, e a tarefa ociosa do núcleo não rodava. Como o `hwtest` não tem pânico no
  *watchdog*, a placa seguia, mas o CAN rápido não ficava em 200 quadros/s, e as tasks de prioridade menor no
  mesmo núcleo (o painel) podiam ficar sem tempo.
- **Correção:** a leitura das entradas a cada 10 ms (o menor tempo de estabilização é o do botão, 30 ms) e o CAN
  rápido com 2 quadros a cada 10 ms (os mesmos 200 quadros/s do painel e do README). Três `_Static_assert` fazem o
  build falhar se um período ficar menor que um tick ou se a conta deixar de dar 200 quadros/s.
- **O hub e a pulseira não têm o defeito:** as esperas calculadas em tempo de execução já somam um tick, e a menor
  constante é de 10 ms (`LM35_SAMPLE_GAP_MS`).
- **Verificado:** build sem avisos (73 % da partição livre); com a leitura de volta a 5 ms, o build falha no
  `_Static_assert` com a mensagem certa. **Não verificado na placa:** falta o usuário gravar de novo e ver o aviso
  sumir com o CAN rápido ligado.
- **Depois, na placa (relato do usuário):** o `hwtest` deu OK em tudo menos no LM35 e no PIR, os dois alimentados
  pelo 5 V da USB-C da PCB. O 5 V não chegava; resolvido, o LM35 passou. O PIR ainda precisa de calibração
  (trimpots Tx e Sx do HC-SR501), passada ao usuário com o procedimento.
- **Correção no `hardware/README.md`:** ele dizia que os trimpots do PIR ficam virados para a placa e que era
  preciso tirar o módulo para ajustar. O usuário corrigiu: eles ficam virados para fora da placa, de propósito,
  para regular com o módulo no lugar.

### 2026-12-07 — relatório do Q2 atualizado com o ensaio de 24/11 e o Telegram

- **Pedido:** o que falta para pôr no relatório. O texto que dependia só de resultados já obtidos foi atualizado:
  - **resumo:** a pulseira chegou ao hub por ESP-NOW e o hub à central; o alerta chega ao celular em 1,43 s;
  - **11.2 (notificador):** o bot funciona, com as três quedas e a latência medida (RNF04). O bloco da foto
    `telegram_alerta` continua comentado, com a nota de que falta só o print;
  - **12 (verificação):** duas linhas novas na Tabela 27 ("Notificação no celular" e "Duas placas por ESP-NOW"),
    um parágrafo para cada, e o teste da placa montada no começo do plano, com um parágrafo sobre o `hwtest`;
  - **14 (conclusões):** a situação e a Tabela 30 com a interface sem fio funcionando entre duas placas e a
    notificação no celular; o primeiro próximo passo virou a PCB montada e uma queda pela pulseira até o celular;
  - **09:** o comentário da foto `serial_espnow` diz que falta só a foto e o que o log mostra.
- **Verificado:** `pdflatex` duas vezes, 72 páginas, sem erros, sem referência indefinida e sem *overfull*. A
  primeira versão da linha nova deixou a Tabela 28 alta demais para a página (41 pt); ela foi encurtada e o
  detalhe foi para o parágrafo. Resumo, Seção 12 e conclusões conferidos na imagem.
- **Depois, no mesmo dia, a pedido do usuário:**
  - **Telegram:** em vez de um print do alerta, dois: o perfil do bot e uma conversa com os alertas. A Seção 11.2
    ganhou um parágrafo sobre o bot (o que o perfil diz, onde ficam a identidade e o *token*, grupo para a
    equipe) e uma figura com duas subfiguras (`telegram_perfil`, `telegram_conversa`);
  - **PCB montada:** as duas placas já estão soldadas (relato do usuário; ainda sem teste). A Seção 6 ganhou um
    parágrafo e a figura `pcb_montada`, e as conclusões dizem "fabricada e montada; falta conferir as soldas";
  - **capa:** a data passou a `\today`, e os docentes (Wesley Beccaro e Marco Isaías Alayo Chávez) entraram na
    contracapa;
  - o quadro provisório de foto escreve o nome do arquivo em letra menor, porque nas subfiguras estreitas ele
    passava da borda;
  - `firmware/hwtest/README.md`: uma seção para a placa montada só com as peças de uma função (quais itens
    importam no hub e na pulseira).
- **Verificado:** `pdflatex` duas vezes, 73 páginas, sem erros, sem referência indefinida e sem *overfull*; a
  capa e a contracapa mostram "7 de dezembro de 2026" e os docentes; as páginas com os quadros das fotos
  conferidas na imagem.
- **Print do perfil do bot:** entrou como `imagens/telegram_perfil.png` (513 × 1027). Ele mostra a bio (o
  "sobre"), não a descrição longa, então o texto e a legenda passaram a dizer "bio" e a explicar a descrição à
  parte. Recompilado: 73 páginas, sem erros nem *overfull*; a página conferida na imagem.
- **Print da conversa:** veio em WebP, que o `pdflatex` não lê, e foi convertido para
  `imagens/telegram_conversa.png` (1060 × 1162) com o Pillow. Ele mostra a descrição do bot no topo e cinco
  alertas de uma rodada do simulador em 07/12 (pulseira sem sinal, temperatura, banheiro, saída noturna e
  queda). As duas subfiguras passaram a larguras diferentes (0,33 e 0,60 da linha) para ficarem da mesma altura,
  e o texto da 11.2 cita a descrição e os cinco alertas. Recompilado: 73 páginas, sem erros nem *overfull*; a
  página conferida na imagem.
- **Falta (com o grupo):** a foto `pcb_montada` (e a `serial_espnow`, se quiserem), o `hwtest` nas duas placas e
  a revisão do grupo.
- **Listas atualizadas:** em `pendencias.md`, o Q2 (73 páginas, as fotos que faltam) e a apresentação (o que do
  plano ficou pronto e o que falta); em `relatorios/README.md`, as páginas, as fotos e a capa.
- **Foto da placa montada:** o grupo mandou a foto de uma placa; as duas são iguais e levam **todas** as peças
  (não uma montagem por função, como o texto supunha). Recortada das margens de mesa e salva como
  `imagens/pcb_montada.jpg` (1800 × 1208). O parágrafo e a legenda da Seção 6 passaram a dizer isso e a nomear as
  peças (o LM35 conferido num recorte ampliado: é o U2, deitado). Com a foto, a Figura 19 (a placa do semestre 1)
  não cabia mais na mesma página e deixava meia página em branco: a 18 foi a 0,8 da linha, a 19 a 0,6, e a
  legenda encurtou. O `hwtest/README.md` diz que os 8 itens valem nas duas placas. Recompilado: 73 páginas, sem
  erros nem *overfull*; a página conferida na imagem.
- **Parágrafo cortado pela foto (apontado pelo usuário):** as Figuras 17 e 18 eram as duas únicas do relatório em
  `[tbp]` (as outras 71 já eram `[H]`); a 18 flutuou para o topo da página seguinte, no meio do parágrafo "Da PCB do
  primeiro semestre à v1". As duas passaram a `[H]`. A Figura 19 então ficava sozinha numa página, com meia
  página em branco: foi a 0,4 da linha e coube no fim da página 32.
  - **Procura no relatório todo:**
    - no fonte: nenhuma figura ou tabela escrita colada num parágrafo, sem linha em branco em volta (um script
      que acusou um caso plantado de propósito);
    - no PDF: um script que acusa a página cuja primeira linha de texto corrido continua uma frase depois de uma
      legenda. Ele acusou o corte recriado num PDF de teste (as duas figuras de volta em `[tbp]`) e, no PDF
      final, só 4 células longas de tabela (Tabelas 3, 7, 15 e 31), conferidas na imagem: nenhum parágrafo
      cortado.
  - Recompilado: 73 páginas, sem erros, sem referência indefinida e sem *overfull*.

### 2026-12-02 — registro do ensaio do Q3 (24/11), que tinha ficado de fora

- **O que aconteceu em 2026-11-24** (duas DevKits sem a PCB; o hub com o perfil de demonstração, só com o PIR):
  - o hub conectou ao Wi-Fi e ao MQTT da central em Docker (relato do usuário);
  - a pulseira, de início sem o MPU-6050, achou o hub: o log do hub mostrou o PING (relato do usuário);
  - no InfluxDB: a pulseira `471180` online, um `pulseira_offline` aberto e resolvido quando ela voltou e, com o
    MPU ligado (12:38 a 12:43), os heartbeats;
  - desligada a pulseira, o hub publicou o `offline` às 12:43:47, 91 s depois da última mensagem (a regra é 90 s).
    O painel ainda mostrava "Online" porque foi olhado antes desse prazo.
- **Não visto:** uma queda pelo ESP-NOW até a central, o resumo `pulseira/<id>` a cada 5 min e o painel caindo para
  "sem leitura" com o hub desligado.
- **Corrigido agora:** a etapa atual e o Q3 aqui, e os itens do Q3, do hub e da pulseira em `pendencias.md`, que
  ainda diziam "falta o ensaio" e "nada verificado em bancada".
- **Q3 concluído:** o usuário confirmou que a apresentação de 24/11 aconteceu; o item foi para "Concluído" em
  `pendencias.md`, e `relatorios/README.md` marca o Q3 como apresentado. A foto do serial do ESP-NOW para o Q2
  deixou de depender de uma segunda placa.
- **Plano do grupo:** fechar até 06/12 o que der da lista e montar a apresentação na semana de 07/12. Ela entrou
  como item em "Entregas da disciplina", sem prazo nem enunciado ainda.

### 2026-12-02 — primeiro alerta real no Telegram

- **Feito:** com a central em Docker, o usuário publicou uma queda pelo simulador às 15:30:18, e ela chegou ao
  celular pelo bot "Alerta Quarto". O celular mostra só "15:30".
- **Verificado no log do notificador:** recebeu o alerta às 18:30:18,655 UTC (15:30:18,655 local) e formatou a
  mensagem; nenhuma linha "Telegram falhou", então o envio passou na primeira tentativa.
- **Latência:** o celular não mostra os segundos, então o usuário repetiu com um cronômetro, do ENTER no simulador
  à notificação no celular: **1,43 s** (uma medição; meta do RNF04 ≤ 5 s). Nesse teste, mais duas quedas (15:32:57
  e 15:33:39) passaram pelo notificador, também na primeira tentativa.
- O item "Bot do Telegram" foi para "Concluído" em `pendencias.md`. A foto do alerta para o Q2
  (`imagens/telegram_alerta`) pode ser tirada agora.

### 2026-12-02 — bot do Telegram configurado no `.env`

- **Feito:**
  - o usuário criou o bot "Alerta Quarto" (`@alerta_quarto_bot`) no @BotFather e pôs o token no `interface/.env`;
  - depois de ele iniciar a conversa com o bot, o `chat_id` dessa conversa particular foi lido pelo `getUpdates`
    e gravado em `TELEGRAM_CHAT_ID`. O `.env` é ignorado pelo git.
  - a identidade do bot ficou versionada em `interface/notificador/bot/README.md`: nome, usuário, a descrição
    (497 de 512 caracteres, contados em UTF-16 como o Telegram) e o "sobre" (110 de 120), já aplicados pelo
    usuário no BotFather, mais o prompt da foto de perfil e como mandar a um grupo. A foto gerada por IA
    (`foto-perfil.jpg`, 2048×2048) está na pasta;
  - o `interface/README.md`, seção 3, aponta para essa pasta.
- **Verificado:** só a API: o `getMe` responde com o bot e o `getUpdates` mostra a conversa.
- **Não verificado:** um alerta de verdade chegando ao celular e a latência. O Docker Desktop estava desligado, então
  o notificador não foi recriado com o `.env` novo.

### 2026-11-27 — usuário de leitura do Grafana criado a cada `docker compose up`

- **Pedido:** que a central já suba com um usuário `visitante`, de senha `visitante`, só de leitura.
- **Feito:**
  - **o script:** `interface/grafana/visitante.py`, sem dependências. Ele espera o `/api/health`, procura o
    usuário, cria-o ou volta a senha à do `.env`, e fixa o papel Viewer (de volta à organização, se tiver saído). Ele
    se recusa a mexer no admin;
  - **o serviço:** `grafana-visitante`, no `docker-compose.yml`, com a imagem `python:3.12-slim` e
    `restart: "no"`. Ele roda a cada `up` e termina;
  - **configuração e documentação:**
    - `GRAFANA_VISITANTE_USER` e `GRAFANA_VISITANTE_PASSWORD` no `.env.example`, com o padrão
      `visitante`/`visitante` no compose, então o `.env` atual funciona sem mudança;
    - o `interface/README.md`, o `CLAUDE.md`, a `arquitetura.md` e o `decisoes.md`.
- **Verificado:**
  - `test_visitante.py`, 10 testes com uma API falsa: cria, atualiza, volta à organização, recusa o admin e a
    senha vazia, e espera o Grafana. Um erro plantado (sem a proteção do admin) foi pego;
  - **na central em Docker:**
    - o primeiro `up` deu "criado", e o segundo, "atualizado". Os outros cinco serviços continuaram rodando;
    - entrando como `visitante`/`visitante`, o papel é Viewer e não é admin do servidor;
    - o painel "Quartos" abre (200), criar uma pasta é recusado (403), e uma senha errada também (401).

### 2026-11-27 — teste de hardware da PCB (`firmware/hwtest`) e a correção do modo bancada do CAN

- **Pedido:** a PCB termina de ser soldada amanhã. Testar todos os sensores com uma gravação só, pela serial, sem
  compilar os dois firmwares nem esperar o processamento de sinal e o Grafana.
- **O que a placa tem ligado** (conferido nas redes do `.kicad_pcb`):
  - LM35 → LM358 → RC no GPIO 4 (TP4);
  - MPU-6050 no J5 (1/2, INT 17);
  - PIR no J2 (8, por R4);
  - portas no J3/J4 (11/12) e botão (18);
  - transceptor CAN WCMCU-230 no J1 (13/14), com o barramento no J7.

  As portas 3 e 4, a expansão e a bateria não têm trilha. O 5 V do LM35, do LM358 e do PIR vem da USB-C da PCB:
  o D1 impede que a USB da DevKit alimente esse lado.
- **Feito:**
  - **`firmware/hwtest/`**, um projeto novo:
    - um binário sem rede, com o painel na serial redesenhado a cada segundo;
    - um item por peça: LM35 (mV, °C, ruído em 10 s), PIR (depois de 1 min de aquecimento), portas, botão,
      MPU-6050 (taxa, \|a\|, eixos), INT (pulsos/s, com o *data ready* ligado pelo teste) e CAN (eco);
    - o LED com o resumo;
    - as teclas `c` (CAN a 200 quadros/s, para o ruído do LM35), `i` (I²C), `r`, `p` e `h`;
    - os avisos dos drivers vão para uma área do painel.

    Ele reaproveita o `mpu6050` da pulseira, o `can` e o `indicators` comuns e as constantes de `lm35.h`,
    `hcsr501.h` e `reedswitch.h` por *include*, sem copiar nada. O julgamento fica no componente puro
    `hwtest_checks`, com testes no PC;
  - **correção:**
    - **o erro:** o modo bancada do CAN **não** tem *loopback* interno no ESP32-S3. O `twai_ll_set_mode` só liga
      o *self test*, e a autorrecepção relê o quadro pelo pino RX, que o driver liga ao pino com pull-up. Sem
      transceptor, nada volta;
    - **onde estava:** a afirmação de 23/11 ("dispensa o transceptor", e o quadro CAN de volta no log da
      demonstração), o perfil de demonstração do hub, o README do hub, o roteiro do Q3, o `protocolo.md`, a
      ajuda do `Kconfig` e a Seção 8 do relatório do Q2. Tudo corrigido;
  - **documentação:** README do `hwtest`, `CLAUDE.md`, README da raiz, `arquitetura.md`, `decisoes.md` e
    `pendencias.md`.
- **Verificado:**
  - build do `hwtest` sem avisos (286 KB, 73 % da partição livre);
  - testes de host do `hwtest_checks`: 81 verificações. Um erro plantado ("basta um nível") foi pego por 3 delas;
  - hub e pulseira compilam sem avisos depois da mudança no `Kconfig` do CAN;
  - relatório do Q2 recompilado (depois que o leitor que travava o `main.pdf` foi fechado): 72 páginas, sem
    referências indefinidas nem *overfull*. O texto novo da Seção 8 foi conferido no PDF com o `pdftotext`.

  **Nada rodou na placa:** o teste de hardware e a correção do CAN se confirmam com a PCB soldada.

### 2026-11-24 — READMEs: como parar a central e onde ficam os menus do hub

- **Pedido:** o `interface/README.md` ensinava a subir a central, mas não a parar.
- **Feito:**
  - **`interface/README.md`:** subseção "Parar a central", com:
    - `down`, `stop`/`start`, `restart` de um serviço e `down -v` (o único que apaga dados);
    - fechar o Docker Desktop depois;
    - o efeito do `restart: unless-stopped`;
    - como sair do log;
  - **`firmware/room/README.md`:** os menus do hub (Wi-Fi, MQTT, ESP-NOW, PCB) ficam dentro de **Component
    config** no `menuconfig`, o que o README não dizia.
- **Verificado:** só documentação. A posição dos menus foi conferida no `kconfig_menus.json` do build de
  demonstração.

### 2026-11-23 — commits com o e-mail privado do GitHub, e o push

- **Pedido:** fazer os commits e o push.
- **Achado antes do envio:**
  - o repositório do GitHub é público;
  - os commits tinham o Gmail pessoal como autor e committer;
  - o GitHub já tinha os 33 commits até "aulas/ fora do histórico", enviados num push feito fora destas sessões.
- **Decisão do usuário:** reescrever os 35 commits com o noreply do GitHub e substituir o histórico de lá
  (*force push*).
- **Feito:**
  - cópia de segurança (*bundle* com todas as referências, conferido) no scratchpad da sessão;
  - `git filter-branch --env-filter`, para trocar o e-mail de autor e committer;
  - uma segunda passada (`--msg-filter`) para as mensagens que citavam hashes;
  - as citações nos documentos trocadas:
    - `14f70f3` → `746ced7`;
    - `6670531` → `54ce6b7`;
    - `21cb342` → `e6379cd`;
    - `c8b0ed9` → `604a13c`;
  - o noreply configurado no `git config` do repositório.

  O diário do dia 18 mostra agora, à direita, os hashes desta reescrita.
- **Verificado:**
  - 70 campos de e-mail, todos com o noreply;
  - a árvore final igual à de antes (`252b25a…`);
  - os hashes citados nas mensagens existem no histórico novo;
  - `git fsck` sem erros;
  - nenhum dos 8 valores reais do `.env` e dos `sdkconfig` em commit algum. A busca foi conferida com um texto
    de controle.

### 2026-11-23 — painel "Quartos": o estado atual é só o da conexão atual do hub

- **Pedido:** o Grafana mostrava a pulseira "Online" e o estado dos sensores sem nada conectado. Corrigir o painel.
- **Causa** (consultada no InfluxDB):
  - os últimos pontos de tudo eram da rodada do simulador de 17/11, às 21:52–21:53 (pulseira `a1b2c3`, a do
    simulador);
  - os painéis do topo pegavam o último valor dos 30 dias, sem olhar a idade;
  - o hub aparecia "Offline" por causa do Last Will. A pulseira continuava "Online": quem publica o estado dela é
    o hub, e o hub tinha sumido.

  Na demonstração, isso mostraria a pulseira do simulador e duas portas que o hub de demonstração não tem.
- **Feito** (`interface/grafana/dashboards/quartos.json`):
  - presença, portas, pulseira e temperatura do topo só valem depois do `status` "online" que segue o último
    "offline", com 5 s de folga;
  - a temperatura também só vale se chegou nos últimos 15 min;
  - com o hub offline, os quatro mostram "sem leitura", o que também vale para o hub e a presença sem dado
    nenhum;
  - decisão em `decisoes.md`; o limite dos 30 dias foi para as pendências.
- **Verificado:**
  - 13 casos com dados sintéticos rodados no InfluxDB do Docker, com a mesma consulta e só a origem dos dados
    trocada:
    - nova conexão;
    - temperatura recente e velha;
    - hub offline;
    - sem status;
    - sem queda;
    - a folga de 5 s;
  - os testes pegaram dois erros plantados: sem o filtro da conexão, 6 falhas; sem a folga, 1;
  - nos dados reais, as quatro consultas voltam vazias;
  - o Grafana recarregado devolve o painel novo e executa as cinco consultas sem erro, com o hub "Offline" e o
    resto "sem leitura". A tela não foi capturada.

  Falta conferir com o hub de verdade conectando.

### 2026-11-23 — demonstração do Q3 preparada: pulseira → ESP-NOW → hub só com o PIR → central

- **Pedido:** mostrar no Q3 (24/11) a comunicação sem fio com os sensores, sem a PCB (ainda não soldada). São
  duas DevKits: a pulseira só com o MPU-6050, e o hub só com o PIR, sem erro pela falta dos outros sensores.
  Também verificar o que faltava implementar.
- **O que a verificação do código mostrou:** funcionalmente, nada faltava.
  - O menu "Room hub: sensors" já declara o LM35 e as portas ausentes.
  - O CAN em modo bancada dispensa o transceptor. (**Errado**, corrigido em 2026-11-27: no ESP32-S3, o nó relê os
    próprios quadros pelo transceptor; sem ele, sai um aviso, e o CAN fica de fora.)
  - A pulseira acha o canal do hub sozinha.
  - O botão solto fica em repouso pelo pull-up interno.

  O risco é ser a primeira vez em placa: o hub nunca foi gravado, e o ESP-NOW entre as duas e o hub na central
  em Docker nunca rodaram.
- **Feito:**
  - **hub:**
    - linha `hub MAC …` no boot (o README já dizia que ela existia);
    - `PING from <id>` e `heartbeat from <id>: rssi …, activity …` no log, para a recepção aparecer no monitor
      entre uma queda e outra;
  - **perfil** `firmware/room/sdkconfig.demo.defaults`: só o PIR, o LM35 e as duas portas ausentes, CAN em
    autoteste. A pulseira usa o perfil de demonstração dela em `build/dupla`, com o MAC do hub no `menuconfig`;
  - **Grafana:** "sem leitura" no lugar de "No data" nos painéis de temperatura, portas e bateria;
  - **documentação:**
    - seções de demonstração nos READMEs do hub e da pulseira, e a rede da demonstração no
      `interface/README.md` (hotspot do PC em 2,4 GHz, `mosquitto_sub` no container);
    - o roteiro em `relatorios/Semestre 2/Projeto 3/Q3/roteiro-demonstracao.md`;
    - o `CLAUDE.md` e o índice dos relatórios;
  - **achado:** sem o país configurado, o Wi-Fi fica nos canais 1–11, e a pulseira não acharia um hub no 12 ou no
    13. Foi para as pendências, depois da apresentação.
- **Verificado:**
  - **builds sem avisos:**
    - hub padrão;
    - hub com o perfil de demonstração, conferido no `sdkconfig` gerado: PIR ligado, LM35 desligado, portas
      `quarto,banheiro`, CAN em autoteste;
    - hub com o perfil e um MAC de pulseira;
    - pulseira com o perfil de demonstração e um MAC de hub (o caminho do ESP-NOW), com a coleta, 921600 baud e 5 s entre quedas no `sdkconfig` gerado;
  - **testes no PC:** regras 87 e `report` 28;
  - **Grafana:** a central subiu, e a API devolveu o painel com o "sem leitura" nos quatro painéis. A tela não foi
    capturada.

  **Nada disso rodou em placa:** falta o ensaio com as duas placas, antes da aula.

### 2026-11-18 — `aulas/` fora do histórico do git

- **Pedido:** tirar a pasta `aulas/` (slides da disciplina) de todos os commits antes do primeiro push.
- **Feito:**
  - **cópia de segurança:** um *bundle* com todas as referências, conferido com `git bundle verify`, no
    scratchpad da sessão;
  - **reescrita:** `git filter-branch --index-filter 'git rm -r --cached --ignore-unmatch aulas'` na `master`.
    Os 32 commits continuam; os 27 a partir do que adicionou `aulas/` ganharam hash novo;
  - **segunda passada (`--msg-filter`):** a única mensagem de commit que citava hashes antigos, a das
    correções da revisão de código, passou a citar os novos;
  - **limpeza:** as referências velhas em `refs/original/` foram apagadas (inclusive uma de uma reescrita
    antiga, de `fix/build-and-naming`), com `reflog expire` e `gc --aggressive --prune=now`. A `.git` caiu de
    129 MB para 55 MB;
  - **citações de hash** no diário e nas pendências trocadas pelas novas:
    - `9a17edd` → `746ced7`;
    - `4262bf5` → `54ce6b7`;
    - `c607918` → `e6379cd`;
    - `75291f9` → `604a13c`.
- **Verificado:**
  - nenhum caminho `aulas/` em commit ou objeto do repositório;
  - a árvore do último commit é a mesma de antes (`a49fb06…`), então o conteúdo não mudou;
  - `git fsck` sem erros, só a `master` como referência, e o remoto `origin` mantido;
  - a pasta `aulas/` continua no disco, fora do git (`.gitignore`).

### 2026-11-18 — remoto do GitHub configurado

- **Pedido:** configurar o repositório remoto em `https://github.com/HenriqueSantiagoUSP/Projeto-2.2.git`.
- **Feito:** `git remote add origin` com esse endereço (branch local `master`). Nada foi enviado.
- **Verificado:**
  - o repositório no GitHub responde e está vazio (`git ls-remote` sem nenhuma referência), então o primeiro
    push não tem histórico remoto para conciliar;
  - no histórico local, nenhum `.env`, `sdkconfig`, senha ou chave;
  - os slides de `aulas/` (16 arquivos) continuam nos commits antigos. A decisão de tirá-los antes do push
    está em `pendencias.md`.

### 2026-11-18 — revisão do relatório do Q2 e correções

- **Pedido:** revisar o relatório inteiro (melhorias, o que falta, o que está bom, se as partes se conectam) e
  dar uma nota; depois, corrigir os itens apontados. Ficaram como estão, por decisão do usuário:
  - "relatório final" na capa (é a convenção da sala: primeira versão do último relatório);
  - as limitações (o que ainda não rodou em placa entra até a última iteração);
  - os itens de prioridade baixa.
- **Revisão:** nota 8,5. Cobertura do enunciado e profundidade técnica fortes. Os descontos foram:
  - a coerência, com trechos desatualizados pelas mudanças recentes;
  - a tipografia dos decimais em fórmula;
  - a evidência medida no hardware novo, que é da entrega final.
- **Feito:**
  - **Resumo:** "0,55 alarme por hora, com 94,3 % das quedas" (o mesmo ponto de operação; antes juntava o
    0,55 com os 95,1 % do critério de no máximo 1 alarme por hora);
  - **decimais em fórmula:**
    - `\usepackage{icomma}`: "144,739" em vez de "144, 739" (Resumo, equações 1, 2, 4 e 5);
    - os coeficientes do filtro: o `\bqCoefs` tinha um `$-$` que, dentro da fórmula, saía como hífen. Agora
      vai com ";" como separador, já que a vírgula é a decimal;
  - **desatualizados:**
    - 5.4: o intervalo entre medições passou a 60 s;
    - 7.3: a temperatura sai quando muda;
    - Tabelas 15 e 27: regras 87, `report` 28, demo 26;
    - Apêndice D: os testes de `button_gesture` e `report`;
    - a temperatura que cruza um limite em RF10, 8.3, 9.3 e na Tabela 22;
    - Tabela 16: medida de novo com `idf.py size`. Hub 994 528 B e DIRAM 32,9 %; pulseira com ESP-NOW (build
      de teste só com o MAC) 962 656 B e 38,2 %; sem hub 385 136 B e 25,2 %;
  - **RNF12** (proteção física, IP42) de volta à Tabela 2: a seção de custo o citava;
  - **12.2:** o ensaio de 17/11, com a placa solta numa almofada. O pipeline rodou na placa, as linhas
    cortadas foram corrigidas, e classificar uma janela levou de 1,5 a 2,5 ms. A linha "Pulseira na placa"
    da Tabela 27 também;
  - **11.3:** o Telegram "com o bot configurado";
  - **Figura 34:** a captura refeita pelo usuário entrou com o mesmo recorte.
- **Verificado:**
  - o script 12 inteiro, com só o `\bqCoefs` mudando, e os renders da PCB restaurados;
  - `pdflatex` sem erros, sem referência indefinida, sem caractere faltando e sem *overfull* (72 páginas);
  - na imagem: o Resumo, as equações, os coeficientes, a Tabela 2, a 12.2 e a Figura 34;
  - no texto do PDF, nenhum decimal com espaço (só listas e referências).

### 2026-11-18 — revisão de código da leva do Q2 e correções

- **Pedido:** revisar (`/code-review`) as mudanças da leva (`54ce6b7..604a13c`) contra o que está decidido e procurar
  defeitos parecidos com o da linha FEAT cortada, que dependem de tempo entre tasks.
- **Revisão:** 15 achados, conferidos no código. Três ficaram sem mudança:
  - a versão do ESP-NOW, que não mudou com o `HELP` de propósito; mudá-la nem resolveria, porque o ACK é da
    camada de rádio;
  - o episódio de queda, que só fecha com cancelamento (decisão registrada);
  - o reenvio de todos os pendentes por rodada, que deixa de importar com as correções de tempo abaixo.
- **Feito:**
  - **pulseira:**
    - **gesto com a fila cheia:** guardava só o tipo, numa vaga só, e era julgado pela hora em que o `comm_task`
      o lia. Agora há uma vaga por gesto, com a hora, sob `portMUX`. Ele é tratado com a fila vazia, depois do
      que veio antes dele (a queda que os dois toques cancelam);
    - **a janela da queda conta da detecção:** o `COMM_EV_FALL` leva a hora em que a `classify_window` decidiu;
      antes, era a hora em que o `comm_task` tirava a queda da fila;
    - **sem hub e com MQTT:** um alerta ou um cancelamento com o broker fora ia só para o log. Agora fica
      guardado e é reenviado quando o broker volta, contra a regra de que uma queda que não chegou a lugar
      nenhum é reenviada. A volta do broker adianta o reenvio;
    - **FEAT com `acima`:** a decisão do classificador antes da espera. A demo usa esse campo em vez do limiar
      do log, que vem arredondado (com a regressão logística, 0,96356 virava 0,96);
  - **hub:**
    - **buzzer:** a nova `rules_resident_alert_active()` diz se resta queda ou ajuda aberta. O `emit()` já
      atualiza o episódio antes do callback. Antes, cancelar uma queda calava a ajuda ainda aberta;
    - **volta de offline:** com uma mensagem que não é heartbeat, `pulseira/<id>` sai só com estado e rssi, sem
      a atividade e a bateria de antes do silêncio;
    - **temperatura:** sai na hora quando cruza `temp_min_c` ou `temp_max_c` em relação ao último valor enviado
      (`protocolo.md` §1 e `decisoes.md`);
  - **comum:** `REPORT_MAX_MS_FOR_PERIOD` dá ao sinal de vida meio período de folga, nos três usos. Com 300 s
    exatos, alguns ms de atraso adiavam o envio para a leitura seguinte, e o "5 min no máximo" virava 6;
  - **demo:**
    - `Ponte.cancelar(tipo)` só cancela se o aberto for do tipo que a placa cancelou;
    - `alerta_pulseira()` substitui as duas funções de alerta;
  - **relatório:** a data dos preços (`custoData`) vem da maior `consultado_em` da planilha. O README dos
    relatórios aponta para `pendencias.md`, em vez de repetir a lista das fotos que faltam.
- **Verificado:**
  - **testes de host:** regras 87 (5 novos), `report` 28 (5 novos), cada um com um erro plantado numa cópia
    que o teste pegou. Os outros sem mudança: `hub_config` 60, `fall_pipeline` 885, `signal_proc` 25,
    `button_gesture` 42;
  - **Python:** demo 26 testes (5 novos) e notificador;
  - **builds sem avisos:** hub; pulseira padrão e demonstração; e dois builds de teste, um sem hub com MQTT e
    outro com hub, MQTT, queda simulada e modo de coleta;
  - **script 12:** rodou inteiro, sem diferença nas tabelas.
  - **Falta:** a placa não estava ligada, então o perfil de demonstração novo não foi gravado. As correções de
    tempo e de buzzer precisam da bancada (`pendencias.md`).

### 2026-11-17 — relatório do Q2 sem os quadros de foto vazios; link do GitHub nos apêndices

- **Pedido:**
  - tirar do relatório os quadros das fotos que não entraram (ESP-NOW e Telegram, adiadas para a entrega
    final) e ajustar o texto para fazer sentido sem elas;
  - pôr no Apêndice C o link do repositório no GitHub.
- **Feito:**
  - **as duas figuras** ficaram comentadas no código, com o motivo e as instruções para voltarem (topo do
    `main.tex`):
    - **ESP-NOW (`09_sem_fio.tex`):** estava solta no fim de "Segurança", e nenhum texto a citava; o texto
      ficou como estava;
    - **Telegram (`11_central.tex`):** no lugar da foto entrou a mensagem que o notificador montou para a
      última queda da rodada com o simulador (a das 21:42:17, a mesma do topo da tabela da Figura 33). Uma
      frase diz que, sem o token do bot, ela só vai para o log, e que com o bot é ela que chega ao celular. Para
      o "²" da mensagem, a regra de acentos das listagens ganhou o `²`;
  - **link do GitHub:**
    - **Apêndice C:** está na frase que diz onde ficam os links dos preços, junto com o projeto do KiCad, a
      lista de materiais e os Gerbers. Um parágrafo próprio antes do "Custo item por item" empurrava a tabela
      de custo para a página seguinte e deixava meia página em branco (73 páginas);
    - **Apêndice D:** "Tudo está no repositório do projeto" passou a mostrar o link, centralizado.
  - **pendências:** o repositório local não tem remoto. O item "Cópia fora deste PC" agora diz que os caminhos
    citados têm de estar no GitHub antes da entrega.
- **Verificado:** `pdflatex` no lugar sem erros, sem referência indefinida, sem caractere faltando e sem
  *overfull* (72 páginas); nenhum "Inserir foto" no PDF; o link aparece nos dois apêndices; as páginas do
  notificador e dos Apêndices C e D conferidas na imagem.

### 2026-11-17 — a métrica de alarmes falsos por hora explicada no relatório do Q2; fotos adiadas

- **Pedido:**
  - explicar melhor, na parte de processamento, a métrica de alarmes falsos por hora de atividade: quais são
    essas horas, como se chega às contas e por que é uma boa métrica;
  - deixar para a entrega final as fotos do ESP-NOW (só uma placa em mãos) e do Telegram (o bot ainda não
    existe), porque esta entrega é provisória.
- **Feito:**
  - **relatório:** a nova Seção 10.4, "A métrica: alarmes falsos por hora de atividade", entre o pipeline e a
    comparação. Ela tem:
    - **as horas:** os 2707 ensaios sem queda da SisFall somam 14,5 h, e a Tabela 23 mostra de quais grupos
      de atividade elas vêm (andar e correr são 29 %). São horas só de movimento, escolhido para parecer queda;
    - **a conta do Random Forest:** 10 939 janelas de atividade (753/h); limiar no ponto que deixa 95 % das
      1784 janelas de impacto acima dele; 8 alarmes ÷ 14,5 h ≈ 0,55/h, com 94,3 % das quedas; e a coluna
      "≤ 1 alarme/h" (14 alarmes admitidos → 95,1 %);
    - **por que essa métrica:** é o que custa na ILPI; a especificidade de 99,93 % por janela engana, porque
      depende de quantas janelas o gatilho abre; compara métodos com janelas diferentes; vem sempre com a
      fração das quedas; e liga ao RNF08 (≤ 1/dia ⇒ até 1,8 h/dia de movimento como o da SisFall);
    - **os limites:** ensaios encenados, sensor na cintura, e o pulso tem movimentos que a cintura não vê.

    A Comparação e a introdução da seção apontam para ela, e o item "Dados" passou a usar os números gerados;
  - **script** `12_relatorio_q2.py`: a nova `tabela_horas_atividade()` lê a SisFall e gera
    `tabelas/horas_atividade.tex` e os números da conta (`\adlHoras`, `\adlJanelas`, `\rfAlarmesN`,
    `\rfSensEnsaio`, `\rfEspecJanela`, `\alarmesPermitidos`, `\rnfHorasDia` e outros). Ela confere que as
    horas batem com os disparos por hora do `09` e que os alarmes dão um número inteiro de janelas. As partes
    da tabela fecham em 100 % (maiores restos);
  - **tipografia:** os números com vírgula dentro de fórmula (o limiar e o gatilho, também no RF02) passaram a
    `\text{}`, para não sair "0, 73";
  - **pendências:** as fotos do ESP-NOW e do Telegram foram para a entrega final, ligadas aos itens de
    bancada de que dependem.
- **Verificado:** o script inteiro rodou (68 números), e os renders da PCB que ele refez foram restaurados do
  commit; `pdflatex` sem erros, sem referência indefinida e sem *overfull* (72 páginas); as páginas 49 a 51
  conferidas na imagem.

### 2026-11-17 — quedas "não acionadas" na demo: linha FEAT cortada e espera depois de uma queda

- **Pedido:** na demo, um disparo com P = 0,88 saiu como "não é queda" (o limiar é 0,73), picos acima do
  gatilho não apareceram, e "diversas quedas não foram acionadas".
- **Investigado:** sessão gravada com `--gravar` (11 disparos em ~25 s). Pelo log da placa:
  - **4 quedas avisadas:** P de 0,80 a 0,99;
  - **5 com P de 0,76 a 0,94 na espera:** caíram menos de 5 s depois de uma queda avisada
    (`CONFIG_GADGET_FALL_COOLDOWN_S`, 5 s no perfil de demonstração), e por isso não foram avisadas. É o
    funcionamento previsto, mas a demo as mostrava como "não";
  - **2 abaixo do limiar:** P de 0,63 e 0,22;
  - **4 das 11 linhas FEAT cortadas** por linhas CSV e descartadas pela demo, entre elas uma queda avisada
    (P = 0,97) que nunca apareceu.

  O `stdout` da picolibc (ESP-IDF 6) é um só, com *buffer* por linha, e cada `printf` segura a trava só
  durante a chamada. A FEAT saía em ~26 `printf`, e o CSV da `sampling_task`, no outro núcleo, entrava entre
  eles. Os 6 cortes caíram todos entre chamadas, e nenhuma das 10 799 linhas CSV chegou quebrada: um `printf`
  só sai inteiro.
- **Feito:**
  - **firmware da pulseira:** a `log_window` monta a FEAT num *buffer* estático de 1024 caracteres (a maior real
    tem 480) e a imprime num `printf` só. A `sampling_task` lê o FIFO do MPU em lotes de ~50 ms, então os
    ~7 ms com a trava presa não perdem amostras;
  - **demo:** a nova `rotulo_disparo` separa "QUEDA", "já avisada" (P acima do limiar, na espera) e "não". O
    disparo já avisado aparece como triângulo laranja vazado, e a lista e a decisão dizem "já avisada". O README
    da central explica as cores e a espera.
- **Verificado:**
  - **firmware:** os builds da pulseira, padrão e demonstração, sem avisos; o de demonstração gravado na placa
    (COM3), com o boot e o fluxo CSV conferidos (~200 linhas/s);
  - **demo:** 24 testes, com 5 novos (o rótulo e a FEAT cortada); um quadro da sessão gravada conferido na
    imagem.
  - **bancada:** uma sessão nova gravada na placa, com o usuário soltando a placa. Os 13 disparos do log
    (`trigger at sample`) chegaram com a FEAT inteira, nenhum texto emendado e nenhuma das 10 239 linhas CSV
    quebrada. O leitor da demo aceitou as 13 linhas: 5 quedas, 4 já avisadas e 4 abaixo do limiar. Uma das
    que ficaram abaixo foi um pico de 10,2 g com P = 0,69, decisão do modelo, que ainda é provisório.

### 2026-11-17 — janela da demo no relatório do Q2

- **Pedido:** compilar o relatório com a captura da janela do `demo_pulseira.py` que o usuário tirou
  (`imagens/demo_pulseira.png`, 1917 × 1197 px a 144 dpi).
- **Feito:** a Figura 36 (seção 11.3) usa a captura direto, na largura do texto, com um corte no próprio LaTeX
  (`trim`, sem mexer no arquivo). O corte tira a barra de título da janela, em cima, e os avisos da placa e a
  barra de ferramentas do matplotlib, embaixo. A legenda cita a queda detectada (P = 0,99). A demo saiu da
  lista de fotos pendentes.
- **Verificado:** `pdflatex` sem erros, sem referência indefinida e sem *overfull* (71 páginas); a página da
  figura conferida na imagem.

### 2026-11-17 — central em Docker com o simulador e captura do Grafana para o relatório

- **Pedido:** subir a central, rodar o simulador e tirar a captura do painel "Quartos" para o relatório do Q2.
- **Feito:**
  - **rodada:**
    - central em Docker (`docker compose up -d`; o notificador foi reconstruído para ter o alerta `ajuda`);
    - o simulador por ~15 min, com temperatura a cada 5 s e resumo da pulseira a cada 60 s;
    - um roteiro de alertas: queda, cancelamento, saída noturna, ajuda, temperatura, resolução, queda.

    O Telegram está vazio no `.env`, então o notificador só imprimiu;
  - **defeitos achados e corrigidos:**
    - **pulseira fora do InfluxDB:** o consumidor `telegraf-ids` usa sessão persistente, e com ela o Telegraf
      não assina tópicos novos enquanto o broker guarda a sessão. Ele ficou assinando `vestivel/+` desde a troca
      de nomes (commit 746ced7). Corrigido com o `client_id` `telegraf-ids-2`, comentado no `telegraf.conf`, e
      a sessão velha apagada no broker. A pegadinha entrou no README da central e no `CLAUDE.md`;
    - **tabela de alertas:** erro do Flux (`schema collision`), por juntar campos de texto com o `detalhe_prob`
      numérico antes do `pivot`. Agora é `pivot` e depois `group()`;
    - **quadros de estado** (hub, presença, portas, pulseira): mostravam a hora como um segundo valor, porque a
      consulta devolvia o `_time`. Agora devolvem só o valor (e o `id`);
    - **"Portas e presença":** a presença aparecia como duas linhas, `_value` e `id`, porque o `id` criado pelo
      `map` ficava fora do agrupamento. Agora há um `group(columns: ["id"])`;
  - **captura:** feita pelo Edge sem janela, comandado por um script (DevTools) que entra com o usuário do
    `.env` e salva o PNG (3000 × 2300, tema claro, intervalo fixo da rodada). Entrou como
    `imagens/grafana_quartos.png` (Figura 34, seção 11.1), com a legenda dizendo que os dados são do
    simulador.
- **Verificado:**
  - **InfluxDB:** gravou, nos 14 min, 6 pontos de temperatura (só as mudanças de 0,2 °C), 15 resumos da
    pulseira e 8 alertas;
  - **notificador:** formatou todos os alertas, inclusive "Pedido de ajuda (botão da pulseira)" e o
    cancelamento;
  - **relatório:** compilado numa cópia sem erros, sem referência indefinida e sem *overfull* (71 páginas), e
    a página da figura conferida na imagem. O `main.pdf` da pasta estava aberto no Acrobat e só foi
    recompilado na entrada seguinte.

### 2026-11-17 — custo estimado de um quarto no relatório do Q2

- **Pedido:** na lista de materiais, o preço aproximado de cada item e o custo de produção do produto.
- **Decidido com o usuário:** o kit de um quarto (hub + pulseira, cada PCB só com as peças da sua função), com
  preços do varejo brasileiro em R$, alimentação (fonte do hub, power bank da pulseira) e caixas; sem a central
  e sem montagem. A PCB entra como estimativa, porque não se sabe o total pago.
- **Feito:**
  - **preços** pesquisados nos sites das lojas (Eletrogate, AutoCore Robótica, Usinainfo, Curto Circuito,
    Smart Kits, KaBuM!) em 17/11/2026, em `hardware/placas/v1/custo-estimado.csv`, com o link de cada um.
    Ficaram como estimativa a PCB (US$ 2 pelas 5 + frete de ~US$ 15 + 60 % de imposto de importação e 20 % de
    ICMS, a R$ 5,15/US$) e o capacitor de poliéster de 1 µF;
  - **script** `12_relatorio_q2.py`: `tabela_custo()` gera `tabelas/custo.tex` (item por item) e
    `tabelas/custo_resumo.tex` (por grupo), e os números `\custoHub`, `\custoPulseira`, `\custoKit`,
    `\custoDevkitPct`, `\custoPcbPct` e `\custoAlimCaixasPct`;
  - **relatório:** a pedido do usuário, o custo virou uma seção própria antes das conclusões, a 13, "Custo do
    sistema". Ela tem o resumo por grupo, o critério, o que pesa (as DevKits são 33 %, a alimentação e as
    caixas 36 %, os sensores e componentes menos de um quinto) e o que mudaria em série. A tabela item por
    item ficou no Apêndice C, "Lista de materiais e custo". O resumo, a introdução (organização), a seção 6.7 e
    as conclusões citam o total. O arquivo das conclusões passou a `14_conclusoes.tex`;
  - **resultado:** hub R$ 288,92, pulseira R$ 274,92, kit R$ 563,84; as duas DevKits são 33 % do total.
- **Verificado:** os totais do script batem com a soma à mão; `pdflatex` sem erros, sem referência
  indefinida e sem *overfull* (71 páginas); a seção 13, o apêndice e o resumo conferidos na imagem. Os
  renders da PCB que o script refez (só os bytes mudaram) foram restaurados do commit.

### 2026-11-17 — fotos da PCB fabricada no relatório do Q2

- **Pedido:** pôr as fotos da PCB v1 (frente e costas) nos quadros reservados do relatório.
- **Feito:**
  - as fotos do usuário viraram `imagens/pcb_fabricada_cima.jpg` e `pcb_fabricada_baixo.jpg`, reduzidas a
    2000 px de largura e sem os metadados da câmera (EXIF);
  - a Figura 17 (seção 6.7) passou de duas fotos lado a lado para uma embaixo da outra, na largura do texto e
    com legenda própria, porque fotos deitadas pela metade da largura não deixavam ler a serigrafia. Ela
    flutua (`[tbp]`) para não deixar meia página em branco, e o texto passou a citá-la;
  - saíram da lista de fotos pendentes (`main.tex`, `relatorios/README.md`, `pendencias.md`);
  - a Figura 18 (a PCB do S1) estava pequena: a foto vertical tem mesa em cima e embaixo. Ela é recortada no
    próprio LaTeX (`trim` e `clip`, sem mexer no arquivo), fica quase quadrada e passou de 7,5 cm de altura
    para 75 % da largura do texto.
- **Verificado:** `pdflatex` sem erros, sem referência indefinida e sem *overfull* (69 páginas); as páginas das
  figuras 17 e 18 conferidas na imagem.

### 2026-11-17 — envio por mudança: temperatura e pulseira

- **Pedido:** os dados vão para um banco, e enviar a temperatura e a pulseira a cada 30 s enche o banco de
  repetições (2.880 pontos por dia de cada, por quarto).
- **Decidido com o usuário:** medir e enviar ficam separados. A temperatura é medida a cada 60 s e publicada
  quando muda 0,2 °C ou a cada 5 min; `pulseira/<id>` sai no primeiro heartbeat e depois como resumo a cada
  5 min. O porquê está em [`decisoes.md`](decisoes.md) (*Envio por mudança*).
- **Feito:**
  - **componente comum novo** `firmware/common/report`: a regra de envio (limiar contado do último valor
    enviado, intervalo máximo, `reset`) e o RMS do resumo, em C puro, com 23 verificações no PC. Seis erros
    plantados numa cópia foram todos pegos;
  - **contrato:** `MQTT_REPORT_MAX_INTERVAL_S` (300) e `MQTT_TEMP_REPORT_DELTA_C` (0,2) em `protocol_mqtt.h`;
    [`protocolo.md`](protocolo.md) com a seção *Envio por mudança*, os tópicos e o campo `atividade`;
  - **hub:** `LM35_PERIOD_MS` 60 s; a temperatura vai às regras toda vez e ao MQTT e ao CAN só quando o
    `report` deixa (a reconexão republica o último valor enviado); `pulseira/<id>` com o resumo de 5 min e a
    volta do offline publicada na hora;
  - **pulseira com MQTT:** a telemetria sai no primeiro heartbeat, a cada 5 min e quando o hub para ou volta
    a responder; o heartbeat ESP-NOW e o CAN de bancada não mudaram;
  - **central:** o simulador mede a cada 60 s e publica pela mesma regra (passo do passeio de 0,1 °C), com o
    resumo da pulseira a cada 5 min; a demo publica o primeiro resumo aos 30 s e depois a cada 5 min. Grafana e
    Telegraf não mudaram (`last()` e `aggregateWindow` aceitam pontos espaçados);
  - **documentos:** `requisitos.md` (RF10), `arquitetura.md`, `decisoes.md`, `roadmap.md`, os READMEs e o
    `CLAUDE.md`;
  - **relatório do Q2:** RF10, aquisição da temperatura (5.5), tasks e testes (7), CAN (8), tópicos e o
    parágrafo *Envio por mudança* (9.3), verificação e plano (12).
- **Verificado:**
  - build sem avisos do hub e da pulseira (padrão, demo e com MAC, MQTT, CAN e coleta);
  - testes de host: `report` 23, regras 82, `hub_config` 60, `fall_pipeline` 885, `signal_proc` 25,
    `button_gesture` 42; notificador 22 e demo 19 testes;
  - o simulador, com a publicação interceptada: 12 mensagens de temperatura em 1 h estável (eram 120) e 15 numa
    rampa de 3,6 °C em 1 h;
  - relatório: 68 páginas, sem erros, sem referência indefinida e sem *overfull*; a página dos tópicos
    conferida na imagem.
- **Não verificado:** a placa (o ruído da leitura parada contra os 0,2 °C) e a central no Docker, que estava
  parado. Os dois ficaram em [`pendencias.md`](pendencias.md).

### 2026-11-17 — gestos do botão: dois toques cancelam, segurar pede ajuda

- **Pedido:** o botão não pode cancelar uma queda por um aperto sem querer, e deve servir também para pedir ajuda
  quando não há alerta (a queda que o modelo não viu, ou outra situação), também sem brecha para acidente.
- **Decidido com o usuário:** dois toques rápidos cancelam ("estou bem"); segurar 3 s pede ajuda; o pedido
  de ajuda pode ser cancelado pelos mesmos dois toques nos 15 s seguintes. O porquê está em
  [`decisoes.md`](decisoes.md) (*Gestos do botão*).
- **Feito:**
  - **componente novo** `firmware/gadget/components/button_gesture`: lógica pura dos gestos (estabilização de
    30 ms, dois toques, segurar), com testes no PC (42 verificações). Quatro erros plantados de propósito numa
    cópia foram todos pegos pelos testes;
  - **pulseira:** task `button` (núcleo 1) acordada pela ISR (as duas bordas), que entrega cada gesto à `comm`
    com a hora em que aconteceu. A `comm` passou a tratar "alertas do botão" (queda e ajuda): `HELP` e
    `HELP_CANCEL`, reenvio e reserva por MQTT iguais aos da queda, cada tipo esperando no seu lugar. Saiu o
    bloqueio de 300 ms, que engoliria o segundo toque. Kconfig novos: `GADGET_HELP_HOLD_S` e
    `GADGET_DOUBLE_TAP_GAP_MS`; a queda simulada de teste passou a ser dois toques sem alerta;
  - **contrato:** `HELP` (`0x06`) e `HELP_CANCEL` (`0x07`) no ESP-NOW, sem mudar a versão; tipo `ajuda` no
    MQTT, com `id` `<pulseira>-<seq>` ([`protocolo.md`](protocolo.md));
  - **hub:** regras `rules_on_help`/`rules_on_help_cancel` (a queda e a ajuda dividem a lógica de episódio),
    `espnow_link` e `main.c`; 20 verificações novas nas regras;
  - **central:** o notificador escreve "Pedido de ajuda (botão da pulseira)"; o simulador ganhou o comando `a`;
    a demo repassa o botão da placa (segurar e dois toques) e mostra a faixa "PEDIDO DE AJUDA";
  - **documentos:** `protocolo.md`, `requisitos.md` (RF05 reescrito, RF20 novo), `arquitetura.md`,
    `decisoes.md`, `roadmap.md`, os READMEs da pulseira, da central e do hardware, e o `CLAUDE.md`;
  - **relatório do Q2:** requisitos, sensores (subseção do botão com a tabela de gestos e o porquê),
    condicionamento, firmware (task `button`, figura nova dos gestos, contagens dos testes), sem fio (mensagens
    e alerta `ajuda`), verificação (linha "Botão" no plano) e quatro diagramas.
- **Verificado:**
  - build sem avisos do hub e da pulseira (padrão, demo e com MAC, MQTT, CAN, coleta e queda simulada);
  - testes de host: `button_gesture` 42, regras 82, `hub_config` 60, `fall_pipeline` 885, `signal_proc` 25;
  - notificador 22 testes, demo 19;
  - o simulador publicou `ajuda` ativo e cancelado (sem broker, com a publicação interceptada);
  - uma janela da demo, tocando uma sessão gravada com um pedido de ajuda, mostrou a faixa nova;
  - relatório do Q2: 68 páginas, sem erros, sem referência indefinida e sem *overfull*; as páginas mudadas
    conferidas na imagem.
- **Não verificado:** nada disso rodou na placa. Os gestos entraram como item de bancada em
  [`pendencias.md`](pendencias.md) ("Pulseira gravada e conferida").

### 2026-11-17 — relatório do Q2 como relatório final

- **Pedido:** o professor considera o Q2 o relatório final, então o texto não deve se apresentar como "primeira
  interação" nem "primeira versão"; e as menções de que o sistema não foi verificado em bancada saem do
  relatório.
- **Feito** (só no relatório do Q2):
  - capa, contracapa e resumo dizem "relatório final"; a seção 1.3 virou "O que este relatório cobre", sem
    citar o enunciado nem os quadros de foto;
  - saíram as frases de "ainda não verificado/medido/conferido": resumo, introdução, LM35 (termopar), consumo,
    CAN, paridade na placa, painel, "O que ainda não foi verificado", a coluna "Nível alcançado", o parágrafo
    sobre o Q3 e, nas conclusões, os "falta ..." e duas limitações;
  - saíram também as menções a "compila sem avisos" (resumo, conclusões, a linha "build" dos níveis e as das
    tabelas da Seção 12): é o mínimo de um trabalho final, e a verificação passou a citar os testes;
  - corrigido um exagero: o CAN e a tabela de objetivos diziam que a versão atual foi "verificada no modo de
    bancada", mas o modo de bancada roda na placa, e o CAN ainda não rodou em placa. Agora o texto só descreve o
    modo de bancada e aponta o teste entre as placas na Seção 12;
  - o plano de testes continua.
- **Verificado:** `pdflatex` sem erros nem *overfull*; capa, introdução, verificação e conclusões conferidas na
  imagem.

### 2026-11-17 — "pulseira" no lugar de "vestível" em todo o projeto

- **Pedido:** trocar "vestível" por "pulseira" no relatório e no resto do projeto, e explicar logo no início o que é
  a pulseira e o que é o hub.
- **Feito:**
  - **texto** (78 arquivos):
    - a troca foi feita por script, acertando artigos e contrações ("do vestível" → "da pulseira");
    - a concordância e os pronomes ("pareado", "ele mesmo", "o hub o declara") foram revisados à mão, a partir
      de buscas pelos padrões que o script não resolve;
  - **contrato MQTT** ([`protocolo.md`](protocolo.md)):
    - tópicos `pulseira/<id>`, `.../telemetria` e `.../mqtt`;
    - alerta `pulseira_offline`, campo `pulseira` no `detalhe`, `"via":"pulseira"`;
    - parâmetro `pulseira_offline_s`;
    - usuário `pulseira` do broker e `MQTT_PULSEIRA_PASSWORD`;
    - medidas `pulseira*` no InfluxDB;
    - a mudança foi feita junto no firmware, no Telegraf, no Grafana, no notificador, no simulador e na demo;
  - **arquivos renomeados:** `demo_pulseira.py` (e o teste), `09_exportar_pulseira.py`, `11_svm_pulseira.py`,
    `pulseira.json`, `svm_pulseira.json` e três arquivos do relatório do Q2;
  - **regenerados:** o `fall_model.c`/`.h` pelo `09` (só o cabeçalho mudou; vetores e números iguais) e as
    figuras e tabelas do Q2 pelo `12`;
  - **convenção** no início do relatório do Q2 (caixa "Termos usados neste relatório"), do `CLAUDE.md`, do
    `README.md` e da [`arquitetura.md`](arquitetura.md); decisão em [`decisoes.md`](decisoes.md);
  - **arquivos locais, fora do git:** a chave da senha no `interface/.env` e o usuário MQTT nos `sdkconfig` da
    pulseira (o padrão e o da demo);
  - **ficaram como estavam:** os materiais entregues do Q1 e o `interface/legado/`; o código C segue em inglês
    (`gadget`, `wearable`).
- **Verificado:**
  - build sem avisos do hub e da pulseira (padrão, demo e com MAC, MQTT, CAN e coleta);
  - testes de host: regras 62, `hub_config` 60, `fall_pipeline` 885, `signal_proc` 25;
  - notificador 19, demo 15, `pytest` do modelo 30;
  - `docker compose config` com o `.env` novo;
  - relatório do Q2 sem erros nem *overfull*; a caixa de termos conferida na imagem;
  - nenhuma menção a "vestível" fora das notas de convenção, da decisão e do título de um slide entregue.
- **Não verificado:** a central de ponta a ponta com os tópicos novos, porque o Docker não estava rodando.

### 2026-11-16 — relatório do Q2 (primeira versão do relatório final)

- **Pedido:** o relatório do Q2 no esquema LaTeX do Q1 (pastas de figuras, imagens e tabelas), como primeira
  versão do relatório final. Tem o projeto inteiro, com figuras, gráficos e diagramas, e espaço para as fotos
  que ainda não existem.
- **Decidido com o usuário:**
  - os modelos entram num capítulo resumido, que cita o Q1;
  - para a bancada, só o plano de testes, sem tabelas de resultado vazias.
- **Feito:**
  - **onde está:** `relatorios/Semestre 2/Projeto 3/Q2/latex/`, com 66 páginas, 13 seções e 4 apêndices, um
    arquivo por seção em `secoes/` e 11 diagramas em `diagramas/`;
  - **o script** `modelo/experimentos/12_relatorio_q2.py`:
    - gráficos: LM35 com os 22 pontos do S1 P2 e os resíduos, faixa do ADC, Bode do RC, resposta do biquad e
      cenários do MPU;
    - cópias de figuras do Q1, a lista de materiais com a função de cada peça e a tabela dos classificadores;
    - `numeros.tex`;
    - pelo `kicad-cli` e pelo `pdftoppm`: renders 3D, camadas de cobre, cada folha do esquema recortada,
      ERC e DRC;
  - **fotos:** cinco reaproveitadas dos relatórios anteriores (bancada e protoboard do LM35, simulação SPICE,
    PCB do S1, CAN de 28/08). Para as 11 que faltam, a macro `\fotoouespaco` desenha um quadro com o nome do
    arquivo; a lista fica no topo do `main.tex`;
  - **tamanho dos firmwares**, medido para o relatório:
    - hub: 992 672 bytes, 35 % da partição livre;
    - pulseira com ESP-NOW (build de teste no scratchpad): 960 688 bytes, 37 %;
    - pulseira sem hub: 383 184 bytes, 75 %.
- **Verificado:**
  - asserts do script: o ajuste reproduz `lm35.h` e o biquad bate com o `fall_model.c`;
  - DRC: 0 erros, 0 sem ligação, 0 divergências; ERC: 0;
  - `pdflatex` sem erros, sem *overfull* e sem referência indefinida;
  - as páginas conferidas na imagem;
  - a macro das fotos testada com e sem arquivo.
- **Não verificado:** nada novo em placa. O relatório diz isso e separa o verificado do plano de testes.

### 2026-11-16 — pendências em dia: Q1 entregue, PCB em mãos, `aulas/` fora do git

- **Informado pelo grupo:**
  - o S2 P3 Q1 foi entregue e apresentado;
  - a PCB v1 foi entregue no S2 P2 (16/10), fabricada e está em mãos;
  - `aulas/` não entra no git.
- **Feito:**
  - `pendencias.md`:
    - nova seção "Entregas da disciplina", com o Q2 (17/11) e o Q3 (24/11), que não estavam na lista;
    - saíram o "primeiro commit" e o "antena fora de cobre", que a v1 já tem;
    - a conferência da ordem dos pinos passou para o primeiro passo da montagem;
    - entrou a falta de um remoto para o repositório e o fim de linha da cópia de trabalho;
  - `aulas/` no `.gitignore` e fora do índice (os arquivos continuam no disco); decisão em
    [`decisoes.md`](decisoes.md).
- **Verificado:** `git check-ignore aulas/README.md` e os 18 arquivos ainda na pasta.

### 2026-11-13 — erros não tratados: revisão de código e correções

- **Pedido:** revisar o firmware, a interface e os scripts do `modelo/` em busca de erros não tratados e
  corrigir tudo, na ordem do relatório.
- **Feito:** os 32 achados e os 6 menores. O que mudou de comportamento e por quê está em
  [`decisoes.md`](decisoes.md) (2026-11-13), e o contrato em [`protocolo.md`](protocolo.md) §3.
  - **Quedas que se perdiam:**
    - a regra do hub reconhece a queda por `seq` e `uptime_ms`;
    - o `seq` da pulseira começa aleatório;
    - a FALL não entregue é reenviada até passar;
    - o MPU que reinicia ou o barramento I²C preso deixam de esconder a falta de detecção;
    - o notificador (sessão persistente, envio que insiste, alerta esquisito vira texto).
  - **Configuração errada:** chaves e MAC com tamanho errado falham o build; ESP-NOW e MQTT que não sobem dão um
    erro e a placa segue.
  - **Scripts do modelo:** o formato da coleta no pulso, a validação dos dados, o cache, a exportação que só grava
    no fim e uma fonte só para o gatilho e o filtro.
- **Ficou para decidir:** tirar do treino as janelas que passam da borda dos ensaios (item 19). O efeito medido
  e o que precisaria ser regenerado estão em [`pendencias.md`](pendencias.md) (Firmware).
- **Verificado:** builds sem avisos (pulseira padrão, demo e completo; hub), o build falhando com um MAC
  malformado, todos os testes de host e de Python (com casos novos para cada correção testável no PC). O `09`, o
  `04` e o `08` dão os mesmos resultados.
- **Não verificado:** nada em placa. A lista do que conferir está em [`pendencias.md`](pendencias.md).

### 2026-11-13 — demo na bancada: o gráfico congelava quando a USB piscava

- **Pedido:** a janela do `demo_pulseira.py` parou de mostrar pontos novos depois de um tempo. Era o Python ou a
  ESP?
- **Investigado (com a janela travada):**
  - a COM3 abriu, então o script já tinha soltado a porta;
  - a placa seguia mandando CSV a 200 Hz, com o tempo contínuo (~16 min, sem reinício);
  - o `Traceback` no terminal: `SerialException: GetOverlappedResult failed (Acesso negado)` no
    `conexao.readline()`. O link USB do conversor CH343 piscou, e a thread de leitura morreu sem avisar a janela;
  - descartados: a tarefa da ESP parar, o modo de seleção do terminal (sem `--mqtt-host` não há `print`) e a porta
    sumir num reinício (a placa não reiniciou).
- **Encontrado no caminho:**
  - uma linha CSV com um tempo absurdo (bytes perdidos) fazia o sinal do gráfico crescer sem limite;
  - uma linha de boot emendada derrubava a leitura (`ValueError`), achada num teste com 200 mil linhas estragadas.
- **Corrigido:**
  - a leitura reabre a porta sozinha, sem resetar a placa, e o título mostra a perda;
  - linhas com erro são ignoradas;
  - o sinal do gráfico tem um teto em pontos.
- **Verificado:**
  - 5 testes novos, que falhavam antes da correção (14 no total, todos passam);
  - estresse de 30 min simulados e o teste com linhas estragadas;
  - a leitura da placa real na COM3.
  - A reconexão com a placa real não foi testada: falta puxar o cabo.
- **Primeiro dado de bancada do firmware:** 200 Hz contínuos e \|a\| ≈ 1 g parado (≈ 4 077 contagens a 4 096/g,
  a faixa de ±8 g).

### 2026-11-13 — apresentação do Q1 enxugada (22 slides)

- **Pedido:** tirar a explicação do filtro (ele fica só no slide do pipeline), a impureza de Gini, o tópico
  "Paridade C × Python" e deixar o último slide só com "Obrigado".
- **Feito:**
  - saíram os 3 slides do filtro e o slide "como a árvore escolhe as perguntas" (Gini e pesos das classes);
  - os slides do Random Forest passaram a ser numerados de 1/5 a 5/5;
  - o `main.tex` passou para LF.
  - O roteiro foi renumerado e o guia dos modelos aponta os novos números. O Gini continua no guia, para o caso
    de perguntarem.
  - O `main.pdf` versionado foi atualizado: até aqui ele era o anterior às mudanças do dia (sem a nota da
    floresta da comparação e com "104 KB").
- **Verificado:** `pdflatex` sem erros nem *overfull*; 22 slides; os slides 5, 12, 20 e 22 conferidos na imagem.

### 2026-11-13 — guia dos modelos para a apresentação

- **Pedido:** um arquivo que explique como funciona cada modelo testado, para preparar a apresentação.
- **Feito:** [`relatorios/Semestre 2/Projeto 3/Q1/explicacao-modelos.md`](../relatorios/Semestre%202/Projeto%203/Q1/explicacao-modelos.md)
  (indexado em `relatorios/README.md`):
  - o que todos os métodos têm em comum (pipeline, atributos, como medimos);
  - cada um dos 11 métodos da tabela do slide 12: ideia, como foi montado, resultado e por que deu esse
    resultado;
  - o Random Forest a fundo, perguntas prováveis com respostas e um glossário.
- O roteiro dizia "60 árvores (104 KB)" no slide 24; passou a 106 kB, como os slides.
- **Verificado:** os parâmetros contra `modelo/queda/modelos.py` e `cnn.py`; os números contra
  `resultados/resumo.md`, `pulseira.json`, `svm_pulseira.json` e o `numeros.tex` da apresentação.

### 2026-11-13 — SVM na configuração da pulseira; tamanho do Random Forest nos slides

- **Pedido:**
  - conferir os 252 kB do Random Forest nos slides;
  - explicar por que não o SVM, que foi melhor nos nossos ensaios e é mais leve, rodando-o na configuração da
    pulseira.
- **Encontrado:**
  - os slides misturavam duas florestas. A da comparação (150 árvores de profundidade 12) ocupa 252 kB. A da
    pulseira (60 × 10) ocupa 106 kB, medidos no `gadget.elf` (`fall_rf_nodes`: 106 248 bytes, mais 120 das
    raízes) e mostrados no slide como "104 KB", em outra unidade;
  - o SVM nunca tinha rodado na configuração da pulseira, e o `decisoes.md` não dizia por que ele ficou de fora.
- **Feito:**
  - nota na tabela "Por que escolhemos o Random Forest" e kB nos dois slides (gerador `10` e `main.tex`);
  - `modelo/experimentos/11_svm_pulseira.py` e `resultados/svm_pulseira.json`;
  - [`decisoes.md`](decisoes.md) (2026-11-13), `modelo/README.md` e [`pendencias.md`](pendencias.md) (item do
    retreino).
- **Resultado (SisFall, ±8 g, gatilho causal, 23 atributos):**
  - Random Forest 60 × 10: 0,55 alarme/h, 95,1 % das quedas com ≤ 1 alarme/h;
  - SVM com todas as janelas: 0,69 alarme/h e 96,2 %, com 34 kB, mas ~24 mil operações e 348 exponenciais por
    janela;
  - regressão logística: 0,62 alarme/h e 94,9 %;
  - no bootstrap por pessoa, todos os intervalos de 95 % das diferenças passam pelo zero: os três empatam;
  - nos nossos ensaios, a vantagem do SVM (8 contra 7 de 10 quedas) é uma queda de joelhos.
- **Verificado:**
  - o `11` reproduz o limiar do Random Forest do `09`;
  - o `10` gerou as 15 figuras idênticas byte a byte; só mudaram a tabela e o número da pulseira;
  - `pdflatex` da apresentação sem erros nem *overfull*; os slides 21 e 24 conferidos na imagem.

### 2026-11-11 — demonstração com uma placa e peças ausentes sem erro

- **Pedidos:**
  - mostrar o modelo funcionando com uma ESP só, com o MPU-6050, ligada ao computador, de preferência mandando a
    queda à interface;
  - nas duas placas, seguir funcionando sem CAN, sem um sensor ou sem rede, com um aviso em vez de erros.
- **Encontrado no código:**
  - a pulseira sem MAC do hub, ou sem o MPU-6050, reiniciava em laço;
  - CAN sem barramento dava um E a cada ~1 s;
  - o cliente MQTT tentava mesmo sem Wi-Fi, com erros da biblioteca a cada ~10 s;
  - PIR e portas soltos geravam alertas falsos (inatividade, saída noturna).
- **Pulseira:**
  - modo sem hub (MAC vazio);
  - sem MPU segue rodando, com LED de falha, nova tentativa a cada 5 s e sem heartbeat;
  - hub fora do alcance dá um aviso só;
  - perfil `sdkconfig.demo.defaults`: coleta, 5 s de espera, console UART "custom" a 921600.
- **Hub:**
  - menu "Room hub: sensors";
  - `rules_set_presence_fitted` suspende inatividade e saída noturna;
  - o LM35 solto dá um aviso por transição.
- **Comuns:**
  - `net`: um aviso por queda, com o motivo;
  - `mqtt_link`: começa só com a rede de pé e silencia a biblioteca;
  - `can`: um aviso para bus-off e outro para "error passive", com recuperação de 1 s a 60 s;
  - `indicators`: `IND_STATUS_FAULT`;
  - `sys_events`: `SYS_EV_IMU_OK`.
- **Central:**
  - `interface/demo_pulseira.py`: lê CSV e FEAT da serial, mostra o \|a\| filtrado, os disparos com P(queda) e a
    faixa de queda, e com `--mqtt-host` publica `status`, `pulseira/<id>` e o alerta como o hub;
  - `--gravar` e `--reproduzir` para ensaiar sem a placa;
  - a tabela de alertas do Grafana ganhou a coluna P(queda).
- **Verificado no PC:**
  - os builds e os testes listados em `pendencias.md` (Concluído);
  - a janela renderizada a partir de uma sessão sintética;
  - a ponte contra o Mosquitto local, com as mensagens conferidas por `mosquitto_sub`.
- **Não verificado:**
  - nada em placa;
  - o caminho até o Grafana, porque o Docker não estava no ar.

  Ficam para o ensaio da demonstração (`pendencias.md`).

### 2026-11-11 — apresentação do Q1 em Beamer

- **Pedido:** apresentação do relatório do Q1, com:
  - os modelos testados (visão geral), o pipeline e os resultados, com figuras;
  - um sinal de exemplo antes e depois do filtro;
  - o Random Forest explicado a fundo.

  Sem o limiar antigo como "problema": o limiar aparece só como o gatilho do pipeline.
- **Feito:** `relatorios/Semestre 2/Projeto 3/Q1/apresentacao/`, em Beamer 16:9 com 26 slides e a identidade do
  relatório.
  - As figuras ficam em tamanho de slide, geradas por `modelo/experimentos/10_figuras_apresentacao.py`.
  - As tabelas e os números (`numeros.tex`) são gerados pelo mesmo script: nenhum é digitado à mão.
  - O `roteiro-apresentacao.md` foi reescrito para seguir os slides.
  - O estilo das figuras passou para `experimentos/_estilo.py`, usado pelo `07` e pelo `10`.
- **Verificado:**
  - o `07` gera as mesmas figuras, byte a byte, depois de extrair o estilo;
  - o script 10 confere que o Random Forest que ele explica é o da pulseira (limiar e vetores de teste,
    \|ΔP\| = 5·10⁻⁷);
  - `pdflatex` sem erros nem *overfull*;
  - os 26 slides foram renderizados (`pdftoppm`) e conferidos um a um.

### 2026-11-11 — pipeline de queda na pulseira

- **Pedido:** registrar a escolha do modelo e do gatilho e levar o pipeline ao firmware, com o envio da
  queda pelo CAN e pelo MQTT.
- **Antes de portar, uma comparação no PC** (SisFall, cenário A, validação por pessoa):
  - o gatilho causal (o que roda amostra a amostra) deixa passar as mesmas 99,2 % das quedas que o
    `find_peaks` e dispara menos: 753 contra 858 por hora;
  - só os 23 atributos no tempo bastam:
    - logística: 0,62 alarme/h (0,55 com todos);
    - Random Forest de 60 × 10: 0,55 (0,34 com todos).
- **Python:**
  - `pipeline.gatilho_causal` e `montar(..., causal=True)`, com 3 testes novos;
  - `experimentos/09_exportar_pulseira.py` treina os dois classificadores e gera o modelo em C e os vetores de
    teste;
  - `resultados/pulseira.json` guarda as métricas e os limiares.
- **Firmware da pulseira:**
  - componente `fall_pipeline`:
    - biquad do ESP-DSP por eixo;
    - gatilho;
    - um buffer circular por eixo;
    - atributos;
    - Random Forest e logística;
    - custo em ciclos com `portMUX`;
  - `Kconfig`:
    - `GADGET_FALL_TRIGGER_CG` (200);
    - escolha do classificador;
    - os limiares L<sub>on</sub>/L<sub>off</sub> da histerese saíram;
  - `fall_detect` e `sp_features_compute_timed` removidos;
  - a linha `FEAT:` passa a ter os 23 atributos, P e os ciclos.
- **Contrato** ([`protocolo.md`](protocolo.md)): P(queda) no `FALL` (13 bytes), no CAN `0x0FD` (3 bytes) e
  `"prob"` no `detalhe` do alerta.
  - O hub (`espnow_link`, regras, publicação e log do CAN) foi atualizado junto.
  - O notificador mostra a confiança do modelo, e o simulador publica `prob`.
- **Verificado:**
  - testes de host do `fall_pipeline` (885 verificações):
    - o gatilho em sinais sintéticos;
    - o filtro partindo do repouso;
    - a janela logo depois do boot;
    - os classificadores sobre os atributos do Python (\|ΔP\| < 10⁻⁶);
    - o pipeline inteiro em 8 trechos da SisFall: 26 janelas, mesmos picos, atributos a ≤ 3 % da tolerância;
  - regras do hub (54), `hub_config` (60), `signal_proc` (25), notificador (12) e `pytest` do `modelo/` (16);
  - build sem avisos:
    - pulseira padrão: 38 % da partição livre, `s_pipeline` com 20 KB de RAM, floresta com 104 KB de flash;
    - pulseira com MQTT + CAN + coleta + logística;
    - hub.
- **Não verificado:**
  - nada rodou em placa;
  - o custo em ciclos e a decisão na placa ficam para a bancada ([`pendencias.md`](pendencias.md)).

### 2026-11-10 — esquema SQLite da atividade de Fundamentos de Software

- **Onde:** fora deste repositório, em `C:\Users\henri\dev\tarefa python sql` (repositório do grupo).
- **Entrega:** notebook com SQLite, classes, DAOs, Faker e JOINs, sobre o banco deste projeto. Serve de
  protótipo para o banco relacional da central.
- **Revisão do esquema do grupo:**
  - `quarto` com chave artificial + `codigo` do tópico MQTT;
  - `ilpi.site`;
  - histórico em períodos, com índice parcial único;
  - alerta com estado, fim e cuidador;
  - tabelas `STRICT` e `CHECK` de datas com `IS date()`. Com `=`, uma data inválida passava, porque `date()`
    devolve NULL.
- **Correções nos módulos do grupo:**
  - conflito de merge;
  - nomes de tabela e de coluna errados;
  - `BancoSQLite` sem importar;
  - recursão infinita em `EventoSensor.id_evento`;
  - `faker.py` encobrindo a biblioteca.
- **Notebook:** gerado dos módulos por `gerar_notebook.py`.
- **Verificação:**
  - o notebook rodou duas vezes seguidas sem erro, com os `assert`s de CRUD, injection, integridade e JOIN ×
    Python, `foreign_key_check` vazio e `integrity_check` = ok;
  - o roteiro também roda no Python 3.12 (o do Colab).
- **Pendências:** as decisões para o PostgreSQL estão no item "Banco relacional" de `pendencias.md`.

### 2026-11-10 — cascata de modelos × modelo único (teste rápido)

- **Pergunta do usuário:** vale pôr modelos em cascata ou é melhor escolher um?
- **Teste** com os escores fora da dobra do cenário A (validação por pessoa), num script só no scratchpad.
  Quedas detectadas com ≤ 1 alarme/h:

  | Variante | Resultado |
  |---|---|
  | Random Forest sozinho | 95,7 % |
  | cascata "E" de LR + RF | 96,3 % |
  | cascata "E" de LR + SVM + RF | 96,9 % |
  | média de LR + SVM + RF + CNN | 98,1 % |
  | cascata "OU" | 94,0 % (piora) |

  As combinações foram escolhidas nos mesmos dados, então os números são otimistas.
- **Cascata por custo** (LR permissivo → RF): o LR deixa só 3,2 % das janelas de atividade chegarem ao RF, sem
  perda. No ESP32 isso não é necessário: o classificador roda ~860 vezes por hora no pior caso.
- **Janela mais longa depois do impacto** (+2 s em vez de +0,8 s): AUC do RF de 0,9987 para 0,9996. A regressão
  logística vai de 92,8 % para 95,3 % das quedas com ≤ 1 alarme/h.
- **Conclusão:** manter um classificador por vez (o pipeline já é uma cascata gatilho → classificador) e testar
  a janela mais longa quando houver dados do pulso. Registrado em `pendencias.md`, no item do pipeline.

### 2026-11-10 — relatório do Q1 em LaTeX

- **Onde:** `relatorios/Semestre 2/Projeto 3/Q1/latex/`, com `main.tex` e as pastas `figuras/`, `imagens/` e
  `tabelas/`.
- **Layout:** o do relatório de Numéricos do usuário: capa com o logo da Poli e os três integrantes, contracapa,
  resumo, sumário, seções em azul e cabeçalho "EPUSP - Projeto Integrativo 3".
- **Conteúdo:** introdução (binário × caracterizador), dados, pipeline, modelos (com as equações de
  correlação, DTW, AR/ARX, mínimos quadrados e AIC/BIC), avaliação e os 13 testes, resultados, discussão,
  conclusões, limitações, referências e apêndice de reprodução.
- **Figuras e tabelas:** 19 figuras e 9 tabelas. As 6 tabelas de resultados saem dos CSVs por
  `modelo/experimentos/08_relatorio_latex.py`, que também copia as figuras.
- **Verificação:**
  - `pdflatex` duas vezes: 26 páginas, sem erro, aviso ou linha estourada (corrigidos `headheight`, a ordem
    do `tocloft` e três tabelas largas);
  - páginas renderizadas e conferidas.
- **Falta:** os docentes do S2 não estão em `relatorios/README.md`. A linha deles na contracapa aparece quando
  o macro `\docentes` for preenchido.

### 2026-11-10 — figuras explicativas do Q1

- **Script novo**, `modelo/experimentos/07_figuras_explicativas.py`, com 11 figuras em `modelo/resultados/`:
  - saturação em ±16, ±8 e ±2 g;
  - funil gatilho → classificador;
  - escores de quedas × atividades em seis métodos;
  - separação por pico, quietude e inclinação;
  - importância e ablação do Random Forest;
  - AR(12) prevendo e errando;
  - templates da correlação;
  - espectro (FFT);
  - erros por tipo;
  - os 18 ensaios próprios: sinais e matriz por método.
- **Tabela nova** `ensaios_com_alarme_A.csv`: o limiar atual dá alarme em 97–100 % dos ensaios de correr,
  pular, tropeçar e subir escada rápido; o Random Forest, em nenhum.
- **Relatório e roteiro** do Q1 passam a apontar para as figuras.
- **Verificação:**
  - os escores salvos correspondem às janelas refeitas (assert no script);
  - o Random Forest do cenário B refeito confere com `proprios_por_arquivo.csv`, arquivo a arquivo;
  - os totais da matriz batem com `proprios_resumo.csv`;
  - `pytest`: 13 passando;
  - todas as figuras abertas e conferidas (sem texto cortado ou sobreposto).

### 2026-11-10 — banco relacional da central: modelagem

- **Decisão do grupo:** banco relacional em Python + `sqlite3`, integrado à interface. Antes, o plano era
  PostgreSQL no futuro. Por enquanto só ideias e arquitetura, sem código.
- **Revisão do diagrama ER do usuário** (`idoso`, `quarto`, `historico_quedas`, `historico_quartos`,
  `historico_sensores`):
  - FKs explícitas no lado "muitos", com cardinalidade;
  - `historico_quedas` vira `alerta`, para os 7 tipos do `protocolo.md`, com uma tabela de transições;
  - `historico_sensores` vira `sensor` + `evento_sensor`, porque cada porta é um sensor e as leituras chegam
    em horas diferentes;
  - entram `pulseira` (liga a queda ao idoso) e, opcional, `cuidador`.
- **Verificação:** nenhuma; é proposta. O que falta decidir está em [`pendencias.md`](pendencias.md) (Central).

### 2026-11-09 — modelos de queda no PC (S2 P3 Q1)

- **Pastas criadas a pedido do usuário:** `dados/` (fora do git, com README) e `modelo/` (Python 3.12 via `uv`).
- **Verificação dos dados**, antes de escrever o código:
  - SisFall com 4505 arquivos íntegros, 38 pessoas; os ensaios D17 da SA15 estão com o nome D17_SE15;
  - os 18 ensaios próprios são de uma pessoa, na cintura, em ±2 g e saturados, com tempo de resolução de 10 ms
    e curtos.
  - O plano foi revisto com isso: dois cenários de faixa (±8 g e ±2 g) e janela de −1,0 s a +0,8 s.
- **Pipeline:** filtro → gatilho → janela → atributos → classificador.
  - A primeira versão do gatilho (histerese + período refratário, como o `fall_detect.c`) só deixava passar
    ~93 % das quedas: um disparo da caminhada escondia o impacto. Trocada por detecção de picos (≥ 0,5 s
    entre picos): 99,2 % com L_on = 2,0 g.
- **22 métodos comparados** com validação cruzada por pessoa (números em `modelo/resultados/resumo.md`):
  - limiar atual: 69,9 alarmes falsos/h (±8 g);
  - Random Forest: 0,4/h; regressão logística: 1,4/h; ambos com ~94 % das quedas;
  - correlação, DTW e AR como anomalia ficam atrás;
  - a CNN só com os módulos fica em 59 % das quedas com ≤ 1 alarme/h; com os 6 eixos, 94 %.
- **Nos ensaios próprios:** RF, regressão logística e SVM dão 0 alarmes falsos e perdem as quedas de joelhos.
- **Como foi verificado:**
  - 13 testes de unidade, com os exemplos numéricos dos slides (AR(2) → a₁ = 2 e a₂ = −1; DTW = 0) e o gatilho
    vetorizado igual ao laço do firmware em 50 sinais aleatórios;
  - todos os scripts rodaram do início ao fim;
  - `assert` de que nenhuma pessoa fica no treino e no teste.
  - É verificação no PC; **nada disso roda na pulseira ainda**.
- **Rascunho do relatório e roteiro da apresentação** em `relatorios/Semestre 2/Projeto 3/Q1/`.
- **Documentação atualizada:** decisões, roadmap, coleta, pendências, CLAUDE.md e os índices de aulas e
  relatórios.

### 2026-10-23 — arquivos de fabricação da PCB v1

- Gerados pelo `kicad-cli` em `hardware/placas/v1/`: Gerbers, furação (Excellon, mm), `placa-v1-jlcpcb.zip`,
  esquema em PDF, lista de materiais e render 3D, com um README que traz o pedido na JLCPCB.
- Verificado antes de gerar: DRC com 0 erros, 0 ligações faltando e 0 divergências com o esquema; ERC 0.
  Verificado nos arquivos gerados: contorno de 100,0 × 59,8 mm; 114 furos metalizados, nas quantidades que os
  footprints pedem. O teste no papel foi feito pelo usuário.
- Falta conferir a ordem dos pinos da DevKit contra a peça e fazer o pedido (`pendencias.md`).

### 2026-10-23 — PCB roteada

- O usuário terminou o roteamento. Conferido pelo `kicad-cli` no arquivo salvo e numa cópia com o plano
  repreenchido: DRC com 0 erros e 0 ligações faltando, sem divergência com o esquema; tudo no F.Cu (uma via, a
  do TP3), plano de GND inteiro, larguras como as classes de rede. Sobram avisos de serigrafia e um toco de
  trilha. O CANH passa a 0,9 mm do pino 2 do LM358 (anotado como opcional em `pendencias.md`).
- Gerado um PDF 1:1 da face de cima para o teste no papel (no scratchpad, fora do repositório).

### 2026-10-23 — plano de GND e área da antena

- Área proibida "Antena" (F.Cu e B.Cu, sem trilhas, vias e zonas) e plano de GND no B.Cu, com alívio térmico.
  Placa reduzida para 100,0 × 58,2 mm.
- DRC: os itens sem ligação caíram de 66 para 42, porque o plano ligou os pads de GND. Sobram o TP3 (pad só
  de F.Cu, precisa de via) e um `starved_thermal` no pino 44 da DevKit (a área da antena encosta nele; recuar
  a borda para X 154,5). Os 3 avisos de serigrafia do C7 continuam.
- No roteamento, as trilhas não passavam entre os pinos da DevKit (0,84 mm livres para 0,9 mm necessários).
  Decidido: pads ovais de 1,4 × 2,2 mm, afastamento `Power` em 0,25 mm e trilha de 0,25 mm predefinida.

### 2026-10-23 — fabricação na JLCPCB

- Decidido: JLCPCB, 2 camadas com furo metalizado. Regras de projeto, classes de rede e padrões de serigrafia
  propostos em `hardware/README.md` (Fabricação) e registrados em `decisoes.md`.
- Conferi os anéis de todos os pads da placa: dois footprints ficam fora do recomendado (LM35 com 0,15 mm;
  DevKit com furo de 0,8 mm). As trocas estão em `pendencias.md`.
- O usuário aplicou as trocas e as regras. Conferido pelo arquivo e pelo `kicad-cli`: DRC sem erros, sem
  divergência com o esquema; LM35 no `TO-92_Inline_Wide`, DevKit com furo de 1,0 mm, anel mínimo de 0,30 mm;
  classes de rede e restrições como propostas. Ainda sem plano de GND nem áreas proibidas.

### 2026-10-23 — posicionamento da PCB conferido

- Li o `.kicad_pcb` (placa de 108 × 64,5 mm, 30 footprints, sem trilhas). O que falta corrigir está em
  `pendencias.md` (Hardware): TPs fora da placa, área proibida sob a antena e no LM35, RC longe do GPIO 4, par
  do CAN passando pelo bloco analógico, e as fileiras da DevKit com 22,86 mm no footprint, a medir.
- Explicado como criar o plano de GND (zona no B.Cu, rede GND, alívio térmico).
- Segunda conferência, depois das correções do usuário: DRC pelo `kicad-cli` com paridade de esquema. Restam
  courtyards malformados no J1 e no J5, os valores dos TPs fora de sincronia com o esquema e ajustes de
  posição; tudo em `pendencias.md`. A DevKit foi medida com ~25,4 mm entre as fileiras.
- Terceira conferência: DRC sem erros (courtyards corrigidos, nenhuma sobreposição). Restam avisos: J1, J2, J5
  e J6 diferentes da biblioteca, valores dos TPs fora de sincronia com o esquema. Os 25,25 mm do footprint da
  DevKit foram aceitos pelo usuário.
- Quarta conferência: o footprint da DevKit foi para o `projeto.pretty` e está associado ao U1. Os courtyards
  da biblioteca ficaram abertos (sobraram linhas do soquete): removi essas linhas dos quatro footprints, com
  cópia de segurança, e conferi que a biblioteca abre no `kicad-cli`. Falta atualizar os quatro na placa e
  acertar os valores de TP1–TP4.
- Quinta conferência: a biblioteca continua certa, mas a placa ainda tem as cópias antigas de J1, J2, J5 e J6
  (7 erros de courtyard). TP1–TP4 sincronizados; TP5/TP6 ainda diferem do esquema.
- Sexta conferência: paridade com o esquema zerada (TPs sincronizados). O editor de footprint regravou o
  WCMCU-230 e o MPU6050 com linhas abertas; corrigi de novo. A placa (aberta no KiCad, com alterações não
  salvas) ainda tem as cópias antigas de J1, J2, J5 e J6.
- Com o KiCad fechado, tirei as linhas soltas de courtyard do J1 e do J5 direto no `.kicad_pcb` (cópia de
  segurança no scratchpad; J2 e J6 já estavam atualizados). DRC: 0 erros, 0 divergências com o esquema e com a
  biblioteca; só 4 avisos de serigrafia na borda. O posicionamento está fechado; próximo passo: plano de GND,
  áreas proibidas e roteamento.

### 2026-10-23 — posição do bloco analógico no layout

- `hardware/README.md`: o LM358 fica junto ao LM35, longe da DevKit (calor), e não junto ao GPIO 4. Só o RC
  fica no GPIO 4; a trilha que vai até ele leva o sinal já amplificado. Só documentação.
- Posição do LM35: numa ponta da borda dos conectores, longe do módulo e embaixo se a placa ficar em pé; recorte
  na placa, GND por trilha (sem plano em volta) e terminais longos, porque no TO-92 o calor chega pelos
  terminais.
- Posição do PIR: encaixado na placa (J2), na metade oposta à antena (disparo falso com Wi-Fi), sem componentes
  embaixo, domo saindo por um furo na tampa. O PIR saiu da lista de conectores com RC/TVS (não chega por fio).

### 2026-10-23 — I²C: troca feita e desfeita

- SCL e SDA chegaram a ser trocados (SCL no 1, SDA no 2), mas a troca foi desfeita no mesmo dia: ela tirava a
  opção do ULP ler o MPU-6050 em *deep sleep*.
- O cruzamento das trilhas até o GY-521 vai ser resolvido girando o módulo no layout.
- Continua SDA no GPIO1 e SCL no GPIO2, no firmware e no esquema. Verificado por build das duas placas e,
  no esquema, pelo netlist exportado (`J5.4`–GPIO1 SDA, `J5.3`–GPIO2 SCL) e pelo ERC (0 violações).

### 2026-10-23 — esquemático e sem buzzer

- **Esquemático da PCB única em andamento:** DevKit, LM35 + LM358, MPU-6050, HC-SR501, 2 portas, CAN
  (WCMCU-230), botão e entrada USB (10 µF + Schottky até a DevKit).
- **Sem buzzer:**
  - a sinalização local é o LED, e o alerta chega ao cuidador pela central;
  - `PIN_BUZZER = GPIO_NUM_NC` nas duas placas, e o GPIO 21 fica livre;
  - RF12, arquitetura, protocolo e hardware atualizados;
  - verificado por build das duas placas.
- **O ramo de 5 V filtrado do LM35 foi dispensado:** ficou só o desacoplamento de 100 nF.
- **Alimentação:**
  - entrada USB-C única (só com cabo A → C, o módulo não tem os resistores de CC), com 10 µF e Schottky até a
    DevKit;
  - a pulseira roda com **power bank** na mesma entrada. O circuito de bateria na placa (LiPo + TP4056 + boost)
    foi avaliado e descartado nesta versão, por tempo e tamanho;
  - firmware: `GADGET_BATTERY_SENSE` passou a vir desligado (verificado por build).

### 2026-10-21 — condicionamento do LM35

- **Documentação corrigida:** o LM35 já era alimentado com 5 V (a Tabela 4 do S1 P3 estava errada), e o
  LM358 com ±5 V, por um inversor.
- **Decisão para a PCB nova:**
  - sem o inversor: o LM358 em 5 V e GND;
  - ~~ramo de 5 V analógico filtrado~~ (dispensado em 2026-10-23: só 100 nF de desacoplamento);
  - RC de 10 kΩ + 1 µF no GPIO 4 (passa-baixa de ~16 Hz, que também protege o pino);
  - o firmware e a curva continuam; na placa, conferir 3 ou 4 pontos;
  - detalhes em [`hardware/README.md`](../hardware/README.md).

### 2026-10-21 — lista de pendências

- Criada a [`pendencias.md`](pendencias.md): a lista única do que falta, com caixas de marcar.
- As pendências e os próximos passos que estavam aqui foram para lá.
- Regra nova no `CLAUDE.md`: atualizar a lista ao fim de toda tarefa.

### 2026-10-20 (noite) — mapa de pinos da PCB única

- **Decisão:** no primeiro projeto, uma só PCB para o hub e a pulseira; só o firmware muda.
- **Mapa:** 16 sinais sem conflito, escolhidos pela aula de PCB e pela documentação do ESP-IDF v6.0.1
  ([`hardware/README.md`](../hardware/README.md), com as regras e as recomendações de esquemático). Ficaram
  livres 6 e 7 (analógico) e 39–42 (expansão); 15 e 16 ficam reservados para o cristal de 32 kHz.
- **Código:**
  - novo componente `firmware/common/pcb` (`pcb_pins.h`), com o menu PCB para a versão da DevKit;
  - os `board_pins.h` do hub e da pulseira passaram a escolher a partir dele.
- **Mudança de pinos:**

  | Placa | Sinal | Antes → agora |
  |---|---|---|
  | hub | PIR | 17 → 8 |
  | hub | portas | 18/16 → 11/12 |
  | hub | LM35 | 1 → 4 |
  | hub | CAN | 4/5 → 13/14 |
  | pulseira | I²C | 8/9 → 1/2 |
  | pulseira | INT | 10 → 17 |
  | pulseira | botão | 11 → 18 |
  | pulseira | buzzer | 12 → 21 |
  | pulseira | bateria | 2 → 5 |
  | pulseira | CAN | 4/5 → 13/14 |

- **Verificação:**
  - build sem avisos: hub, pulseira padrão e pulseira com MQTT + CAN + coleta;
  - a verificação do mapa compilada com o gcc do PC: o original passa, e cada erro é recusado com a mensagem
    certa:
    - pino repetido;
    - pino de *strapping*;
    - pino do cristal de 32 kHz;
    - LM35 no ADC2;
    - botão no JTAG (não acorda do *deep sleep*);
    - SDA fora do par do ULP.
- **`relatorios/`:** 7 PDFs tinham sumido. 4 voltaram de cópias nas pastas de cada semestre, conferidas pelo
  número de páginas. 3 precisam ser baixados de novo (Pendências).

### 2026-10-20 (tarde) — firmware nos moldes das aulas; MQTT e CAN nas duas placas; ESP-DSP

- **`aulas/`:** slides do S1 e do S2 organizados por semestre, `anotacoes.md` e `material/` removidos,
  `README.md` virou o índice dos slides (assunto e onde cada um se aplica). 11 slides apagados por engano
  foram recuperados das pastas de aula de cada semestre, fora do repositório; `CEM_Projeto_PCB.pdf` não
  tinha cópia.
- **Componentes comuns** (`firmware/common/`):
  - `net`, `mqtt_link` e `can` saíram do hub, com pinos e tópicos passados pela placa;
  - novos: `rtos_util` (`task_config.h` com as prioridades nomeadas do slide de RTOS) e `sys_events` (event
    group);
  - `protocol_can.h`: nibbles e payloads do grupo `0xF`;
  - menus genéricos: Network (Wi-Fi), MQTT, CAN bus (TWAI).
- **Revisão contra os slides:**
  - toda task com `xTaskCreatePinnedToCore` e prioridade nomeada (núcleo 1: sensores e amostragem; núcleo 0:
    rádio e protocolos);
  - estado de rede, MQTT, hora e CAN no event group;
  - filtro de glitch nas portas, no PIR e no botão;
  - `portMUX` nos indicadores.
- **CAN reescrito:**
  - fila de TX e task dona do periférico (antes só uma task podia transmitir);
  - recuperação de *bus-off*, retransmissão até o ACK, filtro de hardware para IDs `0x0GS`.
- **Pulseira:**
  - MQTT opcional: telemetria própria e reserva da queda;
  - CAN opcional de bancada (`0x0FD`, `0x0FE`);
  - CAN TX/RX nos GPIO 4/5;
  - detector provisório com histerese L<sub>on</sub>/L<sub>off</sub>;
  - componente `signal_proc`: buffer circular e atributos com `espressif/esp-dsp` 1.8.2, custo medido em ciclos.
- **Central:**
  - usuário `pulseira` na ACL;
  - consumidores do Telegraf para `pulseira/<id>/telemetria` e `pulseira/<id>/mqtt`;
  - `hora` passa a ser gravado (o parser descartava booleanos);
  - o notificador marca a queda enviada pela pulseira.
- **Defeitos achados na revisão:**
  - o CAN do hub não definia `quanta_clk_out` nem `bus_off_indicator`; com o valor 0, o driver mandava o clock
    do TWAI e o sinal de *bus-off* para o GPIO0, que é pino de *strapping* e botão BOOT. Corrigido com
    `GPIO_NUM_NC`, como no slide;
  - os indicadores liam um prazo de 64 bits sem trava: num processador de 32 bits ele pode ser lido pela metade.
    Corrigido com `portMUX`;
  - a pulseira segurava o mutex do detector durante a impressão do modo de coleta (dezenas de ms). Agora o
    mutex só cobre a soma da atividade de cada lote.
- **Verificação:**
  - build sem avisos: hub (36% livre), pulseira padrão (45% livre) e pulseira com MQTT + CAN + coleta + botão de
    teste (35% livre);
  - testes no PC: regras 53, config 60, detector 14 e `signal_proc` 25 verificações; notificador 11 testes;
  - central:
    - o usuário `pulseira` publicou em `telemetria`, `mqtt` e `alerta`;
    - as publicações dele em `porta/...`, `pulseira/<id>` e `status` foram descartadas pelo broker;
    - o InfluxDB gravou `pulseira_telemetria` e `pulseira_mqtt` com a tag `id`;
  - todas as 10 criações de task conferidas: núcleo explícito e prioridade ≤ 20.
- **Encontrado no caminho:** um script de edição gravou arquivos com fim de linha CRLF, e o `entrypoint.sh`
  do Mosquitto parou de rodar (`set: illegal option -`). Voltaram para LF; a dica ficou em
  `interface/README.md`, Problemas comuns.

### 2026-10-20 — correções e melhorias da revisão

- **Firmware comum:**
  - `firmware/common/protocol`: contrato ESP-NOW com tamanhos verificados em compilação e nomes MQTT;
  - `firmware/common/indicators`: LED WS2812 + buzzer, compartilhados pelas duas placas.
- **Hub:**
  - debounce reescrito: o nível só é lido depois de 50 ms sem bordas, e só uma mudança real é reportada;
  - portas modulares por `BOARD_DOORS`;
  - LM35 implementado;
  - CAN com autoteste no `menuconfig` e IDs `0x0F2` (temperatura) e `0x0F3+` (portas);
  - componentes novos: `rules`, `hub_config`, `net`, `mqtt_link`, `espnow_link`;
  - watchdog de 30 s com pânico e partição de app grande (`sdkconfig.defaults`).
- **Pulseira** (era só esqueleto): `mpu6050`, `fall_detect` (provisório), `espnow_tx`, `battery`, botão, buzzer
  e modo de coleta.
- **Central:**
  - `interface/` virou a central em Docker Compose;
  - a demonstração de 18/09 foi para `interface/legado/`;
  - simulador reescrito no contrato atual.
- **Documentação:** `estado.md` (este arquivo) e `coleta-de-dados.md` criados. Atualizados `protocolo.md`,
  `arquitetura.md`, `decisoes.md`, `roadmap.md`, `CLAUDE.md` e os READMEs.
- **Encontrado no teste:** o serviço Mosquitto do Windows (início automático) escuta em `127.0.0.1:1883` e
  captura conexões a `localhost`. Para usar a central em Docker, use o IP da máquina ou pare esse serviço
  (`interface/README.md`, Problemas comuns).
