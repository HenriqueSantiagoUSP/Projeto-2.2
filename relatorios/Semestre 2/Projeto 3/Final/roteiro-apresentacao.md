# Projeto 3: roteiro da apresentação final (15 min de slides + ~5 min de demonstração)

**Slides:** [`apresentacao/main.pdf`](apresentacao/main.pdf), em Beamer, com 21 slides.
- Compile com `pdflatex main.tex` duas vezes, dentro de `apresentacao/`.
- Os diagramas, as figuras, as fotos e os números vêm do relatório final, em [`../Q2/latex/`](../Q2/latex/). Se o
  relatório mudar, basta recompilar.

**Como usar este roteiro:**
- Os slides têm só tópicos, figuras e diagramas. A explicação está aqui, na fala.
- Cada slide tem o tempo-alvo, o tempo acumulado e a **fala**: frases curtas, para dizer com as próprias palavras.
- ✂ marca o que dá para pular se a apresentação atrasar.
- O ritmo de referência é de ~130 palavras por minuto. As falas somam ~1.960 palavras, ou seja, ~15 min; sem os
  trechos ✂, ~14 min.
- Os números são os do relatório final.

| Bloco | Slides | Tempo | Acumulado |
|---|---|---|---|
| Contexto: problema, instituição, objetivos | 1–4 | 2:40 | 2:40 |
| O que a literatura mostra | 5 | 0:40 | 3:20 |
| Arquitetura | 6 | 0:55 | 4:15 |
| Hardware: sensores, condicionamento, PCB | 7–9 | 2:20 | 6:35 |
| Firmware e comunicação: RTOS, regras, CAN, sem fio, queda | 10–14 | 4:15 | 10:50 |
| Central e banco relacional | 15–16 | 1:40 | 12:30 |
| Fechamento: como se encaixa, metas conferidas, resultados, contribuições e limitações | 17–20 | 2:25 | 14:55 |
| Demonstração nas PCBs | — | ~5:00 | ~20:00 |

## Parte 1: slides

### Slide 1: capa (0:15, acumulado 0:15)

**Fala:**
- Boa tarde. Somos o Dimitri, o Henrique Margarido e o Henrique Santiago.
- Vamos apresentar o sistema de monitoramento não invasivo de idosos em ILPIs: em 15 minutos, o projeto inteiro e,
  depois, uma demonstração nas placas que fabricamos.

### Slide 2: o problema (0:45, acumulado 1:00)

**Fala:**
- ILPI é a Instituição de Longa Permanência para Idosos: poucos cuidadores para muitos residentes, e menos ainda à
  noite.
- Os riscos que mais preocupam acontecem sem testemunha: os cinco do quadro, da queda à temperatura.
- A queda é o mais frequente: segundo a OMS, de 28 a 35 % das pessoas com 65 anos ou mais caem a cada ano.
- O que muda o desfecho é o tempo até o cuidador chegar.
- A proposta: sensores no quarto e uma pulseira avisam o cuidador no celular, em segundos. Sem câmera.
- Nas cores: a queda, quem percebe é a pulseira; o resto, o hub do quarto.

### Slide 3: a instituição (0:40, acumulado 1:40)

**Fala:**
- Nossa instituição parceira é a ILPI Butantã, filantrópica, contatada no começo do projeto, em março.
- São cerca de 60 residentes, com 60 anos ou mais, em situação de vulnerabilidade social, encaminhados pelo CREAS.
- A maioria tem grau de dependência I ou II: anda e se cuida sozinha, inclusive de madrugada.
- A demanda deles é acompanhar os residentes com poucos cuidadores, sobretudo à noite.
- Daí o caráter social do projeto, no quadro azul: tecnologia barata e sem câmera, que preserva a autonomia dos
  residentes e encurta o tempo até o socorro.

### Slide 4: objetivos e metas (1:00, acumulado 2:40)

**Fala:**
- O objetivo é projetar, construir e avaliar essa rede de sensores.
- Ele se desdobra nos objetivos da esquerda, que são também o roteiro desta apresentação: os sensores, o
  condicionamento, a placa, o CAN, a comunicação sem fio, a detecção de queda e a central com o banco.
- À direita, as metas principais, todas mensuráveis:
  - a queda chega ao broker em meio segundo;
  - o cuidador é avisado em até 5 segundos;
  - pelo menos 90 % das quedas detectadas, com no máximo um alarme falso por dia;
  - nenhum evento perdido;
  - temperatura com ±1 °C;
  - tudo funcionando sem internet, exceto o Telegram.
- E a diretriz da disciplina que guiou a arquitetura: o processamento fica na ESP32. A queda é decidida na pulseira
  e as regras rodam no hub; a central só guarda, mostra e notifica.

### Slide 5: o que a literatura mostra (0:40, acumulado 3:20)

**Fala:**
- Antes da arquitetura, o que a literatura diz sobre detectar quedas.
- Há três abordagens: vestíveis, sensores no ambiente e câmeras.
- A câmera ficou de fora pela privacidade; usamos as outras duas: a pulseira e o hub do quarto.
- O método mais simples é um limiar na aceleração, mas ele dispara ao correr ou sentar com força. Classificar a
  janela em volta do pico dá menos alarmes falsos.
- E um cuidado: as bases públicas têm quedas simuladas, com o sensor na cintura. Isso pesa no nosso modelo.

### Slide 6: arquitetura (0:55, acumulado 4:15)

**Fala:**
- Esta é a arquitetura, com três tipos de nó.
- A **pulseira**, em laranja, tem o acelerômetro e decide se houve queda. Ela avisa o hub por ESP-NOW, cifrado.
- O **hub do quarto**, em azul, lê as portas, a presença e a temperatura, roda as regras e acende o LED.
  - Ele está no barramento CAN da sala, em roxo, com os módulos dos outros grupos.
  - Ele publica tudo por MQTT, pelo Wi-Fi.
- A **central**, em verde, roda em Docker: o broker Mosquitto e, atrás dele, quem consome as mensagens:
  - o histórico, com o InfluxDB e o Grafana;
  - o banco relacional, pela ponte;
  - o notificador do Telegram.
- Três princípios, embaixo: processar na borda, o MQTT como contrato único e funcionar sem internet.

### Slide 7: sensores (0:50, acumulado 5:05)

**Fala:**
- Na pulseira, o MPU-6050, acelerômetro e giroscópio de 3 eixos, e um botão.
- No hub, o LM35 para a temperatura, o PIR para a presença e um reed switch por porta, até oito.
- Os critérios, embaixo: sem câmera, 3,3 V, baixo consumo e varejo.
- Uma mudança importante desde o primeiro semestre: o MPU passou de ±2 para ±8 g.
  - No gráfico, em ±2 g o sinal satura em 3,46 g, e o pico de uma queda fica igual ao de uma corrida.
  - Em ±8 g, o impacto da queda chega a 9 g.
- ✂ As entradas digitais têm filtro de glitch e debounce. Os sensores ausentes são declarados no firmware, porque
  um fio solto parece uma porta aberta.

### Slide 8: condicionamento do LM35 (0:45, acumulado 5:50)

**Fala:**
- O LM35 é o único sensor analógico, e o único com condicionamento eletrônico.
- Sozinho, ele ocuparia 17 % da faixa do ADC. Com o amplificador não inversor de ganho 5,55, ocupa 94 %, e cada
  contagem passa a valer 0,015 °C.
- Na placa nova, o LM358 trabalha só com 5 V. Saiu o −5 V do primeiro semestre e o inversor que gerava ruído.
- Na entrada do ADC, um filtro RC de 15,9 Hz corta a rede elétrica e protege o pino.
- ✂ A calibração é da cadeia inteira, em 22 pontos: o ganho real e o erro do sensor já entram na curva.

### Slide 9: a PCB (0:45, acumulado 6:35)

**Fala:**
- Fizemos uma PCB só para o hub e a pulseira. A DevKit do ESP32-S3 encaixa nela, e o firmware gravado escolhe o
  papel. A disciplina fabrica um modelo de placa por grupo, e isso também simplifica os testes.
- Para funcionar, nenhum pino é dividido entre as duas funções. As regras saíram da documentação do ESP32-S3, e o
  próprio build confere o mapa.
- Desenhada no KiCad, sem erros de ERC e DRC, fabricada na JLCPCB e montada à mão.
- As duas placas passaram no nosso firmware de teste, que lê cada peça. Vamos mostrá-la na demonstração.

### Slide 10: firmware (0:45, acumulado 7:20)

**Fala:**
- O firmware é em C, com o ESP-IDF 6 e o FreeRTOS: dois projetos, um por placa, com componentes comuns.
- Cada task tem prioridade nomeada e núcleo fixo:
  - o núcleo 1 fica com o tempo real, a amostragem e os sensores;
  - o núcleo 0, com o rádio e os protocolos.
- ✂ Para evitar corridas:
  - filas por valor, e interrupções que só enfileiram;
  - um event group para o estado;
  - no hub, uma única task que roda as regras e publica;
  - um watchdog de 30 segundos.
- E uma regra das duas placas: peça ausente gera um aviso, nunca derruba a placa.

### Slide 11: regras e alertas (0:55, acumulado 8:15)

**Fala:**
- As regras rodam no hub. Cada linha da tabela é um tipo de alerta:
  - a queda e o pedido de ajuda vêm da pulseira;
  - a saída noturna, o banheiro prolongado e a inatividade combinam portas e presença;
  - e há a temperatura e a pulseira sem sinal.
- Cada alerta é um episódio: publicado uma vez como ativo, e encerrado como resolvido, quando a condição acaba, ou
  cancelado, pelo residente.
- Os tempos e limites chegam por MQTT e ficam gravados na memória: não precisa recompilar.
- O botão tem dois gestos: dois toques cancelam, é o "estou bem"; segurar 3 segundos pede ajuda.
- ✂ A escolha vem do pior caso: quem cai pode ficar deitado sobre o botão, e um aperto longo nunca cancela.

### Slide 12: CAN (0:40, acumulado 8:55)

**Fala:**
- O CAN é exigência da disciplina: ele liga o hub aos módulos dos outros grupos da sala.
- Usamos o controlador TWAI do próprio ESP32-S3, um transceptor SN65HVD230, a 250 kbit/s.
- ✂ O identificador segue o formato 0x0GS, combinado entre os grupos: G é o grupo e S o sensor. O filtro de
  hardware descarta o resto.
- Foi validado com o professor em 28 de agosto, e nas PCBs o teste confirmou o eco pelo transceptor.
- O CAN não é o caminho até a central; isso é o MQTT.

### Slide 13: sem fio (0:50, acumulado 9:45)

**Fala:**
- A comunicação sem fio tem dois enlaces.
- Da pulseira ao hub, **ESP-NOW**: quadros curtos e cifrados, sem associação à rede. A pulseira acha o canal
  sozinha, e uma queda é reenviada até o hub confirmar.
- ✂ Um heartbeat a cada 30 s; sem ele por 90 s, a pulseira fica offline.
- Do hub à central, **MQTT**: tópicos por instituição e quarto, estados retidos, Last Will e senha por cliente.
- Comparamos o MQTT com o HTTP, o WebSocket e o CoAP: ele envia na hora, confirma a entrega, e o broker distribui a
  mensagem a todos os serviços.
- A topologia são duas estrelas, sem malha: cada alerta chega à central num salto.

### Slide 14: detecção de queda (1:05, acumulado 10:50)

**Fala:**
- A detecção de queda é o processamento mais pesado, e roda na pulseira.
- O limiar que usávamos antes dava quase 70 alarmes falsos por hora. Hoje o limiar de 2 g só acorda o modelo.
- O pipeline: filtro, gatilho, uma janela de 1,8 segundo, 23 atributos (a queda livre antes, a quietude e a
  inclinação depois) e um Random Forest de 60 árvores, que cabe em 106 kB.
- No Q1, comparamos 22 métodos na base SisFall, com validação por pessoa. O Random Forest ficou com 0,55 alarme
  falso por hora e 94 % das quedas.
- Na placa, cada janela leva uns 2 ms, e o código C confere com o Python que treinou.
- A limitação, no quadro: a SisFall tem o sensor na cintura, e a pulseira vai no pulso. O desempenho no pulso não foi
  medido, por isso o modelo é provisório.

### Slide 15: central (0:40, acumulado 11:30)

**Fala:**
- A central roda em Docker Compose, num PC ou num Raspberry Pi.
- O Mosquitto recebe tudo, e o InfluxDB guarda o histórico.
- O Grafana, à direita, mostra o painel dos quartos: hub, pulseira, portas, presença, temperatura e alertas.
- O notificador manda cada alerta ao Telegram do cuidador, como as duas mensagens à esquerda: uma saída noturna e
  uma queda, com a confiança do modelo. Medimos 1,43 segundo do alerta ao celular, para uma meta de 5.
- ✂ Ele não perde alertas: a sessão é persistente, e ele tenta de novo se o Telegram falhar.

### Slide 16: banco relacional (1:00, acumulado 12:30)

**Fala:**
- O InfluxDB guarda séries por 30 dias, mas o cuidado precisa de mais, e sem prazo: quem mora em cada quarto e quem
  atendeu cada alerta.
- Isso ficou num PostgreSQL, com uma API REST que é a única porta de escrita, com chave por papel.
- Uma ponte assina o MQTT e entrega à API, com uma fila em SQLite: se a API cair, nada se perde.
- O cuidador encerra o alerta pela API, e o painel à direita mostra os alertas em aberto e os atendimentos.
- O banco veio da disciplina de Fundamentos de Software.
- No ensaio com o simulador, os alertas chegaram ao banco em cerca de 2 segundos. Com a API ou a ponte paradas, os
  11 chegaram depois, sem perda nem duplicata.

### Slide 17: como tudo se encaixa (0:40, acumulado 13:10)

**Fala:**
- Juntando tudo, o caminho de uma queda.
- A pulseira detecta o pico, calcula os atributos, e o Random Forest decide. Ela manda a mensagem de queda por
  ESP-NOW ao hub.
- O hub abre o alerta de queda, acende o LED e publica por MQTT.
- No broker, cada serviço pega a sua cópia:
  - o histórico vai ao painel;
  - o notificador manda ao celular;
  - a ponte grava no banco.

  Depois, o cuidador encerra o alerta pela API.
- Se foi alarme falso, dois toques no botão em 15 segundos cancelam o alerta, pelo mesmo caminho.

### Slide 18: o que foi verificado (0:50, acumulado 14:00)

**Fala:**
- No computador, a lógica pura das placas passou por mais de mil verificações, e os serviços da central por seus
  testes.
- Nas placas, a pulseira detectou quedas, o ESP-NOW chegou até a central e as duas PCBs passaram no teste de
  hardware.
- Embaixo, as metas que conferimos:
  - o alerta chega ao celular em 1,43 segundo, para uma meta de 5;
  - com a API ou a ponte paradas, o banco recebeu os 11 alertas, sem perda nem duplicata;
  - a pulseira amostrou a 200 Hz por 16 minutos seguidos;
  - e o hub declarou a pulseira sem sinal em 91 segundos, para uma regra de 90.

> **Depois do ensaio da demonstração:** se a queda da pulseira real chegar ao celular e ao banco nas PCBs,
> acrescente "queda real até o banco" ao quadro "Nas placas" e diga que ela foi vista no ensaio.

### Slide 19: conclusões (0:45, acumulado 14:45)

**Fala:**
- O resultado é um sistema de ponta a ponta, da pulseira ao celular do cuidador e ao banco, por cerca de 564 reais
  por quarto.
- As contribuições técnicas: uma PCB para duas funções; um modelo de queda embarcado e conferido com o Python; um
  contrato único para o MQTT, o CAN e o ESP-NOW; a queda entregue com garantia; e um banco que não perde alertas.
- As limitações: o modelo foi treinado na cintura, a pulseira é a placa grande, e o ESP-NOW cobre só o raio do hub.

### Slide 20: demonstração (0:10, acumulado 14:55)

**Fala:**
- Agora, a demonstração: a placa, uma queda até o celular e o banco, e o atendimento.

Deixe este slide na tela durante a demonstração, ou troque para o Grafana. Depois dela, avance para o slide 21,
"Obrigado".

### Perguntas prováveis

Respostas curtas, para a conversa depois da demonstração. Os slides não têm material extra para elas.

- **Como as tasks se comunicam?** Por filas, sempre por valor. No hub, só a `hub_task` roda as regras e publica; na
  pulseira, a `sampling` roda o pipeline no núcleo 1.
- **O que vai na mensagem de queda?** Um cabeçalho de 8 bytes (versão, tipo, sequência, tempo desde o boot), o pico
  de \|a\|² e a probabilidade do modelo: 13 bytes.
- **Por que o Random Forest, e não o SVM ou uma rede neural?** Na configuração da pulseira, os três melhores
  classificadores empatam dentro do erro da estimativa. O Random Forest não precisa normalizar os atributos, dá a
  probabilidade pela fração de árvores que votaram queda e mostra quais atributos pesam.
- **Como é o banco?** 9 tabelas. O alerta liga o quarto, o residente, a pulseira e o cuidador que atendeu. Quem muda
  o estado: o hub resolve, o residente cancela, o cuidador atende pela API.
- **Por que ESP-NOW, e não Wi-Fi ou Bluetooth na pulseira?** Manda em milissegundos, sem associação; o rádio só
  liga para enviar; e o alarme funciona dentro do quarto mesmo com o Wi-Fi fora do ar. O ponto fraco é a
  cobertura, que é o raio do hub.
- **E se a rede cair?** O ESP-NOW não depende dela, e o hub acende o LED. As mensagens QoS 1 esperam no hub e saem
  quando o broker volta; o notificador tenta de novo até o Telegram aceitar; a ponte guarda o que a API não
  confirmou.
- **Quando o cuidador encerra o alerta pela API, o LED do hub apaga?** Não. O hub não tem como saber que o
  socorro chegou: a queda só fecha no hub com o cancelamento pelo botão. Levar o atendimento de volta ao hub, com um
  estado "reconhecido", ficou fora do escopo do projeto.
- **Por que não uma câmera?** Privacidade: o quarto e o banheiro são do residente. O sistema só usa sinais que não
  identificam a pessoa nem a cena.
- **E a bateria?** No protótipo, a pulseira usa a mesma placa do hub, com um power bank, e o consumo não foi medido.
  Um produto teria uma placa própria, pequena, com bateria LiPo e o light sleep.
- **E a segurança?** MQTT com usuário, senha e ACL por cliente; ESP-NOW cifrado; API com chave por papel; senhas e
  chaves fora do repositório.

## Parte 2: demonstração nas PCBs (~5 min)

**O que mostrar:** a PCB e o caminho de uma queda nas placas montadas:

```
pulseira (PCB, power bank) ──ESP-NOW──► hub (PCB, sensores) ──Wi-Fi + MQTT──► central
                                                                 ├─ Grafana "Quartos"
                                                                 ├─ Telegram no celular
                                                                 └─ ponte → API → PostgreSQL → painel "Alertas e atendimentos"
```

> **Ainda não testado nas PCBs.** Em 2026-12-08, as duas PCBs só passaram no teste de hardware (`hwtest`). O hub e a
> pulseira ainda não foram gravados nelas, e a queda da pulseira real nunca chegou ao banco. Por isso, a preparação
> e o ensaio abaixo são obrigatórios antes do dia.

### Antes do dia: preparação e ensaio

Os passos de cada parte estão nos READMEs. O roteiro do Q3
([`../Q3/roteiro-demonstracao.md`](../Q3/roteiro-demonstracao.md)) tem a mesma rede e a mesma central, com as
DevKits sem a PCB.

1. **Rede:** o "Hotspot móvel" do Windows, em **2,4 GHz**, com internet (o Telegram precisa dela). O PC fica em
   `192.168.137.1`. Libere a porta 1883 no firewall, uma vez, como em `interface/README.md`, seção 4.
2. **Central:** abra o Docker Desktop e, em `interface/`, rode `docker compose up -d`.
   - No `.env`: o `TELEGRAM_TOKEN` e o `TELEGRAM_CHAT_ID` do bot.
   - No `.env`: o `PULSEIRA_REAL` com o id da pulseira (os 3 últimos bytes do MAC dela, o mesmo de
     `pulseira/<id>`). Depois de preenchê-lo, rode `docker compose up -d` de novo: o serviço `banco-cadastro` a
     entrega a um residente do `quarto101`.
3. **Hub na PCB** (`firmware/room`), num build próprio, com todos os sensores (o perfil padrão; o
   `sdkconfig.demo.defaults` é o do hub só com o PIR):

   ```powershell
   idf.py -B build/pcb -D SDKCONFIG=build/pcb/sdkconfig menuconfig
   idf.py -B build/pcb -D SDKCONFIG=build/pcb/sdkconfig -p COMx build flash monitor
   ```

   No `menuconfig`:
   - o Wi-Fi do hotspot;
   - `mqtt://192.168.137.1:1883`, com o usuário `hub` e a `MQTT_HUB_PASSWORD` do `.env`;
   - o site `butanta` e o quarto `quarto101`, os do cadastro do banco;
   - o MAC da pulseira, a PMK e a LMK, de 16 caracteres;
   - em **Room hub: sensors**, as portas sem reed ligado (por exemplo, `banheiro`). Uma porta solta lê "aberta";
   - a versão da DevKit (LED no GPIO 38 ou 48).

   **Ligação:** a USB-C da PCB (o 5 V do LM35 e do PIR) e a USB "UART" da DevKit, para o monitor.
4. **Pulseira na PCB** (`firmware/gadget`): o perfil de demonstração no build `build/dupla`, com o MAC do hub e as
   mesmas PMK e LMK. É o mesmo build do Q3 (`firmware/gadget/README.md`, "Demonstração com o hub"). Na sala, ela é
   alimentada por um power bank na USB-C da PCB.
5. **Ensaio completo**, com a sequência abaixo do começo ao fim, duas vezes:
   - **No hub:**
     - `paired with …, encrypted`;
     - `connected, ip 192.168.137.x, channel N`, com **N de 1 a 11**;
     - `connected to mqtt://…`;
     - o aquecimento do PIR, de 60 s.
   - **Na pulseira:** `hub found on channel N`.
   - **No hub,** quando ela liga: `PING from <id>` e, a cada 30 s, `heartbeat from <id>`.
   - **A queda** chega ao Grafana, ao Telegram e ao painel "Alertas e atendimentos", com o residente da pulseira
     real.
   - **Gravar uma sessão de reserva:** com a pulseira na USB do PC, rode
     `python demo_pulseira.py --porta COMy --gravar ensaio.log` e faça umas quedas na almofada.
6. **Depois do ensaio:**
   - marque em `docs/pendencias.md` o que foi visto nas placas;
   - ajuste o slide 18 (veja a nota nele);
   - na sala, use o intervalo dos **últimos 15 minutos** no Grafana, para não misturar com o ensaio.

**Deixe prontos, numa janela do PowerShell em `interface/`:**

```powershell
$e = Get-Content .env | ConvertFrom-StringData
# o alerta em aberto (o id_alerta da queda)
docker compose exec ponte http --ignore-stdin api:5000/relatorios/alertas-ativos "X-API-Key:$($e.API_KEY_CONSULTA)"
# um cuidador da ILPI encerra o alerta <id> (os cuidadores: /cuidadores id_ilpi==1)
docker compose exec ponte http --ignore-stdin POST api:5000/alertas/<id>/resolucao id_cuidador:=2 "X-API-Key:$($e.API_KEY)"
```

**Abas do navegador**, com o usuário `visitante` (senha `visitante`):
- `http://localhost:3000/d/quartos?var-quarto=quarto101&from=now-15m&to=now&refresh=5s`;
- `http://localhost:3000/d/alertas?from=now-15m&to=now&refresh=5s`.

### Na sala: montagem (antes de chamar o professor)

1. Ligue o hotspot e abra o Docker Desktop. Se a central não estiver no ar, rode `docker compose up -d`.
2. Ligue o hub, com as duas USBs, e abra o monitor. Espere a conexão ao MQTT e os 60 s do PIR.
3. Ligue a pulseira no power bank **até 90 s depois do hub**. Depois disso, sai o alerta `pulseira_offline`, que se
   resolve sozinho quando ela aparece.
4. **Na tela:** o monitor do hub de um lado; do outro, o Grafana ("Quartos"), com o hub e a pulseira "Online".
5. O celular com o Telegram aberto na conversa do bot, à mão.

### Sequência (~5 min)

| # | Tempo | Faça | Aparece | Diga |
|---|---|---|---|---|
| 1 | 1:00 | Mostre as duas PCBs, uma em cada mão | — | É a mesma placa: esta é o hub, esta é a pulseira; só o firmware muda. Aqui, a DevKit encaixada; o LM35 com o amplificador e o filtro; o PIR; a porta; o transceptor CAN; e, do lado da pulseira, o MPU-6050 e o botão. A pulseira está num power bank. |
| 2 | 0:45 | Afaste o ímã da porta e passe a mão na frente do PIR | no monitor do hub, a porta e a presença; no Grafana, a porta "Aberta" e a linha do tempo | O hub lê o sensor e publica por MQTT; o painel mostra na hora. A temperatura vem do LM35, medida a cada minuto. |
| 3 | 1:15 | Solte a pulseira de pé sobre a almofada e deixe-a deitada | no hub: `FALL from <id> …` e `alert queda ativo …`; o LED do hub vermelho; uma linha nova nos alertas do Grafana; a mensagem no celular | A pulseira decidiu a queda sozinha: gatilho, 23 atributos, Random Forest. Por ESP-NOW foram 13 bytes, cifrados, com a probabilidade. O hub abriu o alerta, e a central avisou o cuidador. |
| 4 | 1:00 | Troque para o painel "Alertas e atendimentos" | o alerta em aberto, com o residente dono da pulseira e a P(queda) | A ponte levou o alerta ao banco relacional. O banco sabe de quem é a pulseira, então o alerta já chega com o residente. |
| 5 | 1:00 | Rode os dois comandos da API: o primeiro dá o `id_alerta`; o segundo, com esse id, encerra o alerta | `200` com o alerta `resolvido` e o cuidador; o atendimento no painel | O cuidador encerra o alerta pela API, com a chave de administração. Uma chave só de consulta levaria 403. O painel mostra quem atendeu e em quanto tempo. |

**Extras, se sobrar tempo:**
- **"Estou bem":** outra queda e, em até 15 s, dois toques no botão. No hub, `FALL_CANCEL from <id>` e o alerta
  `cancelado`; no celular, "Cancelado pelo residente".
- **Pedido de ajuda:** segure o botão por 3 s. No hub, `HELP from <id>` e o alerta `ajuda`.

**Se perguntarem do LED:** ele continua vermelho depois do atendimento pela API. A queda só fecha no hub com o
cancelamento pelo botão. Levar o atendimento de volta ao hub, com um estado "reconhecido", ficou fora do escopo.

### Planos B

- **Uma das PCBs falha:** tire a DevKit dela e use a montagem do Q3, na protoboard, com os perfis `build/demo` (hub
  só com o PIR) e `build/dupla`.
- **O modelo não dispara na frente da plateia:**
  - repita a queda com a placa de pé, deixando-a parada depois. O perfil de demonstração espera 5 s entre duas
    quedas avisadas;
  - ou toque a sessão gravada: `python demo_pulseira.py --reproduzir ensaio.log --mqtt-host 192.168.137.1 --senha
    <MQTT_HUB_PASSWORD>`. O programa faz o papel do hub, e o alerta segue para o Grafana, o Telegram e o banco.
- **Sem internet:** o Telegram não chega. Mostre `docker compose logs -f notificador`: ele tenta de novo e entrega
  quando a internet volta. O resto do caminho é local.
- **A rede ou o broker falham:** o ESP-NOW não depende deles. O monitor do hub continua mostrando a queda e o
  alerta, e o hub reconecta sozinho.
- **A pulseira não acha o hub:** MAC, PMK ou LMK diferentes, ou a rede no canal 12 ou 13
  (`firmware/room/README.md`).
- **O alerta não chega ao banco:** veja `docker compose logs ponte`. "Pulseira não cadastrada" quer dizer que falta o
  `PULSEIRA_REAL` no `.env`.

### Depois da apresentação

Marque em [`docs/pendencias.md`](../../../../docs/pendencias.md) o que foi visto nas placas:
- o hub e a pulseira gravados nas PCBs;
- a queda até o celular e até o banco ("Queda real da pulseira até o banco relacional").
