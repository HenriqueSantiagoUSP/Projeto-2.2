# Pendências

**A lista única do que falta fazer.** Atualizada ao fim de toda tarefa:
- o que foi feito vai para [Concluído](#concluído), marcado, com a data e como foi verificado;
- o que surgiu entra na seção certa.

O plano por fases está em [`roadmap.md`](roadmap.md), e a fase atual e o diário em [`estado.md`](estado.md).

Um item só sai daqui quando o critério dele foi cumprido. Se ele pede bancada, compilar não basta.

## Entregas da disciplina (S2 P3)

Pedidos e prazos em [`relatorios/README.md`](../relatorios/README.md), Projeto 3.

- [ ] **Q2 (17/11):** relatório com sensores, condicionamento de sinais, interface CAN, interface sem fio e a
  placa desenvolvida (primeira interação de entrega).
  - Pronto: o relatório final, em `relatorios/Semestre 2/Projeto 3/Final/relatorio/` desde 2026-12-08 (antes, em
    `Q2/latex/`), com o título "Projeto 3 — Entrega final". Tem 96 páginas desde 2026-12-08.
    Desde 2026-11-17 traz os gestos do botão, as fotos da PCB fabricada, a seção de custo e a explicação da métrica
    de alarmes falsos.
  - **Atualizado em 2026-12-07** para a entrega final:
    - o texto com o ensaio de 24/11 e o Telegram: o resumo, a Seção 11.2, a seção de verificação (hoje a 14:
      duas linhas na tabela do que foi verificado, os parágrafos "Duas placas por ESP-NOW" e "Notificação no
      celular", o teste da placa montada com o `hwtest` no plano) e as conclusões;
    - a Seção 11.2 com o perfil do bot e uma figura de dois prints; a Seção 6 com as placas montadas e uma
      figura;
    - a data da capa e da contracapa com `\today` (a da compilação) e os docentes na contracapa.
    - **revisão de completude:** o enunciado pede sensores, condicionamento, CAN, sem fio e a placa (Seções 4,
      5, 8, 9 e 6). Entrou o que mudou depois de 17/11: o `hwtest` nas duas placas (Seções 7, 13, 15 e
      Apêndice D), o eco do CAN confirmado na placa (Seção 8), o "sem leitura" do painel e o usuário de leitura
      do Grafana (Seção 11), as placas montadas com todas as peças (Seção 14) e as contagens de testes
      conferidas de novo (números de seção de hoje, com o banco na 12);
    - as fotos: a PCB montada (hoje a Figura 19) e os dois prints do bot (hoje a Figura 36). A do serial do ESP-NOW saiu do
      plano por decisão do grupo, e o bloco comentado foi apagado.
  - **Avaliação do professor (2026-12-07):** "finalizar o relatório com os resultados e desenvolvimentos do banco
    de dados e da interface". Feito no mesmo dia: Seção 12 nova ("Banco de dados relacional e interface": modelo
    com o MER do banco, API, ponte, painel e o ensaio), com o resumo, o diagrama e a tabela da central, a
    tabela do que foi verificado, as conclusões e o Apêndice D ajustados. Depois, a pedido do grupo, a seção foi
    detalhada no nível do resto do relatório (12 páginas, 6 figuras e 11 tabelas; diário de 2026-12-07):
    arquitetura, os três bancos, as regras de integridade, o ciclo de vida do alerta, todas as rotas e os papéis,
    a ponte com o MER do SQLite e o diagrama de sequência, os quadros do painel, os testes e os 11 alertas do
    ensaio. Por fim, uma revisão de coerência levou o banco ao resto do relatório: resumo, introdução, requisitos
    novos (RF21, RF22, RNF15), arquitetura, testes, broker, verificação e conclusões.
  - A Figura 43 é o print do painel já corrigido (sem o texto de tabela vazia nas células, sem os zeros nas barras,
    com os nomes dos tipos). A Figura 35 (painel "Quartos") foi refeita em 2026-12-07 com uma rodada nova do
    simulador, e a mensagem do notificador na Seção 11.2 é a da queda dessa rodada.
  - **A instituição e o caráter social (2026-12-08, pedido do grupo):** o relatório só citava a ILPI Butantã numa
    frase. A introdução ganhou:
    - a Seção 1.2, "A instituição parceira": perfil, residentes (os graus de dependência pela RDC 283 da Anvisa),
      atividades, a demanda e a foto da fachada;
    - a Seção 1.3, "O caráter social do projeto", com a Tabela 1, que liga a demanda da instituição à resposta do
      sistema, aos requisitos e às seções.

    As conclusões ganharam "O retorno para a instituição", e o resumo, uma frase. Tudo saiu das entregas do
    primeiro semestre: não houve outro contato com a ILPI. Com a figura e a tabela novas no começo, a numeração das
    figuras e das tabelas seguintes subiu uma unidade.
  - **Revisão de completude contra os enunciados dos dois semestres (2026-12-08):** entrou o que faltava do que
    a disciplina pede:
    - a **revisão bibliográfica**, numa Seção 2 nova: quedas e o cuidado nas ILPIs (a estatística da OMS e os
      cuidadores mínimos da RDC 283), detecção de queda, redes de sensores e protocolos (com a tabela MQTT ×
      HTTP × WebSocket × CoAP do S2 P1, Q1), condicionamento e tempo real;
    - **na arquitetura:** as topologias comparadas (estrela, ponto a ponto, malha) e o papel de cada nó (S2 P1,
      Q3), e os ambientes computacionais (S1 P1, Q4);
    - **nos sensores:** os critérios de seleção e a tabela consolidada de parâmetros elétricos e funcionais (S1
      P2, Q1 e Q2);
    - **nas conclusões:** as contribuições técnicas;
    - **no caráter social:** a proteção dos dados (LGPD).

    São 13 referências novas, todas para o grupo conferir antes da entrega. Com a Seção 2 nova, as seções
    seguintes subiram um número (o banco é a 13, a verificação a 14, o custo a 15, as conclusões a 16), e as
    tabelas também. Os números de seção citados acima, neste item, são os da época de cada mudança.
  - **O sistema nas PCBs (2026-12-08, informado pelo grupo):** o hub e a pulseira gravados nas placas, e uma queda
    real até o celular e o banco. Entrou no resumo, nas Seções 12 a 14 e nas conclusões. O primeiro próximo passo
    passou a ser completar o plano nas PCBs: latências, 24 h e o ajuste do PIR. Continua com 96 páginas.
  - **Revisão final para a entrega (2026-12-08):**
    - conteúdo:
      - a linha do tempo (Tabela 8) ganhou o Q2, o Q3 e a versão final;
      - saíram duas frases no futuro, "a avaliação final repete…" e "o PIR ainda será ajustado…";
    - formatação:
      - a primeira página do sumário e a da lista de figuras ganharam o cabeçalho;
      - as Referências entraram no sumário, como no Q1;
      - o último bloco do Apêndice D não se parte mais entre duas páginas.

    As 96 páginas foram conferidas na imagem. Detalhes no diário.
  - **O projeto acabou (informado pelo grupo em 2026-12-08). Falta entregar o relatório**, depois da revisão do
    grupo, com as 13 referências novas. Recompilar no dia da entrega atualiza a data da capa (`\today`).

    Fotos que ficaram fora: a bancada CAN e a pulseira no pulso (o protótipo é a placa 2 em 1, não uma pulseira
    pronta).

## Agora: verificação em bancada

Tudo isto já está no código e compila; falta rodar na placa.

- [ ] **Hub gravado e conferido**
  - **2026-12-08, na PCB (informado pelo grupo):** gravado com todos os sensores e o ESP-NOW cifrado. A porta e o
    PIR apareceram no painel, e a queda real da pulseira abriu o alerta. Os itens abaixo não foram confirmados um a
    um;
  - preencher no `menuconfig`: Wi-Fi, broker, MAC da pulseira e chaves ([`firmware/room/README.md`](../firmware/room/README.md));
  - conferir:
    - portas com abre-fecha rápido, sem perder nem inventar estado;
    - PIR depois dos 60 s de aquecimento;
    - temperatura contra um termômetro;
    - **envio por mudança** ([`decisoes.md`](decisoes.md)): com o quarto parado por 30 min, o log mostra uma
      leitura por minuto e o MQTT recebe a temperatura só a cada 5 min. O ruído da leitura parada precisa ficar
      abaixo de 0,2 °C; se não ficar, subir o limiar (`MQTT_TEMP_REPORT_DELTA_C`) ou a média. Aquecer o LM35 com
      a mão: a mensagem sai logo que muda 0,2 °C;
    - `pulseira/<id>` no primeiro heartbeat e depois a cada 5 min; desligar a pulseira por 2 min e religar: o
      `offline` sai em 90 s, e a volta é publicada no primeiro heartbeat. **Visto no ensaio de 2026-11-24** (DevKit
      sem a PCB): o `offline` em 91 s e a volta. Falta o resumo a cada 5 min;
    - **correções da revisão de 2026-11-18:**
      - a temperatura aquecida até passar de `temperatura.max` sai na hora em que cruza o limite;
      - os sinais de vida da temperatura e da pulseira saem a cada 5 min, nunca 6;
      - com um pedido de ajuda aberto, uma queda cancelada não cala o buzzer;
      - uma pulseira que volta de offline com uma queda publica `pulseira/<id>` só com estado e rssi, sem a
        atividade de antes;
    - `status` offline (Last Will) até ~45 s depois de desligar;
  - **sem peças**, cada caso dá **um** aviso no log e o resto continua:
    - Wi-Fi sem SSID ou com senha errada (o aviso diz o motivo);
    - broker parado;
    - LM35 solto;
    - CAN sem transceptor, com o modo bancada desligado;
    - PIR, LM35 e uma porta declarados ausentes no menu "Room hub: sensors": nenhum alerta falso de inatividade
      nem de saída noturna.
- [ ] **Ensaio da demonstração com uma placa** (antes da aula; é o primeiro teste do firmware em placa).
  - **2026-11-13, na bancada (COM3, conversor CH343):**
    - a placa com o perfil demo mandou CSV a 200 Hz sem parar por 16 min;
    - parada, \|a\| bruto ≈ 4 077 contagens, ~1 g na escala de ±8 g;
    - o `demo_pulseira.py` parou de atualizar quando o link USB piscou (`SerialException`), e foi corrigido.
  - **2026-11-17, na bancada:** o perfil demo gravado, com o boot e o CSV conferidos; a placa solta numa
    almofada deu 13 disparos, todos lidos pela demo (5 quedas, 4 já avisadas, 4 abaixo do limiar), e a janela
    com "QUEDA DETECTADA" entrou no relatório (diário de 2026-11-17).
  - Ainda falta: o Grafana com `--mqtt-host` e o teste de puxar o cabo USB, abaixo.
  - **Puxar o cabo USB por 2 s com a janela aberta:** o título deve mostrar "PERDIDA, reabrindo…" e o gráfico
    voltar sozinho. A placa reinicia, porque perde a alimentação.
  - Gravar o perfil demo ([`firmware/gadget/README.md`](../firmware/gadget/README.md), "Demonstração com uma placa
    só"). No boot devem aparecer:
    - `+-8 g, +-500 dps`;
    - `fall pipeline: trigger 2.00 g, random forest…`;
    - `no hub configured … stand-alone`.
  - `interface/demo_pulseira.py --porta COMx`:
    - balançar a placa: disparos com P baixa;
    - soltar a placa de pé numa almofada e deixá-la deitada: "QUEDA DETECTADA".
  - Com a central no Docker e `--mqtt-host`: o alerta aparece no Grafana, com a P(queda).
  - Gravar a sessão com `--gravar`: ela serve de primeiro dado real do sensor.
- [ ] **Pulseira gravada e conferida**
  - **2026-12-08, na PCB (informado pelo grupo):** gravada com o MAC do hub e o ESP-NOW cifrado. Uma queda na
    almofada foi detectada e chegou ao hub, ao celular e ao banco. Os itens abaixo não foram confirmados um a um;
  - 200 Hz ± 5 ms medidos pelo modo de coleta;
  - **sem peças:** MPU solto no boot e durante o uso dá um aviso, LED vermelho lento e nenhum heartbeat, e volta
    com "MPU-6050 connected"; hub desligado dá um aviso só;
  - **faixa de ±8 g:**
    - no boot, a linha `+-8 g, +-500 dps, 200 Hz into the FIFO`;
    - parada, o eixo vertical lê ~4096 no CSV do modo de coleta (~16384 seria ±2 g);
    - uma batida passa de 3,46 g sem ficar cortada num teto plano;
  - descoberta do canal do hub (**vista no ensaio de 2026-11-24:** o PING no log do hub);
  - heartbeat aparecendo no Grafana (**2026-11-24:** heartbeats no InfluxDB e a pulseira "Online" no painel);
  - queda simulada (dois toques sem alerta, com `GADGET_BUTTON_SIMULATES_FALL`) chegando ao Telegram;
  - **gestos do botão** ([`decisoes.md`](decisoes.md), *Gestos do botão*):
    - um aperto simples não faz nada, com ou sem alerta;
    - dois toques nos 15 s depois de uma queda: `FALL_CANCEL`, alerta `cancelado` no Telegram, LED volta ao
      normal;
    - segurar 3 s fora de alerta: o LED vai a vermelho ainda com o botão apertado, e o alerta `ajuda` chega ao
      Telegram; dois toques nos 15 s seguintes o cancelam;
    - segurar durante um alerta, e dois toques fora dele, não fazem nada;
    - ficar com o botão apertado por 30 s dá um pedido só; ligar a placa com o botão apertado não dá nenhum;
    - calibrar com alguém mais velho os 3 s e o intervalo de 1 s entre os toques (`menuconfig`);
    - com o hub desligado, dois toques logo depois de uma queda ainda cancelam (a `comm` estará ocupada
      reenviando, e a task `button` mede o gesto à parte). Desde 2026-11-18, a janela conta da detecção da
      queda, e um gesto que encontra a fila cheia guarda a hora em que aconteceu: repetir com várias quedas
      seguidas e o hub desligado, para encher a fila;
  - **pipeline de queda na placa:**
    - no boot, a linha `fall pipeline: trigger 2.00 g, random forest, fall when P >= 0.73`;
    - balançar ou bater a placa gera `trigger at sample …: peak … g, P(fall) …`;
    - a linha `FEAT:` traz os 23 atributos, P, `acima`, `queda` e o custo em ciclos (esperado: bem abaixo de
      1 ms). Na demo, um disparo com `acima=1` e `queda=0` aparece como "já avisada". O perfil de demonstração
      com o `acima` compilou em 2026-11-18, mas ainda não foi gravado: a placa não estava ligada;
    - repetir com a regressão logística (`menuconfig` → Fall classifier).
  - **paridade na placa:** passar o CSV bruto do modo de coleta pelo Python (`gatilho_causal`, atributos,
    modelo) deve dar os mesmos picos e as mesmas P das linhas `FEAT:`. Falta um script que leia o log da
    serial e faça essa comparação.
- [ ] **CAN entre as duas placas**
  - pulseira com `GADGET_CAN`, modo de bancada desligado nas duas, dois transceptores e terminação;
  - quadros `0x0FD` (3 bytes, com P) e `0x0FE` no log do hub;
  - recuperação de *bus-off* tirando um fio do barramento: um aviso "CAN bus not connected" e um "connected again"
    ao recolocar.
- [ ] **MQTT da pulseira**
  - com o hub desligado, uma queda simulada chega ao Telegram "enviado pela própria pulseira";
  - com o hub ligado, chega uma só notificação;
  - sem hub (MAC vazio) e com o broker parado: uma queda, um pedido de ajuda e o cancelamento esperam o broker
    voltar e saem nessa hora (desde 2026-11-18; antes, iam só para o log).
- [ ] **As correções de erros não tratados (2026-11-13), na bancada** (só compilaram e passaram nos testes de PC):
  - **FALL atrasada:** hub desligado, queda simulada, hub religado em ~20 s. O alerta chega uma vez só, com o
    log "FALL seq … delivered late";
  - **queda depois de reinício:** queda sem "estou bem", pulseira desligada e religada, queda de novo. Chegam
    dois alertas, com `id` diferentes;
  - **MPU que reinicia:** cortar só o VCC do MPU por 1 s. Deve aparecer "MPU-6050 stopped sending samples" e,
    depois, "connected";
  - **CAN sem transceptor e sem autoteste:** um aviso só, sem pares "not connected"/"connected again" a cada
    quadro;
  - **remetente estranho:** um segundo ESP32 mandando ESP-NOW ao hub pareado. Um aviso e nenhum alerta;
  - **URI do broker vazia no hub:** um aviso "MQTT off" e o resto funcionando;
  - **notificador:** derrubar a internet por 1 min com um alerta no meio. Ele chega quando a rede volta;
    reiniciar o container com um alerta publicado nesse intervalo, e ele também chega.
- [ ] **Latência pico → MQTT ≤ 500 ms e autonomia da pulseira medidas.** É o critério de pronto da fase 7.

## Hardware

- [ ] **Custo da PCB:** o custo estimado de um quarto (`hardware/placas/v1/custo-estimado.csv`, Apêndice C do
  relatório) usa uma estimativa para a PCB (US$ 2 pelas 5 placas + frete de ~US$ 15 + impostos, ~R$ 35 por
  placa). Se o grupo achar o total pago no pedido da JLCPCB, trocar o valor no CSV e rodar o
  `12_relatorio_q2.py`. Os preços de varejo são de 17/11/2026.
- [ ] **PCB v1 montada: o que o `hwtest` não cobriu** (as duas placas passaram nele em 2026-12-07; ver Concluído).
  - **Ajustar o PIR para o quarto:** os trimpots Tx (tempo) e Sx (sensibilidade) ficam virados para fora da
    placa. Sx pelo alcance que o quarto pede, sem disparo com o quarto vazio; conferir os disparos falsos também
    com o firmware do hub, que liga o Wi-Fi.
  - **Ruído do LM35 com o CAN:** o CANH passa a 0,9 mm do pino 2 do LM358. Com a tecla `c` do `hwtest` (CAN a
    200 quadros/s), comparar o ruído do LM35 com o CAN rápido ligado e desligado, e conferir que o aviso do
    *task watchdog* não volta (a correção de 2026-12-07 só foi verificada no build; as placas passaram no teste
    sem o CAN rápido).
  - Opcional: tirar o WCMCU-230 do J1 e ver o eco sumir (a outra metade da correção do modo bancada).
  - O hub e a pulseira foram gravados nas PCBs em 2026-12-08 (informado pelo grupo). Falta repetir nelas os testes
    de "Agora: verificação em bancada".
- [ ] **Conferir a curva do LM35 na placa nova:** 3 ou 4 pontos (perto de 10, 20 e 30 °C), medindo a tensão
  no GPIO 4 depois do filtro. Se divergir, refazer a calibração e atualizar `lm35.h`.
- [ ] **Validar o LM35 com termopar sobre a PCB** (pendente desde o S1 P3; [`requisitos.md`](requisitos.md),
  RNF10).
- [ ] **Power bank da pulseira:** comprar um com **saída USB-A** e, de preferência, modo "always on" ou de baixa
  corrente.
  - Testar algumas horas ligado à placa, para ver se desliga sozinho.
  - Medir o consumo com um medidor USB.
- [ ] **Placa própria da pulseira (futuro):** LiPo 1S com proteção, carregador e regulador LDO de 3,3 V, divisor no
  GPIO 5 (`GADGET_BATTERY_SENSE`). Só então o alerta de bateria baixa volta a funcionar.
- [ ] **Entrada de 5 V da PCB:**
  - no esquema: 10 µF eletrolítico na saída V do módulo e Schottky 1N5819 do 5 V da placa até o pino 5V da
    DevKit (a faixa do lado da DevKit); polyfuse e TVS ficaram de fora (versão mínima);
  - USB-C: o módulo usado (pinos V, D−, D+, G) **não tem os resistores de 5,1 kΩ no CC** e não expõe esses
    pinos. No teste de 2026-10-23, deu 5 V só com cabo USB-A → C. Alimentar sempre com carregador USB-A de
    ≥ 2 A e cabo A → C, e escrever isso perto do conector. Para aceitar carregador USB-C, trocar por um
    módulo com os resistores.
- [ ] **Como a pulseira vai ser usada com a PCB única:** o MPU-6050 precisa ficar preso ao corpo. Decidir entre
  a placa presa ao antebraço ou o MPU num cabo curto (com o I²C a 100 kHz).
- [ ] **Transceptores CAN de 3,3 V e terminação de 120 Ω** para a bancada e para a sala.
- [ ] **Furos de fixação (M3) e pontos de teste** (5 V, 3V3, GND, GPIO 4): deixados para uma próxima versão
  da placa (decisão de 2026-10-23).

## Firmware

- [ ] ***Light sleep* na pulseira.** A estratégia depende do consumo medido. O mapa de pinos já deixa o botão
  e o INT do MPU em RTC GPIO e o I²C no par do ULP.
- [ ] **Hub sem internet:** apontar `APP_SNTP_SERVER` para o NTP local quando ele existir (ver Central).
- [ ] **País do Wi-Fi nas duas placas** (achado em 2026-11-23, na preparação do Q3).
  - Hoje fica o padrão do ESP-IDF ("01", canais 1–11). O hub segue o canal do roteador, mas a pulseira, que não
    entra na rede, não consegue mudar para o 12 nem para o 13, e não acharia um hub num roteador nesses canais.
  - Correção: `esp_wifi_set_country_code("BR", …)` no `net`, com o país no `menuconfig` (menu "Network").
  - Deixado para depois da apresentação. Até lá, a rede da demonstração fica num canal de 1 a 11.
- [ ] **CAN de outros grupos da sala no MQTT:** hoje só vai para o log; falta definir os tópicos em
  [`protocolo.md`](protocolo.md) §4.
- [ ] **Decidir: tirar do treino as janelas que passam da borda do ensaio** (item 19 da revisão de 2026-11-13).
  - Hoje o `montar` completa a janela repetindo a última amostra, o que imita "corpo parado". O firmware nunca vê
    isso, porque o sinal não acaba.
  - São 55 de 10 939 janelas de atividade da pulseira (0,5 %) e 134 de 12 472 na comparação; nenhuma de queda.
  - Medido sem elas: Random Forest de 0,55 para 0,48 alarme/h (95,1 → 95,9 % das quedas); regressão logística
    de 0,62 para 0,41 alarme/h (94,9 → 95,7 %), passando o Random Forest.
  - Corrigir exige regenerar o modelo da pulseira, os vetores, os números da apresentação, os resultados (03, 04,
    06, 07, 11) e as conclusões que citam esses números.
- [ ] **Retreinar o pipeline de queda com os dados do pulso** (depende da coleta, em "Dados e avaliação").
  - O modelo na pulseira foi treinado na SisFall (cintura, ±8 g): é provisório.
  - Com os dados do pulso:
    - refazer a varredura do gatilho (`02_gatilho.py`) e ajustar `GADGET_FALL_TRIGGER_CG`;
    - rodar `09_exportar_pulseira.py`, que gera o modelo e os vetores de teste juntos;
    - rodar os testes de host do `fall_pipeline`;
    - comparar de novo Random Forest, SVM e regressão logística (`11_svm_pulseira.py`). Na SisFall os três
      empatam (ver [`decisoes.md`](decisoes.md), 2026-11-13); o SVM só entra no firmware se ganhar com folga,
      porque precisa de outro classificador em C.
  - Avaliar no pulso se os atributos de frequência voltam. Na cintura, os de FFT e de AR juntos levam o Random
    Forest da pulseira de 0,55 para 0,34 alarme/h; na comparação, só os de FFT o levam de 0,76 para 0,48, com as
    mesmas ~95,5 % das quedas. Exigem FFT no C e testes de paridade dela.
  - **A decidir com os dados do pulso** (teste rápido de 2026-11-10 na SisFall, cenário A, script só no
    scratchpad):
    - **janela de +2 s depois do pico:** na regressão logística, quedas com ≤ 1 alarme/h passam de 92,8 % para
      95,3 % e os alarmes/h caem de 1,4 para 0,8. Exige buffer de ≥ 600 amostras e atrasa a decisão em ~1 s;
    - **cascata "E" (regressão logística e Random Forest precisam concordar):** de 95,7 % para 96,3 % das
      quedas com ≤ 1 alarme/h. Ganho pequeno, escolhido nos mesmos dados; só vale se os alarmes falsos no
      pulso pedirem.

## Central

- [ ] **Envio por mudança na central:** com o Docker no ar, rodar o simulador e conferir que os painéis de
  temperatura, atividade e bateria aparecem com os pontos espaçados (um a cada 5 min, ou a cada 0,2 °C) e que o
  InfluxDB recebe ~12 pontos de temperatura por hora com o quarto estável.
  - Em 2026-11-17, com intervalos acelerados (temperatura medida a cada 5 s, resumo da pulseira a cada 60 s), os
    painéis apareceram e o InfluxDB gravou 6 pontos de temperatura em 14 min, só nas mudanças de 0,2 °C.
  - Falta a conta com os intervalos reais (60 s e 5 min), numa rodada de 1 h.
- [ ] **Painel no Grafana para `pulseira_telemetria`**, a telemetria que a pulseira publica direto (hoje ela só
  é gravada).
- [ ] **Servidor NTP local** (no Raspberry Pi ou num container da central), para a ILPI funcionar sem internet.
- [ ] **Estado atual do painel com o hub conectado há mais de 30 dias** (limite achado em 2026-11-23,
  [`decisoes.md`](decisoes.md), *Estado atual no painel*). Os painéis do topo só mostram o que chegou depois do
  `status` "online" da conexão atual, e a retenção de 30 dias apaga esse ponto. O mesmo já acontecia com uma porta
  parada há mais de 30 dias. Opções: o hub republicar os estados retidos uma vez por dia, ou guardar o `status`
  mais tempo.
- [ ] **Estado atual do painel com o hub de verdade:** conferir, no ensaio do Q3, que os estados aparecem logo
  depois que o hub conecta e que somem ("sem leitura") quando ele cai. Só foi testado com dados sintéticos.
- [ ] **Banco relacional: melhorias** (a integração foi feita em 2026-12-07; ver Concluído). No repositório de
  Fundamentos, **só depois da entrega de lá em 09/12**, e depois copiar de novo a parte que roda para
  `interface/banco` (passos em `interface/banco/README.md`):
  - `alerta.detalhe` em `JSONB` (hoje `TEXT`; o painel converte com `::jsonb`);
  - o estado "reconhecido" (o cuidador viu e está indo) e uma tabela de transições (auditoria); hoje "resolvido"
    mistura "a condição acabou" (hub) e "um cuidador atendeu", separados só pelo `id_cuidador`;
  - "ocupantes do alerta" e o histórico pelo dia em UTC: entre 21h e 24h em São Paulo, o dia UTC já é o seguinte;
  - o estado do hub e da pulseira (online/offline, bateria, rssi, atividade), hoje só no InfluxDB;
  - retenção ou expurgo das leituras no PostgreSQL;
  - filtro `id_origem` em `GET /alertas` (liga o alerta do banco ao do MQTT e do Telegram);
  - chave por dispositivo, com revogação; TLS se a API sair da máquina;
  - no MER do relatório de lá (`relatorio/gerar_mer.py`), a seta `pulseira` → `idoso` passa por cima da tabela
    `alerta`. No relatório do Q2 isso já foi contornado (`Final/relatorio/gerar_mer.py`, com um caminho próprio para a
    seta); lá, o mesmo caminho entra em `CAMINHOS_POSTGRES`. Fica com o grupo decidir se corrige antes da entrega;
  - documentação de lá: no `docs/api.md`, a resolução de alerta aparece com o papel "consulta", mas pede a chave
    de administração (anotado nas pendências de lá). O item da integração no Concluído de lá, que ainda citava o
    submódulo, foi corrigido em 2026-12-07.

  No projeto: a fila de envio da ponte guarda o que já foi enviado para sempre (como o controlador); um expurgo
  das linhas enviadas antigas evitaria o SQLite crescer sem fim.

## Dados e avaliação

- [ ] **Fase 8 — coleta de dados**, pelo protocolo de [`coleta-de-dados.md`](coleta-de-dados.md). Pronto quando
  existir um conjunto de dados descrito e reprodutível.
  - Já existem a SisFall e 18 ensaios próprios ([`dados/README.md`](../dados/README.md)).
  - Os ensaios próprios são da cintura, em ±2 g (saturam), curtos e sem metadados.
  - Falta a coleta **no pulso**, com o firmware atual (±8 g), várias pessoas, ensaios de ≥ 10 s com ≥ 3 s
    depois da queda e `metadados.csv`.
  - As quedas de joelhos foram as que os modelos perderam nos ensaios próprios: incluir mais delas.
- [ ] **Limiar de operação do modelo** calibrado numa validação separada. O de `modelo/` sai da curva ROC dos
  escores fora da dobra, e só serve para comparar os métodos.
- [ ] **Fase 9 — avaliação:**
  - latências e disponibilidade;
  - sensibilidade e especificidade do limiar provisório;
  - falsos alarmes por dia;
  - cobertura da pulseira pelo `rssi`;
  - 24 h sem reinício.

  Pronto quando existir a tabela de resultados.

## Repositório

- [ ] **Baixar de novo 3 PDFs** de `relatorios/Semestre 2/Projeto 2/`: `Entrega 1.pdf`,
  `EnunciadoProjeto 2_parcial.pdf` e `EnunciadoProjeto 2_PCB.pdf`. Foram apagados por engano e não têm cópia no
  disco.
- [ ] **Fim de linha na cópia de trabalho:** o `core.autocrlf=true` do sistema faz o checkout em CRLF (o
  repositório está em LF). Um `.gitattributes` com `* text=auto eol=lf` e um `git add --renormalize .` deixam a
  cópia em LF também.

## Futuro (sem data)

Detalhes em [`roadmap.md`](roadmap.md), seção Futuro.

- [ ] Modelo preditivo de queda, no lugar do limiar provisório. Primeira versão desenvolvida e comparada no PC
  (ver Concluído, 2026-11-09); falta embarcar (ver Firmware) e treinar com dados do pulso.
- [ ] Nuvem: bridge do Mosquitto com TLS.
- [ ] App ou web do cuidador, com reconhecimento de alertas.
- [ ] OTA.
- [ ] Configuração da pulseira pelo hub (mensagem `CONFIG` do ESP-NOW).
- [ ] Cobertura além do quarto: vários hubs e roaming da pulseira.

## Concluído

O mais recente no topo.

- [x] **Apresentação final** (semana de 07/12): 15 min de slides, depois ~5 min de demonstração nas PCBs, com a
  placa em exposição. O formato veio do grupo; o enunciado do Projeto 3 não fala dela. Em 2026-12-08, o grupo
  informou que o projeto acabou e que só falta entregar o relatório. A data da apresentação não foi registrada.
  - Prontos em 2026-12-08, em `relatorios/Semestre 2/Projeto 3/Final/`:
    - os slides (`apresentacao/main.tex`);
    - o roteiro, com a fala de cada slide, a demonstração e os planos B (`roteiro-apresentacao.md`).
  - **Ensaio feito em 2026-12-08** (informado pelo grupo):
    - o hub e a pulseira gravados nas PCBs;
    - o `PULSEIRA_REAL` no `.env`;
    - a sequência do roteiro funcionando, com a queda real até o celular e o banco.

    O slide 18, o roteiro e o relatório final foram atualizados no mesmo dia (diário). As placas ficaram gravadas
    pelos builds padrão (`firmware/room/build`, `firmware/gadget/build`).
  - O projeto termina nesta apresentação: os slides não têm "o que falta" nem "próximos passos" (decisão do grupo
    em 2026-12-08). O relatório mantém os próximos passos, que o enunciado do relatório final pede.
  - A revisão dos slides pelo grupo.
- [x] **2026-12-08 — Queda real da pulseira até o banco relacional, nas PCBs** (RF21, RF22;
  [`requisitos.md`](requisitos.md), plano de avaliação). O grupo informou que o ensaio da demonstração final
  funcionou:
  - o hub e a pulseira gravados nas PCBs;
  - uma queda pelo ESP-NOW até o Grafana, o celular e o PostgreSQL, com o residente da pulseira real
    (`PULSEIRA_REAL`);
  - o atendimento pela API, no painel.

  Antes, isso só tinha sido feito com o simulador. Os tempos desse caminho não foram informados. O relatório final, o
  slide 18 e o roteiro foram atualizados (diário de 2026-12-08).
- [x] **2026-12-08 — Slides e roteiro da apresentação final**, em `relatorios/Semestre 2/Projeto 3/Final/`.
  - **Slides** (Beamer 16:9, com o tema da apresentação do Q1): 21 slides para os 15 min. Vão da motivação e da
    ILPI Butantã aos sensores, ao condicionamento, à PCB, ao firmware, às regras, ao CAN, ao sem fio, à detecção de
    queda, à central e ao banco, e terminam no caminho de uma queda, na verificação, no custo e nas conclusões.
  - No mesmo dia, a pedido do grupo:
    - saíram os 9 slides de reserva para as perguntas e o "Perguntas?" do slide final. As respostas curtas
      continuam no roteiro;
    - os slides acompanharam o relatório revisado:
      - a estatística da OMS no slide 2;
      - o "Caráter social" no slide 3;
      - o slide 5 novo, "O que a literatura mostra";
      - os critérios dos sensores;
      - no slide do sem fio, as alternativas ao MQTT e a topologia.

      O slide do custo saiu, e o custo virou um tópico nas conclusões. Continuam 21 slides e ~15 min de fala;
    - os slides foram reescritos só com tópicos curtos, figuras e diagramas (a classe passou a 11pt). A explicação
      fica na fala do roteiro.
  - Os diagramas, as figuras e os números vêm do relatório final por `\input` e `\graphicspath`, sem cópia. A foto
    da fachada da ILPI veio da entrega do S1 P1 (quesitos 1 e 2); desde 2026-12-08 ela fica no relatório
    (hoje em `Final/relatorio/imagens/`), que também a usa.
  - **Roteiro:** a fala de cada slide, com o tempo-alvo e o que cortar se atrasar, e as respostas às perguntas
    prováveis. A demonstração nas PCBs tem a preparação, a montagem, a sequência de 5 min e os planos B.
  - Verificado:
    - `pdflatex` duas vezes, sem erros e sem *overfull*;
    - os slides renderizados e conferidos um a um na imagem (os 30 da primeira versão; depois, o slide final);
    - os números conferidos com o relatório final;
    - a fala contada por script: ~1.960 palavras, ~15 min a 130 palavras/min (~13,5 min sem os trechos
      marcados para cortar); a sequência da demonstração soma 5 min;
    - os links do roteiro conferidos por script.
  - Não verificado: a demonstração nas PCBs. O hub e a pulseira ainda não foram gravados nelas (item acima, em
    Entregas).

- [x] **2026-12-07 — Banco relacional: só a parte que roda no projeto** (pedido do grupo: o submódulo trazia o
  repositório de Fundamentos inteiro, com o relatório e o enunciado de outra disciplina). O submódulo saiu, e
  `interface/banco` passou a ter só a API (sem os testes), os dois DDL e a fila de envio que a ponte usa, copiados do
  commit `ab4fcf2` de lá; origem e como atualizar em `interface/banco/README.md`. Decisão em
  [`decisoes.md`](decisoes.md), *Banco relacional na central*.
  - Verificado: testes no PC (ponte 12, cadastro 7) passando sem o Faker; a imagem da API construída da cópia saiu
    igual à anterior; API e ponte recriadas e no ar; um alerta de teste publicado no MQTT chegou ao PostgreSQL (201 e
    200, residente deduzido) e foi apagado depois; os MER gerados de novo, idênticos; relatório recompilado.
- [x] **2026-12-07 — Banco relacional na central** (pedido do professor na avaliação do Q2: os resultados do banco
  de dados e da interface). O trabalho de Fundamentos de Software (PostgreSQL + API Flask) entrou como submódulo
  (`interface/banco`; no mesmo dia, trocado pela cópia só da parte que roda, ver o item acima); o projeto ganhou a
  ponte MQTT → API (`interface/ponte`), o cadastro da pulseira real (`banco-cadastro`), o papel só de leitura e o
  painel "Alertas e atendimentos" no Grafana. Decisões em [`decisoes.md`](decisoes.md), *Banco relacional na
  central*. Fecha o item "Backend + PostgreSQL" de Futuro; o que falta dele (o estado "reconhecido", a auditoria)
  está em "Banco relacional: melhorias".
  - Verificado:
    - testes no PC: ponte 12 e cadastro 7, com dois erros plantados na ponte pegos;
    - na central em Docker, com o simulador: os 7 alertas de uma rodada (queda cancelada, queda e ajuda ativas,
      saída noturna, banheiro, temperatura, pulseira sem sinal) no PostgreSQL com o estado, o início, o fim e o
      residente certos, ~2 s depois de publicados; nenhuma rejeição;
    - API parada por ~45 s: a ponte esperou 10, 20 e 40 s e entregou os 8 pendentes na volta; ponte parada: os 3
      alertas do intervalo chegaram quando ela voltou (sessão persistente); SQLite da ponte igual ao PostgreSQL
      (11 alertas, 21 leituras, todos enviados);
    - cuidador: três alertas resolvidos pela API (200), resolver de novo dá 409, com a chave de consulta 403; o
      relatório de atendimentos com 3,1 e 3,7 min em média;
    - Grafana: a fonte PostgreSQL com o papel só de leitura ("Database Connection OK"), as 8 consultas do painel
      rodando pelo próprio Grafana, o `visitante` abre o painel e não apaga a fonte (403);
    - notificador e Telegraf sem erro no mesmo ensaio;
    - segunda rodada com os dois quartos ao mesmo tempo, cada um com a sua pulseira (`simulador.py --pulseira`,
      novo): 15 mensagens de alerta sem rejeição e mais dois atendimentos, para o painel ter os dois quartos.
  - Não verificado: uma queda da pulseira real, pelo hub, chegando ao banco (a pulseira `471180` está cadastrada e
    vinculada a um residente do `quarto101`).

- [x] **2026-12-07 — PCB v1 montada e conferida com o `hwtest`.** As duas placas foram soldadas pelo grupo,
  iguais e com todas as peças (foto na Seção 6 do relatório do Q2).
  - Verificado pelo usuário com o `hwtest`, nas duas placas: os 8 itens OK (LM35, PIR, portas 1 e 2, botão,
    MPU-6050, INT do MPU e eco do CAN pelo WCMCU-230). Na primeira rodada, o LM35 e o PIR falharam juntos porque
    o 5 V da USB-C da PCB não chegava.
  - Durante o teste apareceu um defeito do próprio `hwtest` (o *task watchdog* com o CAN rápido), corrigido
    (diário de 2026-12-07).
  - O que o teste não cobriu ficou em Hardware: ajuste do PIR para o quarto, ruído do LM35 com o CAN, firmwares
    de verdade nas PCBs.
- [x] **2026-12-07 — Fiação de bancada com os pinos novos: dispensada.** As PCBs montadas já usam os pinos
  novos (hub: LM35 no 4, CAN no 13/14, PIR no 8, portas no 11/12; pulseira: I²C no 1/2, INT no 17, botão no 18).

- [x] **2026-12-02 — Bot do Telegram funcionando, latência medida (RF19, RNF04).** Bot "Alerta Quarto"
  (`@alerta_quarto_bot`), com a identidade em `interface/notificador/bot/`; token e `chat_id` (conversa particular)
  no `.env`. Para uma equipe, trocar pelo `chat_id` de um grupo com o bot.
  - Verificado com a central em Docker e o simulador:
    - três quedas (15:30:18, 15:32:57 e 15:33:39) chegaram ao celular;
    - o notificador recebeu cada uma no mesmo segundo da publicação, e o Telegram aceitou na primeira tentativa
      (nenhuma linha de falha no log);
    - **latência de 1,43 s** do ENTER no simulador à notificação no celular, medida com cronômetro pelo usuário
      (uma medição; meta ≤ 5 s).
  - Para a avaliação (fase 9): repetir umas 10 vezes, para dar média e máximo, e medir também com a queda saindo da
    pulseira.

- [x] **2026-11-24 — Q3 apresentado em sala:** a comunicação sem fio com os sensores (pulseira → ESP-NOW → hub
  → MQTT → central), em duas DevKits sem a PCB: a pulseira só com o MPU-6050 e o hub só com o PIR. Roteiro em
  [`relatorios/Semestre 2/Projeto 3/Q3/roteiro-demonstracao.md`](<../relatorios/Semestre 2/Projeto 3/Q3/roteiro-demonstracao.md>);
  perfil do hub em `firmware/room/sdkconfig.demo.defaults`.
  - Verificado: a apresentação foi informada pelo usuário (2026-12-02). No ensaio do mesmo dia (registrado em
    2026-12-02, detalhes no diário):
    - o hub conectou ao Wi-Fi e ao MQTT da central em Docker;
    - a pulseira achou o hub (PING no log do hub) e os heartbeats chegaram ao InfluxDB;
    - desligada a pulseira, o `offline` saiu 91 s depois da última mensagem, e a volta foi publicada.
  - Não aparece nos registros: uma queda pelo ESP-NOW até a central.

- [x] **2026-11-27 — Usuário de leitura no Grafana.** A cada `docker compose up`, o serviço `grafana-visitante`
  cria ou atualiza o usuário `visitante` (senha `visitante`, papel Viewer) e termina
  (`interface/grafana/visitante.py`).
  - Verificado:
    - 10 testes com uma API falsa, com um erro plantado pego;
    - na central em Docker: o primeiro `up` criou o usuário, e o segundo o atualizou;
    - como visitante: o login com `visitante`/`visitante` funciona, o papel é Viewer, o painel abre (200), criar
      uma pasta é recusado (403), e uma senha errada também (401).
- [x] **2026-11-27 — Teste de hardware da PCB (`firmware/hwtest`).** Um firmware só lê todas as peças da placa
  e mostra na serial se cada uma funciona:
  - LM35 (mV, °C e ruído), PIR, portas 1 e 2 e botão;
  - MPU-6050 (taxa, \|a\|, eixos) e INT (pulsos/s);
  - CAN (eco pelo transceptor);
  - LED com o resumo.

  Tem teclas para o CAN rápido, a varredura do I²C e recomeçar.
  - Verificado:
    - build sem avisos (286 KB, 73 % da partição livre);
    - testes de host do `hwtest_checks`: 81 verificações, com um erro plantado pego;
    - hub e pulseira compilam sem avisos depois da correção do texto do CAN.
  - Rodou nas duas PCBs soldadas em 2026-12-07, com os 8 itens OK (Concluído, acima).
- [x] **2026-11-23 — Repositório no GitHub com o e-mail privado.** O GitHub
  (`https://github.com/HenriqueSantiagoUSP/Projeto-2.2`, público) já tinha recebido os 33 commits até
  "aulas/ fora do histórico", num push feito fora destas sessões, com o Gmail pessoal como autor.
  - A pedido do usuário, os 35 commits foram reescritos com o noreply do GitHub
    (`236665487+HenriqueSantiagoUSP@users.noreply.github.com`) e enviados com *force push*. O noreply ficou
    configurado neste repositório (`git config user.email`).
  - **Não some de tudo:** o GitHub ainda pode mostrar os commits antigos por link direto e no registro de
    atividade, e quem já tinha clonado tem a cópia antiga; essa pessoa precisa clonar de novo.
  - **Conferido antes do envio:**
    - nenhum `.env`, `sdkconfig`, senha ou chave do ESP-NOW em commit algum (8 valores reais procurados no
      histórico);
    - a árvore final igual à de antes;
    - `git fsck` sem erros;
    - os hashes citados nas mensagens e nos documentos trocados pelos novos.
  - O relatório do Q2 cita o endereço (Apêndices C e D), e os caminhos citados existem lá.
- [x] **2026-11-23 — Painel "Quartos": o estado atual é só o da conexão atual do hub.** Antes, os painéis do topo
  mostravam o último valor dos últimos 30 dias, e a rodada do simulador de 17/11 aparecia como se estivesse
  conectada (a pulseira "Online", portas e temperatura).
  - Agora presença, portas, pulseira e temperatura só valem depois do `status` "online" da conexão atual, e a
    temperatura também só se chegou nos últimos 15 min. Com o hub offline, mostram "sem leitura".
  - Verificado:
    - 13 casos com dados sintéticos no InfluxDB, e dois erros plantados pegos;
    - os dados reais dão "sem leitura";
    - o Grafana carrega e executa as consultas.

    Falta o hub de verdade (item na Central).
- [x] **2026-11-18 — Revisão do relatório do Q2 e correções** (nota da revisão: 8,5; detalhes no diário):
  - o Resumo deixou de misturar os dois pontos de operação;
  - a vírgula decimal nas fórmulas saía com espaço (`icomma`), e os coeficientes do filtro ficaram legíveis;
  - trechos desatualizados: as medições a cada 60 s, a temperatura que só sai quando muda ou cruza um limite,
    as contagens de testes, os testes no Apêndice D e o uso de memória medido de novo;
  - o RNF12 voltou à Tabela 2;
  - a 12.2 ganhou o ensaio de 17/11 na placa;
  - a 11.3 não promete mais o Telegram sem o bot;
  - a captura da demo foi refeita pelo usuário, com o firmware corrigido.
  - Verificado: `pdflatex` sem erros, sem referência indefinida, sem caractere faltando e sem *overfull*
    (72 páginas); as páginas mudadas conferidas na imagem, e nenhum decimal com espaço no texto do PDF.

- [x] **2026-11-18 — Correções da revisão de código** (`e6379cd..604a13c`; detalhes no diário):
  - **pulseira:**
    - um gesto que encontra a fila cheia guarda a hora;
    - a janela da queda conta da detecção;
    - sem hub e com MQTT, o alerta e o cancelamento esperam o broker;
    - a FEAT traz `acima`;
  - **hub:**
    - o buzzer só para sem queda ou ajuda aberta;
    - a volta de offline não republica a atividade velha;
    - a temperatura sai ao cruzar um limite;
    - o sinal de vida não escorrega para 6 min;
  - **demo:** cancela só o tipo que a placa cancelou;
  - **relatório:** a data dos preços vem da planilha.
  - Verificado:
    - testes de host (regras 87, `report` 28, com um erro plantado pego em cada um; os demais sem mudança);
    - demo 26 e notificador;
    - builds sem avisos (hub; pulseira padrão, demonstração, sem hub com MQTT, com hub e todas as opções);
    - o script 12, sem diferença nas tabelas.
  - Falta a bancada: os itens do hub, da pulseira e do MQTT da pulseira acima.

- [x] **2026-11-17 — Disparos que sumiam na demo:**
  - **causa:** a linha FEAT era cortada pelas linhas CSV, e a demo a descartava (4 de 11 numa sessão gravada,
    uma delas uma queda avisada);
  - **correção:** a linha agora sai num `printf` só. A demo também mostra como "já avisada" a queda que cai na
    espera de 5 s depois de outra, que antes aparecia como "não";
  - **verificado na placa:** numa sessão nova gravada, os 13 disparos do log chegaram com a FEAT inteira, e a
    demo leu os 13. Nenhuma linha CSV chegou quebrada. Os builds da pulseira saem sem avisos, e os 24 testes da
    demo passam.

- [x] **2026-11-17 — Painel "Quartos" conferido no navegador,** com a central em Docker e o simulador. Saíram
  quatro defeitos, corrigidos:
  - o Telegraf não gravava a pulseira;
  - a tabela de alertas dava erro do Flux;
  - os quadros de estado mostravam a hora;
  - a presença aparecia como `_value` e `id`.

  A captura do painel entrou no relatório do Q2 (Seção 11.1). Detalhes no diário.
  - Verificado: dados no InfluxDB conferidos por consulta; todos os painéis preenchidos na captura; o
    notificador formatou os 8 alertas da rodada, inclusive o `ajuda` e o cancelamento.

- [x] **2026-11-17 — Envio por mudança (temperatura e pulseira):** o hub mede a temperatura a cada 60 s e só a
  publica (MQTT e CAN) quando ela muda 0,2 °C ou a cada 5 min; `pulseira/<id>` sai no primeiro heartbeat e
  depois como resumo a cada 5 min (a telemetria opcional da pulseira também). Componente comum novo
  `firmware/common/report`. Detalhes em [`decisoes.md`](decisoes.md) e no diário.
  - Verificado: builds sem avisos (hub; pulseira padrão, demo e com MQTT); testes de host (`report` 23, com seis
    erros plantados pegos; os demais sem mudança); notificador e demo; o simulador, com a publicação
    interceptada, deu 12 mensagens de temperatura em 1 h estável (eram 120) e 15 numa rampa de 3,6 °C;
    relatório recompilado.
  - Falta: a bancada (item do hub) e a central no Docker (item da Central).

- [x] **2026-11-17 — Gestos do botão da pulseira:** dois toques = "estou bem" (cancela a queda ou o pedido de
  ajuda nos 15 s); segurar 3 s = pedido de ajuda (`HELP` → alerta `ajuda`); aperto simples não faz nada. No
  firmware das duas placas, no contrato, na central, na documentação e no relatório do Q2. Detalhes em
  [`decisoes.md`](decisoes.md) (*Gestos do botão*) e no diário.
  - Verificado: builds sem avisos (hub; pulseira padrão, demo e com todas as opções); testes de host
    (`button_gesture` 42, regras 82, `hub_config` 60, `fall_pipeline` 885, `signal_proc` 25); notificador 22 e
    demo 19 testes; uma janela da demo renderizada com a faixa nova; relatório recompilado.
  - Falta a bancada: item "Pulseira gravada e conferida", gestos do botão.

- [x] **2026-11-17 — "Pulseira" no lugar de "vestível" em todo o projeto,** inclusive no contrato MQTT
  (tópicos, alerta `pulseira_offline`, usuário do broker). Detalhes em [`decisoes.md`](decisoes.md) e no diário.
  - Verificado: builds sem avisos (hub e pulseira em três perfis), testes de host, do notificador, da demo e do
    modelo, e o relatório do Q2 recompilado.
  - Central em Docker com os tópicos novos: conferida em 2026-11-17 (item acima). O Telegraf não gravava
    `pulseira/<id>` por causa da sessão persistente, e foi corrigido.

- [x] **2026-11-16 — Relatório do Q2 escrito** (primeira versão do relatório final,
  `relatorios/Semestre 2/Projeto 3/Q2/latex/`, 66 páginas). A entrega segue em "Entregas da disciplina".
  - Gerado por `modelo/experimentos/12_relatorio_q2.py`: gráficos dos sensores, tabelas, números e PCB (renders,
    camadas, folhas do esquema, ERC e DRC).
  - Diagramas em TikZ/circuitikz; espaços marcados para as fotos que o grupo vai tirar.
  - Verificado:
    - o ajuste dos 22 pontos do LM35 reproduz a curva do firmware (`assert` no script);
    - o biquad do gráfico é o do `fall_model.c`;
    - o DRC rodado de novo deu 0 erros, 0 ligações faltando e 0 divergências (2 avisos de serigrafia); o
      ERC, 0;
    - o tamanho dos firmwares saiu do `idf.py size` (hub, pulseira sem hub e um build de teste com ESP-NOW);
    - `pdflatex` sem erros, sem *overfull* e sem referência indefinida;
    - as páginas conferidas na imagem;
    - a macro das fotos testada com e sem o arquivo.
- [x] **2026-11-16 — S2 P3 Q1 entregue e apresentado** (relatório em LaTeX e 22 slides). Informado pelo grupo.
- [x] **2026-11-16 — PCB v1 entregue (S2 P2, 16/10), fabricada e em mãos.** Informado pelo grupo. A montagem
  e os testes seguem em Hardware.
- [x] **2026-11-16 — `aulas/` fora do git.** Os slides ficam só no disco de cada um: `aulas/` no `.gitignore`
  e removida do índice (`git rm -r --cached`; os 18 arquivos continuam na pasta). Verificado: `git check-ignore`
  e a contagem dos arquivos no disco.
- [x] **2026-11-13 — Erros não tratados: 32 achados da revisão de código e 6 menores corrigidos.**
  - O que mudou e por quê está em [`decisoes.md`](decisoes.md) (2026-11-13). Os pontos de contrato (`seq`
    aleatório no boot, a FALL reenviada até entregar, a queda reconhecida por `seq` e `uptime_ms`) estão em
    [`protocolo.md`](protocolo.md) §3.
  - Testes novos:
    - regras: queda nova depois de a pulseira reiniciar;
    - notificador: alerta com dados inesperados, erro HTTP fora de `OSError`, mensagem recusada, espera pela
      internet, sessão persistente;
    - demo: porta ocupada no início;
    - modelo: os dois formatos de ensaio próprio, `nan`, tempo que recomeça, arquivo desconhecido, pasta
      ausente, cache da SisFall, classe única, limiar infinito, gatilho sem 99 %.
  - Verificado:
    - build sem avisos: pulseira padrão, demo e completo (MAC, MQTT, CAN, coleta); hub;
    - um MAC malformado ("aa:bb:cc:dd:ee") falha o build com a mensagem certa;
    - testes de host: regras 62, `hub_config` 60, `fall_pipeline` 885, `signal_proc` 25; notificador 19;
      demo 15; `pytest` do modelo 30;
    - o `09` reorganizado gera o mesmo modelo e os mesmos vetores (só a data do cabeçalho mudou);
    - os ensaios próprios saem idênticos pelo leitor novo;
    - o `04` dá os mesmos resultados, com a coluna `ensaios_adl` nova;
    - o `08`, rodado numa pasta temporária, dá as mesmas legendas (o relatório entregue não foi regenerado).
  - Não verificado: nada em placa (ver "As correções de erros não tratados" em "Agora: verificação em bancada").
  - Pendente: a decisão sobre as janelas de borda (Firmware).
- [x] **2026-11-13 — `demo_pulseira.py` não congela mais quando a USB pisca.** Na bancada, o gráfico parou
  depois de ~16 min. A placa continuava mandando dados (conferido abrindo a COM3), mas a thread de leitura tinha
  morrido com `SerialException: GetOverlappedResult failed (Acesso negado)`.
  - A leitura agora reabre a porta a cada 1 s, sem o pulso de reset, e o título mostra "PERDIDA, reabrindo…".
  - Uma linha que dá erro é ignorada (e avisada uma vez no terminal), em vez de parar a leitura.
  - Linhas estragadas (números emendados, `inf`) são descartadas.
  - O sinal do gráfico tem um teto em pontos, para um tempo absurdo não fazê-lo crescer.
  - Verificado:
    - 5 testes novos em `test_demo_pulseira.py` (14 no total), que falhavam antes da correção, um deles na
      mesma linha do `Traceback`;
    - 30 min simulados, com uma linha absurda: no máximo 2 400 pontos;
    - 200 mil linhas estragadas, sem nenhuma exceção;
    - leitura da placa real na COM3.
  - Não verificado: a reconexão com a placa real (falta puxar o cabo).
- [x] **2026-11-13 — Apresentação do Q1 enxugada para 22 slides:** sem os slides do filtro e do Gini, sem o
  tópico "Paridade C × Python" e com o último slide só com "Obrigado". Roteiro e guia renumerados; `main.pdf`
  atualizado. Verificado: `pdflatex` sem erros nem *overfull* e os slides alterados conferidos na imagem.
- [x] **2026-11-13 — Guia dos modelos para a apresentação do Q1**
  (`relatorios/Semestre 2/Projeto 3/Q1/explicacao-modelos.md`): cada método testado, o Random Forest a fundo e
  perguntas prováveis. Verificado contra o código dos modelos e os arquivos de resultados.
- [x] **2026-11-13 — SVM na configuração da pulseira e tamanho do Random Forest nos slides.**
  - `modelo/experimentos/11_svm_pulseira.py`: o SVM ao lado do Random Forest 60 × 10 e da regressão logística,
    com bootstrap por pessoa. Empate estatístico; o Random Forest fica (ver [`decisoes.md`](decisoes.md)).
  - Apresentação do Q1: a tabela "Por que escolhemos o Random Forest" ganhou uma nota dizendo que é a floresta
    da comparação (150 × 12, 252 kB) e que a da pulseira ocupa 106 kB; o slide "No vestível" passou a usar kB,
    como a tabela (antes, "104 KB").
  - Verificado: o tamanho real no `gadget.elf` (`fall_rf_nodes`, 106 248 bytes); o `11` reproduz o limiar do
    `09`; as 15 figuras da apresentação saíram idênticas byte a byte; `pdflatex` sem erros nem *overfull*, e
    os slides 21 e 24 renderizados e conferidos.
- [x] **2026-11-11 — Demonstração com uma placa e peças ausentes sem erro.**
  - **Pulseira:**
    - sem hub (MAC vazio) não liga o ESP-NOW;
    - sem MPU-6050 segue rodando, sem heartbeat;
    - perfil `sdkconfig.demo.defaults`.
  - **Hub:** menu "Room hub: sensors" (PIR, LM35, portas ausentes); sem PIR, as regras de presença ficam suspensas.
  - **Comuns:** Wi-Fi, MQTT e CAN dão um aviso por queda, não um erro por tentativa.
  - **Central:**
    - `interface/demo_pulseira.py` (janela ao vivo e ponte para a central);
    - coluna P(queda) no Grafana.
  - **Verificado no PC:**
    - build sem avisos: pulseira padrão, demo, e com MAC, MQTT, CAN e coleta; hub padrão, e com PIR, LM35 e uma
      porta ausentes e o CAN fora do modo bancada;
    - testes: regras (59, com 2 casos novos), `hub_config` (60), `fall_pipeline` (885), `signal_proc` (25),
      notificador (12), `demo_pulseira` (9), `pytest` do `modelo/` (16);
    - a janela tocando uma sessão sintética (trechos da SisFall): disparos de corrida com P = 0,00 e a queda com
      P = 0,99 e a faixa;
    - a ponte num broker Mosquitto local: `status` online/offline, `pulseira/<id>` e dois alertas com `prob`.
  - **Não verificado:**
    - nada rodou em placa;
    - o caminho até o Grafana, porque o Docker não estava no ar.
- [x] **2026-11-11 — Apresentação do Q1 em Beamer** (`relatorios/Semestre 2/Projeto 3/Q1/apresentacao/`).
  - 26 slides:
    - objetivo e dados;
    - o pipeline, com o sinal antes e depois do filtro;
    - visão geral dos métodos e resultados;
    - o Random Forest a fundo (árvore, Gini, floresta, votos, importância, por que foi escolhido);
    - a versão na pulseira.
  - Figuras, tabelas e números gerados por `modelo/experimentos/10_figuras_apresentacao.py`; roteiro da fala
    atualizado.
  - Verificado: `pdflatex` sem erros nem *overfull*; slides renderizados e conferidos um a um.
- [x] **2026-11-11 — Pipeline de queda na pulseira** (`firmware/gadget/components/fall_pipeline`), no lugar do
  detector provisório (`fall_detect`, removido).
  - Etapas: biquad de 20 Hz (ESP-DSP) → gatilho causal em picos de \|a\| ≥ 2,0 g → janela de −1,0 a +0,8 s →
    23 atributos no tempo → Random Forest de 60 árvores (padrão) ou regressão logística (`menuconfig`).
  - O modelo é gerado por `modelo/experimentos/09_exportar_pulseira.py`. Na SisFall (±8 g, validação por
    pessoa): Random Forest com 0,55 alarme falso/h e 95,1 % das quedas com ≤ 1 alarme/h; logística com 0,62/h
    e 94,9 %.
  - Contrato: P(queda) no `FALL` (13 bytes), no CAN `0x0FD` (3 bytes) e `"prob"` no alerta. O hub, o
    notificador e o simulador foram atualizados juntos.
  - Verificado no PC:
    - testes de host do `fall_pipeline`: 885 verificações. A paridade com o Python cobre 8 trechos da SisFall
      e 26 janelas: mesmos picos, atributos a ≤ 3 % da tolerância e a mesma P até 10⁻⁶;
    - regras do hub (54), `hub_config` (60), `signal_proc` (25), notificador (12) e `pytest` do `modelo/` (16);
    - build sem avisos: pulseira padrão (38 % livre; `s_pipeline` com 20 KB de RAM e a floresta com 104 KB de
      flash), pulseira com MQTT + CAN + coleta + logística, e hub.
  - **Nada disso rodou em placa:** a conferência está em "Pulseira gravada e conferida".
- [x] **2026-11-10 — Relatório do Q1 em LaTeX** (`relatorios/Semestre 2/Projeto 3/Q1/latex/`).
  - Layout do modelo de Numéricos, com as pastas `figuras/`, `imagens/` e `tabelas/`.
  - 26 páginas, 19 figuras e 9 tabelas.
  - As tabelas de resultados são geradas dos CSVs por `modelo/experimentos/08_relatorio_latex.py`.
  - Verificado: `pdflatex` sem erros, avisos nem linhas estouradas; páginas conferidas visualmente.
- [x] **2026-11-10 — Figuras que explicam os resultados do Q1** (`modelo/experimentos/07_figuras_explicativas.py`).
  - 11 figuras: saturação, funil do gatilho, escores, separação por atributos, importância e ablação, AR,
    templates, FFT, erros por tipo e os 18 ensaios próprios (sinais e matriz por método).
  - Nova tabela `ensaios_com_alarme_A.csv`.
  - Relatório e roteiro apontam para as figuras.
  - Verificado:
    - o Random Forest refeito no script confere com `proprios_por_arquivo.csv` arquivo a arquivo;
    - os totais da matriz conferem com `proprios_resumo.csv`;
    - os escores salvos correspondem às janelas refeitas;
    - `pytest` com 13 testes passando;
    - cada figura conferida visualmente.
- [x] **2026-11-09 — Modelos de queda desenvolvidos e comparados no PC** (S2 P3 Q1, [`modelo/`](../modelo/README.md)).
  - Dados: SisFall (38 pessoas, 4505 ensaios, conferida) e 18 ensaios próprios, descritos em `dados/README.md`.
  - Pipeline: filtro → gatilho (picos > 2,0 g, 99,2 % das quedas) → janela → atributos → classificador.
  - 22 métodos comparados, com validação cruzada por pessoa, em dois cenários de faixa (±8 g e ±2 g):
    - das aulas: correlação normalizada e não normalizada, DTW, AR/ARX, FFT, distâncias;
    - da literatura: regras, regressão logística, árvore, SVM, Random Forest, CNN 1D.
  - Resultados (±8 g): limiar atual com 69,9 alarmes falsos/h; Random Forest com 0,4/h; regressão logística
    com 1,4/h (~94 % das quedas).
  - Teste nos ensaios próprios: 0 alarmes falsos com RF, regressão logística e SVM.
  - Verificado:
    - 13 testes de unidade (`uv run pytest`), inclusive os exemplos dos slides (AR(2), DTW, correlação) e o
      gatilho vetorizado contra o laço do firmware;
    - os scripts rodam do início ao fim;
    - nenhuma pessoa fica no treino e no teste (`assert` no script).
  - Rascunho do relatório e roteiro da apresentação em `relatorios/Semestre 2/Projeto 3/Q1/`.

- [x] **2026-10-23 — PCB v1 desenhada e arquivos de fabricação gerados** (`hardware/placas/v1/`).
  - Esquema com ERC 0. Layout de 100,0 × 59,8 mm, 2 camadas: trilhas no F.Cu, plano de GND no B.Cu, área livre
    sob a antena, regras para a JLCPCB.
  - Verificado pelo `kicad-cli`: DRC com 0 erros, 0 ligações faltando e 0 divergências com o esquema (só 2
    avisos de serigrafia esperados); contorno e furos conferidos nos Gerbers (114 furos metalizados).
  - Teste no papel em 1:1 feito pelo usuário (encaixe e ordem dos pinos).
  - Saídas: Gerbers, furação, zip para a JLCPCB, esquema em PDF, lista de materiais e render 3D.
- [x] **2026-10-23 — Alimentação decidida.**
  - Entrada USB-C única (cabo A → C), com 10 µF e Schottky até a DevKit.
  - A pulseira roda com power bank, sem circuito de bateria na placa.
  - Firmware com `GADGET_BATTERY_SENSE` desligado por padrão.

- [x] **2026-10-23 — Sem buzzer.**
  - A sinalização local fica só com o LED, e o alerta chega pela central.
  - Firmware com `PIN_BUZZER = GPIO_NUM_NC`, verificado por build.
  - RF12 e os documentos atualizados.

- [x] **2026-10-21 — Condicionamento do LM35 decidido.**
  - LM358 em 5 V e GND, sem o inversor; 100 nF no LM35 e no LM358 (o ramo de 5 V filtrado foi dispensado em
    2026-10-23); RC de 10 kΩ + 1 µF (fc ≈ 16 Hz) no
    GPIO 4.
  - É decisão de projeto: a conferência na placa segue em Hardware.

- [x] **2026-10-20 — Mapa de pinos da PCB única.**
  - Em `firmware/common/pcb/include/pcb_pins.h`, verificado na compilação.
  - Verificado por: build das duas placas e testes de erro forçado.
  - O layout segue em Hardware.
- [x] **2026-10-20 — 4 dos 7 PDFs de `relatorios/` recuperados** de cópias, conferidas pelo número de páginas.
- [x] **2026-10-20 — Firmware nos moldes das aulas, MQTT e CAN nas duas placas, ESP-DSP na pulseira.**
  - Verificado por: build e testes no PC.
  - A bancada segue em "Agora".
- [x] **2026-10-20 — Campo `hora` do `status` gravado no InfluxDB.** Verificado na central em Docker.
- [x] **2026-10-20 — 11 dos 12 slides apagados recuperados;** o `CEM_Projeto_PCB.pdf` foi baixado de novo.
