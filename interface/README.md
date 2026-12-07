# interface — central de monitoramento

A central recebe o que os hubs dos quartos publicam, guarda o histórico, mostra tudo no Grafana e avisa o
cuidador pelo Telegram. As regras e os alertas **não** rodam aqui: eles saem prontos dos hubs (ESP32), e a
central só armazena, mostra e notifica ([`docs/arquitetura.md`](../docs/arquitetura.md)). O formato de cada
mensagem está em [`docs/protocolo.md`](../docs/protocolo.md).

```
hubs (ou simulador.py) ──MQTT 1883──▶ Mosquitto ─┬─▶ Telegraf ─▶ InfluxDB (30 dias) ─▶ Grafana :3000
                                                 └─▶ notificador ─▶ Telegram do cuidador
```

| Peça | Pasta / arquivo | Função |
|---|---|---|
| Mosquitto | `mosquitto/` | broker com usuário e senha por cliente e ACL por tópico |
| Telegraf | `telegraf/telegraf.conf` | grava todos os tópicos `idoso/#` no InfluxDB, sem código |
| InfluxDB | (`docker-compose.yml`) | séries temporais, retenção de 30 dias |
| Grafana | `grafana/` | painel "Quartos" (InfluxDB): estado atual e histórico, com seletor de quarto; painel "Alertas e atendimentos" (PostgreSQL) |
| Notificador | `notificador/` | assina `idoso/+/+/alerta` e envia ao Telegram |
| PostgreSQL + API | `banco/` (submódulo git) | banco relacional (residentes, quartos, pulseiras, cuidadores, leituras, alertas e atendimento) e a API REST em Flask que é a única porta de escrita dele (seção 8) |
| Ponte | `ponte/` | assina os alertas e os estados dos sensores e os entrega à API, com fila em SQLite (seção 8) |
| Cadastro | `banco_central/` | papel só de leitura do Grafana no PostgreSQL; cadastro da pulseira real (`banco-cadastro`) |
| Simulador | `simulador.py` | faz o papel de um hub, para testar sem hardware |
| Demonstração | `demo_pulseira.py` | uma placa só pela USB: o modelo de queda ao vivo e, opcionalmente, no papel do hub (seção 2) |
| Legado | `legado/` | a demonstração de 18/09/2026 (painel HTML, formato antigo), só como histórico |

## 1. Subir a central

Requer Docker (Docker Desktop no Windows; no Raspberry Pi, `docker` + `docker compose`).

```powershell
git submodule update --init # uma vez por clone (ou clone com --recursive): traz interface/banco
cd interface
copy .env.example .env      # depois troque TODAS as senhas e chaves no .env
docker compose up -d        # na primeira vez, constrói as imagens da API e da ponte
docker compose ps           # 8 serviços "running" (o grafana-visitante e o banco-cadastro rodam e terminam)
```

| Endereço | O quê |
|---|---|
| `localhost:1883` | MQTT (hubs, simulador) |
| `localhost:9001` | MQTT sobre WebSocket |
| http://localhost:3000 | Grafana (admin: `GRAFANA_ADMIN_*` do `.env`; só leitura: `visitante` / `visitante`, ou `GRAFANA_VISITANTE_*`) |
| http://localhost:8086 | InfluxDB (usuário e senha `INFLUX_ADMIN_*` do `.env`) |
| http://127.0.0.1:5001 | API do banco relacional (cabeçalho `X-API-Key`; seção 8). Só na própria máquina |

Os usuários do broker são fixos (`hub`, `pulseira`, `telegraf`, `notificador`, `painel`, `ponte`), porque o arquivo
`mosquitto/acl` se refere a eles; só as senhas vêm do `.env`. Trocou uma senha? `docker compose restart mosquitto`.
O usuário `pulseira` só existe para o MQTT opcional da pulseira e só pode publicar a própria telemetria e o alerta.

**Usuário de leitura do Grafana.** Para mostrar os painéis a outras pessoas sem passar a senha de admin, a
central tem o usuário **`visitante`**, com a senha **`visitante`** e o papel *Viewer*: vê tudo e não muda nada.
- O provisionamento do Grafana não cria usuários. Quem cria é o serviço `grafana-visitante`
  ([`grafana/visitante.py`](grafana/visitante.py)): a cada `docker compose up`, ele espera o Grafana, cria o
  usuário ou volta a senha para a configurada, e termina. Por isso o `docker compose ps -a` o mostra como
  `exited`, e o log dele (`docker compose logs grafana-visitante`) diz se ele foi criado ou atualizado.
- Para outro nome ou outra senha, defina `GRAFANA_VISITANTE_USER` e `GRAFANA_VISITANTE_PASSWORD` no `.env`.
  Troque a senha se a central ficar acessível de fora da rede local: `visitante` é fácil de adivinhar.
- Uma senha trocada pela tela volta à do `.env` no próximo `up`.

### Parar a central

Sempre na pasta `interface`:

| Quer | Comando | O que acontece com os dados |
|---|---|---|
| parar de usar por hoje | `docker compose down` | para e remove os containers e a rede deles; o histórico do InfluxDB, o Grafana e as mensagens retidas do Mosquitto ficam nos volumes |
| só pausar, para voltar logo | `docker compose stop` (e `docker compose start` para voltar) | nada muda, os containers só param |
| reiniciar um serviço depois de mudar a configuração dele | `docker compose restart grafana` (ou `mosquitto`, `telegraf`…) | nada muda |
| **apagar tudo** e começar do zero | `docker compose down -v` | **apaga os volumes**: histórico, Grafana e mensagens retidas. Não tem volta |

Depois do `down`, feche o Docker Desktop (botão direito no ícone da baleia, na bandeja → *Quit Docker Desktop*)
para liberar a memória da máquina virtual dele (`vmmem` no Gerenciador de Tarefas). Os serviços têm
`restart: unless-stopped`: se o Docker Desktop for fechado sem o `down`, eles voltam sozinhos da próxima vez que
ele abrir. Para subir de novo, abra o Docker Desktop, espere o "Engine running" e rode `docker compose up -d`.

Para ver o que está acontecendo, sem parar nada: `docker compose logs -f <serviço>` (Ctrl+C sai do log, e o
serviço continua rodando).

## 2. Testar sem hardware

```powershell
pip install paho-mqtt        # ou use o .venv desta pasta
python simulador.py --senha <MQTT_HUB_PASSWORD do .env> --intervalo-temp 5
```

O simulador publica estados, sinais de vida da pulseira e, sob comando, alertas. Como o hub, ele mede a
temperatura a cada 60 s mas só a publica quando muda 0,2 °C ou a cada 5 min, e manda o resumo da pulseira a cada
5 min (`--intervalo-temp` e `--intervalo-pulseira` mudam os intervalos; em `--intervalo-temp 5` o gráfico
anda mais depressa):

| Tecla + ENTER | Efeito |
|---|---|
| (só ENTER) | queda |
| `a` | pedido de ajuda (o botão da pulseira segurado) |
| `c` | cancela a última queda ou o último pedido de ajuda ("estou bem", os dois toques) |
| `s` / `b` / `t` | saída noturna / banheiro prolongado / temperatura alta |
| `r` | resolve os alertas abertos |
| `o` | pulseira sem sinal (de novo: volta) |
| `q` | encerra |

Abra o Grafana (painel **Quartos**) e acompanhe; os alertas aparecem na tabela e nos logs do notificador
(`docker compose logs -f notificador`). Um segundo quarto: rode outro simulador com `--quarto quarto102 --pulseira d4e5f6` (a pulseira do residente de lá
no cadastro do banco relacional; sem ela, as quedas do 102 sairiam com a pulseira `a1b2c3`, do 101).

### Demonstração com uma placa só

`demo_pulseira.py` mostra o modelo de queda funcionando com uma ESP e o MPU-6050 ligados pela USB, sem hub.

1. **Grave na placa o perfil de demonstração** ([`firmware/gadget/README.md`](../firmware/gadget/README.md), seção
   "Demonstração com uma placa só").
2. **Instale as dependências**, uma vez:

   ```powershell
   .venv\Scripts\pip install -r requirements-demo.txt     # pyserial, paho-mqtt, matplotlib
   ```
3. **Escolha um modo:**
   - só a janela:

     ```powershell
     .venv\Scripts\python demo_pulseira.py --porta COM5
     ```
   - janela e central, com o programa no papel do hub:

     ```powershell
     .venv\Scripts\python demo_pulseira.py --porta COM5 --mqtt-host <IP desta máquina> --senha <MQTT_HUB_PASSWORD>
     ```

A janela mostra:
- o \|a\| filtrado rolando, com a linha do gatilho;
- cada disparo com a P(queda) da placa:
  - azul: não é queda;
  - laranja: queda;
  - laranja vazado: "já avisada". A placa achou queda, mas o disparo veio logo depois de uma queda avisada,
    dentro da espera (5 s no perfil de demonstração, `CONFIG_GADGET_FALL_COOLDOWN_S`), e ela não avisa duas
    vezes a mesma queda. Para ver cada queda avisada, espere uns 5 s entre uma e outra;
- uma faixa grande "QUEDA DETECTADA" ou "PEDIDO DE AJUDA" (o botão da placa segurado por 3 s);
- os atributos da última janela (pico, queda livre, quietude, inclinação);
- os avisos da placa.

Com a central, o botão da placa também chega a ela: segurar 3 s publica o alerta `ajuda`, e dois toques publicam o
`cancelado` do último alerta.

Teclas: `c` = "estou bem" (publica o `cancelado` do último alerta, como os dois toques); `q` = sai.

Ao abrir a porta, o programa reinicia a placa, para ler no boot o id da pulseira e o modelo (`--sem-reset`
desliga isso).

Com a central, o programa publica no contrato do hub ([`docs/protocolo.md`](../docs/protocolo.md)):
- `status` online, com `"fw":"demo-usb"`;
- `pulseira/<id>` com a atividade: o primeiro logo, e depois um resumo a cada 5 min, como o hub;
- o `alerta` `queda` com `a2` e `prob`, a cada queda que a placa decide. Ele aparece na tabela de alertas do
  Grafana (coluna P(queda)) e, com o bot configurado, no Telegram.

Lembre do serviço Mosquitto do Windows: use o IP da máquina, não `localhost` (seção 7).

Para ensaiar sem a placa, `--gravar sessao.log` guarda o que chega da serial, e `--reproduzir sessao.log` toca a
sessão de novo no mesmo ritmo.

Se o link USB piscar (no Windows aparece `GetOverlappedResult failed`), o título da janela mostra "PERDIDA,
reabrindo…" e a leitura volta sozinha quando a porta reaparece, sem resetar a placa.

## 3. Telegram

1. Crie um bot com o [@BotFather](https://t.me/BotFather) e copie o token.
2. Mande qualquer mensagem ao bot e descubra o `chat_id` em
   `https://api.telegram.org/bot<token>/getUpdates`.
3. Preencha `TELEGRAM_TOKEN` e `TELEGRAM_CHAT_ID` no `.env` e rode `docker compose up -d notificador`.

Sem token, o notificador só imprime nos logs o que enviaria.

O nome, a descrição, o "sobre" e a foto do bot (com o prompt que a gerou) ficam em
[`notificador/bot/`](notificador/bot/README.md), para recriá-lo igual. Lá também está como mandar os alertas a
um grupo da equipe em vez de uma pessoa.

## 4. Ligar um hub de verdade

No firmware do hub (`idf.py menuconfig` em `firmware/room`):

- **MQTT:** URI `mqtt://<IP desta máquina>:1883`, usuário `hub`, senha = `MQTT_HUB_PASSWORD`, além de site e
  quarto.
- **Network (Wi-Fi):** SSID e senha do Wi-Fi.

A pulseira normalmente não fala com a central: manda tudo ao hub por ESP-NOW. Com a opção *Also join the
Wi-Fi and talk to the central over MQTT* (`menuconfig` → Wearable, em `firmware/gadget`), ela usa os mesmos
dois menus, com usuário `pulseira` e senha `MQTT_PULSEIRA_PASSWORD`, e o mesmo site e quarto do hub. Aí
publica `pulseira/<id>/telemetria` (medição `pulseira_telemetria` no InfluxDB) e, se o hub não confirmar uma
queda, o próprio alerta, que o notificador marca como "enviado pela própria pulseira".

Libere as portas 1883 e 9001 no firewall se o hub estiver em outra máquina:

```powershell
New-NetFirewallRule -DisplayName "Mosquitto MQTT" -Direction Inbound -Protocol TCP -LocalPort 1883,9001 -Action Allow
```

**Rede para uma demonstração:** o IP da máquina vai compilado na URI do hub, então convém uma rede em que ele não
mude. O "Hotspot móvel" do Windows (Configurações → Rede e Internet) deixa o PC sempre em `192.168.137.1`:
- escolha a banda de **2,4 GHz**, porque o ESP32 não usa 5 GHz;
- confira o canal na linha `connected, ip …, channel N` do hub: a pulseira só procura do 1 ao 11.

Para ver o hub chegando ao broker, sem o Grafana:

```powershell
docker compose exec mosquitto mosquitto_sub -u painel -P <MQTT_PAINEL_PASSWORD> -v -t "idoso/#"
```

Dentro do container não há o problema do serviço Mosquitto do Windows. Os passos da demonstração de duas placas
estão em [`firmware/room/README.md`](../firmware/room/README.md), "Demonstração: hub só com o PIR".

## 5. Ajustar as regras de um quarto

As regras rodam no hub, e os parâmetros mudam sem regravar a placa: publique em `config/desejada` com o
usuário `painel`. A mensagem é retida, então o hub a recebe mesmo se estiver desligado agora. O hub responde em
`config/aplicada`, com os valores em uso ou com o erro que fez recusar a configuração.

```bash
mosquitto_pub -h localhost -u painel -P <MQTT_PAINEL_PASSWORD> -r -q 1 \
  -t idoso/butanta/quarto101/config/desejada -m '{"saida_noturna_min":2,"banheiro_min":3}'
```

No PowerShell 5.1, escape as aspas internas com `\"`.

## 6. Testes

```powershell
python -m unittest discover -s notificador     # lógica do notificador
python -m unittest discover -s grafana         # o usuário de leitura (visitante.py), com uma API falsa
python -m unittest discover -s ponte           # a ponte: mapeamento das mensagens e banco local (precisa do Faker)
python -m unittest discover -s banco_central   # o cadastro da pulseira real (cadastro.py), com uma API falsa
python -m unittest test_demo_pulseira          # leitura da serial, filtro e alerta do demo_pulseira.py
```

Os testes da API e dos bancos ficam no submódulo (`banco/`, com o `uv`): `cd banco; uv run pytest`
(instruções em `banco/README.md`).

## 7. Problemas comuns

| Sintoma | Causa provável | Solução |
|---|---|---|
| O simulador conecta, mas nada chega ao Grafana nem ao notificador | o **serviço Mosquitto do Windows** escuta em `127.0.0.1:1883` e atende `localhost` antes do Docker | use `--host <IP da máquina>` (`ipconfig`), ou pare o serviço como administrador: `net stop mosquitto` e `Set-Service mosquitto -StartupType Manual` |
| `Connection Refused: not authorised` | senha errada, ou usuário diferente de `hub`/`pulseira`/`telegraf`/`notificador`/`painel` | confira o `.env`; trocou a senha? `docker compose restart mosquitto` |
| `docker compose up` reclama de `MQTT_PULSEIRA_PASSWORD` | `.env` criado antes desse usuário existir | acrescente `MQTT_PULSEIRA_PASSWORD=<senha>` ao `.env` (modelo em `.env.example`) |
| Mosquitto reinicia sem parar, com `set: illegal option -` no log | `mosquitto/entrypoint.sh` salvo com fim de linha CRLF | converta para LF (o `.gitattributes` já força LF nos `*.sh` do git) |
| `docker compose up` reclama de variável | `.env` ausente ou incompleto | `copy .env.example .env` e preencha |
| Painel do Grafana vazio | ainda não chegou nenhuma mensagem, ou o quarto escolhido no topo não é o do hub | rode o simulador e escolha o quarto no seletor |
| Topo do painel em "sem leitura", com o histórico embaixo | o hub está offline: presença, portas, pulseira e temperatura do topo só valem para o que chegou na conexão atual do hub (e a temperatura, nos últimos 15 min) | ligue o hub (ou o simulador); os estados voltam assim que ele conecta, porque ele republica todos ao conectar |
| Um tópico chega ao broker (`mosquitto_sub` mostra), mas não ao InfluxDB | o consumidor do Telegraf usa sessão persistente: o broker guarda as assinaturas antigas, e o Telegraf não assina os tópicos novos | ao mudar os `topics` de um consumidor no `telegraf.conf`, troque também o `client_id` dele e `docker compose restart telegraf` |
| Hub não conecta | IP, usuário ou senha errados no `menuconfig`, ou firewall | veja o log do hub e `docker compose logs mosquitto`; libere a porta 1883 |
| `docker compose up` falha em `banco/api` ("path not found") | o clone não trouxe o submódulo | `git submodule update --init` na raiz do projeto |
| `docker compose up` reclama de `POSTGRES_PASSWORD`, `API_KEY` ou `MQTT_PONTE_PASSWORD` | `.env` criado antes do banco relacional | acrescente as variáveis do bloco "Relational database" do `.env.example` ao `.env` |
| A API não sobe: "chaves iguais" no log | duas das `API_KEY*` com o mesmo valor | cada papel precisa de uma chave diferente |
| Na ponte, `rejeitado (HTTP 400): pulseira não cadastrada` ou `sensor não cadastrado` | o hub publica uma pulseira ou uma porta que o banco não conhece | a pulseira real vai em `PULSEIRA_REAL` no `.env` (e `docker compose up -d` de novo); outras pulseiras e portas, pelo cadastro da API (seção 8) |
| O painel "Alertas e atendimentos" dá erro de login no PostgreSQL | a `GRAFANA_PG_PASSWORD` mudou depois que o banco foi criado (ela só é aplicada na criação) | `docker compose exec postgres psql -U ilpi -d ilpi -c "ALTER ROLE grafana_leitura PASSWORD '<nova>'"` |

## 8. Banco relacional

O PostgreSQL guarda o que precisa de relações e não pode expirar: as ILPIs, os quartos e seus sensores, os
residentes e o histórico de quarto de cada um, as pulseiras e seus donos, os cuidadores, as leituras e os
**alertas, com o ciclo de vida** (ativo → resolvido pelo hub, cancelado pelo residente ou atendido por um
cuidador). O InfluxDB continua com as séries dos painéis.

```
hub (MQTT) ─▶ Mosquitto ─▶ ponte ─ SQLite por quarto (fila) ─ HTTPie ─▶ API Flask ─▶ PostgreSQL ◀─ Grafana (só leitura)
                                                                         ▲
                                              cuidador (HTTPie, Postman) ┘  POST /alertas/<id>/resolucao
```

- **O banco e a API** são o trabalho do grupo em Fundamentos de Software e Arquitetura, trazido como submódulo
  (`banco/`, repositório próprio). O contrato da API está em [`banco/docs/api.md`](banco/docs/api.md), e o
  esquema em [`banco/sql/api_postgres.sql`](banco/sql/api_postgres.sql). O cadastro inicial (ILPI Butantã, quartos
  101 e 102 com os sensores do hub, residentes fictícios, cuidadores, a pulseira `a1b2c3` do simulador) é criado
  pela própria API ao subir.
- **A ponte** ([`ponte/ponte.py`](ponte/ponte.py)) assina `alerta`, `porta/<id>`, `presenca` e `temperatura` e
  entrega tudo à API. Se a API cair, ela guarda no SQLite (volume `ponte-data`) e tenta de novo em 10, 20, 40… até
  300 s; com a ponte parada, o broker guarda os alertas para ela (sessão persistente).
- **A pulseira real:** ponha o MAC dela em `PULSEIRA_REAL` no `.env` (os 3 últimos bytes, como no tópico
  `pulseira/<id>`). O serviço `banco-cadastro` a cadastra e a entrega a um residente do `quarto101`.
- **As chaves** da API têm papéis: `API_KEY` (administração, tudo), `API_KEY_CONTROLADOR` (só envia; a ponte usa)
  e `API_KEY_CONSULTA` (só lê).
- **O painel** "Alertas e atendimentos" (pasta Monitoramento do Grafana) lê o PostgreSQL com o papel só de
  leitura `grafana_leitura`: alertas em aberto, desfecho dos alertas do período e tempo de atendimento por
  cuidador.

**Exemplos** (o HTTPie já está no contêiner da ponte; da máquina, qualquer cliente HTTP serve). O
`--ignore-stdin` impede o HTTPie de ler a entrada padrão como corpo, o que trocaria o GET por um POST. Os alertas em
aberto e os relatórios, com a chave de consulta:

```powershell
$e = Get-Content .env | ConvertFrom-StringData
docker compose exec ponte http --ignore-stdin api:5000/relatorios/alertas-ativos "X-API-Key:$($e.API_KEY_CONSULTA)"
docker compose exec ponte http --ignore-stdin api:5000/relatorios/atendimentos "X-API-Key:$($e.API_KEY_CONSULTA)"
docker compose exec ponte http --ignore-stdin api:5000/cuidadores id_ilpi==1 "X-API-Key:$($e.API_KEY_CONSULTA)"
```

Um cuidador atende o alerta 7 (chave de administração):

```powershell
docker compose exec ponte http --ignore-stdin POST api:5000/alertas/7/resolucao id_cuidador:=2 "X-API-Key:$($e.API_KEY)"
```
