# Monitoramento de Idosos com ESP32

Rede de sensores para o monitoramento contínuo e não invasivo de idosos em Instituições de Longa Permanência
(ILPIs). Projeto das disciplinas Projeto Integrativo 2 e 3 da Escola Politécnica da USP.

A instituição parceira é a ILPI Butantã (Dom Paulo Evaristo Arns), filantrópica, em São Paulo, com cerca de 60
residentes. A demanda dela é acompanhar os residentes no turno da noite, com poucos cuidadores. A resposta do projeto
é uma tecnologia de baixo custo, sem câmera, que preserva a autonomia de quem ainda se cuida. O perfil da instituição
e o caráter social do projeto estão nas Seções 1.2 e 1.3 do relatório final
([`relatorios/Semestre 2/Projeto 3/Final/relatorio/main.pdf`](<relatorios/Semestre 2/Projeto 3/Final/relatorio/main.pdf>)).

- **Hub do quarto** (ESP32-S3):
  - presença (HC-SR501), temperatura (LM35DZ) e portas (reed switch MC-38, quantas forem necessárias);
  - roda as regras de alerta (saída noturna, banheiro, inatividade, temperatura);
  - integra o barramento CAN da sala;
  - publica tudo via MQTT.
- **Pulseira** (ESP32-S3): o dispositivo que o residente usa no pulso, com MPU-6050 e um botão; detecta a queda
  com um modelo embarcado e avisa o hub por ESP-NOW. Dois toques no botão cancelam o alerta ("estou bem");
  segurar 3 s pede ajuda.
- **Central** (Docker Compose, num PC ou Raspberry Pi):
  - Mosquitto;
  - InfluxDB e Grafana, com o estado e o histórico de cada quarto;
  - notificador, que manda cada alerta ao Telegram do cuidador;
  - banco relacional: PostgreSQL com uma API REST, alimentado pelo MQTT por uma ponte. Ele guarda os residentes,
    as pulseiras, os cuidadores e cada alerta com quem o atendeu, e um segundo painel mostra os atendimentos;
  - no futuro, nuvem.

No protótipo, o hub e a pulseira são a mesma PCB (v1, fabricada e montada) com firmwares diferentes. Desde
2026-11-17 o nome é sempre **pulseira** (antes, "vestível"); no código C, em inglês, ela é `gadget`/`wearable`.

```
Pulseira ──ESP-NOW──▶ Hub do quarto ──MQTT──▶ Mosquitto ─┬─▶ Telegraf ─▶ InfluxDB ─▶ Grafana ("Quartos")
                          │                               ├─▶ notificador ─▶ Telegram
                          │                               └─▶ ponte ─▶ API REST ─▶ PostgreSQL ─▶ Grafana ("Alertas e atendimentos")
                          └──CAN──▶ demais módulos da sala                ▲
                                                             cuidador ────┘ (encerra o alerta)
```

## Estrutura

```
projeto/
├── CLAUDE.md            contexto para o Claude Code
├── docs/
│   ├── protocolo.md     contrato entre placas e central (fonte única da verdade)
│   ├── arquitetura.md   dispositivos, regras, central e estado atual
│   ├── requisitos.md    requisitos vigentes e plano de avaliação
│   ├── roadmap.md       plano de implementação em fases
│   ├── estado.md        em que etapa estamos e o que já foi verificado
│   ├── pendencias.md    o que falta fazer
│   ├── decisoes.md      histórico das decisões e o que dá para melhorar
│   └── coleta-de-dados.md  protocolo de ensaios para o futuro modelo de queda
├── firmware/
│   ├── room/            hub do quarto (ESP-IDF)
│   ├── gadget/          pulseira (ESP-IDF)
│   ├── hwtest/          teste de hardware da PCB montada (todas as peças, uma gravação)
│   └── common/          componentes das duas placas: contrato, pinos, rede, MQTT, CAN, RTOS, LED
├── interface/           central em Docker Compose + simulador do hub
│   ├── banco/           banco relacional: API e esquemas (a parte que roda do trabalho de Fundamentos de Software)
│   ├── ponte/           ponte MQTT → API
│   ├── notificador/     alertas para o Telegram
│   ├── grafana/         painéis e fontes de dados
│   └── legado/          demonstração de 18/09 (só histórico)
├── modelo/              modelos de detecção de queda (Python 3.12 com o uv)
├── dados/               SisFall e ensaios próprios (fora do git; só o README)
├── hardware/            esquemáticos, PCB v1 e mapa de pinos
├── relatorios/          enunciados e entregas por semestre e projeto
└── aulas/               slides das aulas, molde do firmware (fora do git)
```

## Início rápido

**Central sem hardware** — detalhes em [`interface/README.md`](interface/README.md):

```powershell
cd interface
copy .env.example .env                 # e troque as senhas e as chaves
docker compose up -d                   # Grafana em http://localhost:3000; API do banco em http://127.0.0.1:5001
python simulador.py --host <IP da máquina> --senha <MQTT_HUB_PASSWORD do .env>
```

**Firmware** (ESP-IDF 6.0.1, alvo `esp32s3`) — detalhes em [`firmware/room/README.md`](firmware/room/README.md)
e [`firmware/gadget/README.md`](firmware/gadget/README.md). Para conferir uma PCB recém-soldada, o teste de
hardware [`firmware/hwtest/`](firmware/hwtest/README.md) lê todas as peças com uma gravação só:

```powershell
cd firmware\room
idf.py menuconfig                      # Wi-Fi, broker, pareamento com a pulseira
idf.py build
idf.py -p COMx flash monitor
```

**Modelos de queda** (no PC) — detalhes em [`modelo/README.md`](modelo/README.md).

Em que etapa o projeto está: [`docs/estado.md`](docs/estado.md). O que falta fazer: [`docs/pendencias.md`](docs/pendencias.md).

## Documentação

- [Arquitetura](docs/arquitetura.md)
- [Protocolo](docs/protocolo.md)
- [Requisitos](docs/requisitos.md)
- [Roadmap](docs/roadmap.md)
- [Estado atual](docs/estado.md)
- [Pendências: o que falta fazer](docs/pendencias.md)
- [Decisões e revisões](docs/decisoes.md)
- [Coleta de dados](docs/coleta-de-dados.md)
- [Central](interface/README.md) e [banco relacional](interface/banco/README.md)
- [Hardware](hardware/README.md)
- [Relatórios e enunciados](relatorios/README.md)
