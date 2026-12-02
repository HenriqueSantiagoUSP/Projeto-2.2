# Bot do Telegram

O notificador (`../notificador.py`) envia os alertas por este bot. Esta pasta guarda a **identidade** do bot (nome,
textos e foto), para recriá-lo igual se for preciso. O token e o `chat_id` **não** ficam aqui: são segredos e vão
só no `interface/.env`, que o git ignora. Como preenchê-los: [`interface/README.md`](../../README.md), seção 3.

A pasta não entra na imagem do Docker: o `Dockerfile` copia só o `notificador.py` e o `requirements.txt`.

## Identidade

| Campo | Valor |
|---|---|
| Nome de exibição | Alerta Quarto |
| Usuário | `@alerta_quarto_bot` |
| Foto | `foto-perfil.jpg` (JPEG quadrado, 2048×2048) |

### Descrição

Aparece na conversa vazia, antes de tocar em **Iniciar**. Limite de 512 caracteres; este texto tem 497.

```
Alertas do sistema de monitoramento de idosos em ILPI (projeto acadêmico da Poli-USP).

Avisa os cuidadores na hora:
🚨 queda detectada pela pulseira
🆘 pedido de ajuda pelo botão da pulseira
🚪 saída noturna ou banheiro prolongado
💤 inatividade fora do normal
🌡️ temperatura do quarto fora do limite
🔋 pulseira sem sinal ou com bateria baixa

Cada aviso traz o quarto e o horário, e chega outra mensagem quando o alerta é resolvido ou cancelado. O bot só envia avisos e não responde mensagens.
```

A lista segue os tipos de alerta de [`docs/protocolo.md`](../../../docs/protocolo.md). Se um tipo entrar ou sair
de lá, atualize este texto e aplique de novo no BotFather.

### Sobre

Aparece no perfil do bot. Limite de 120 caracteres; este texto tem 110.

```
Alertas de queda, pedido de ajuda e rotina dos quartos para cuidadores de ILPI. Projeto acadêmico da Poli-USP.
```

## Como aplicar no @BotFather

| Comando | O que faz |
|---|---|
| `/newbot` | cria o bot: pede o nome de exibição e o usuário (termina em `bot`, único no Telegram) e devolve o token |
| `/setdescription` | a descrição acima |
| `/setabouttext` | o "sobre" acima |
| `/setuserpic` | a foto: envie `foto-perfil.jpg` **como foto**, não como arquivo |

Cada comando pergunta qual bot alterar: escolha `@alerta_quarto_bot`.

## Foto de perfil

O Telegram mostra a foto num círculo de uns 40 px na lista de conversas. Por isso ela é um ícone simples,
centralizado, com margem para o corte redondo, fundo sólido e sem texto. A foto foi gerada por IA a partir deste
prompt (o gerador acrescentou o coração na tela da pulseira):

```
Flat vector app icon for a caregiver alert bot. A stylized smart wristband seen from the front, with a small notification bell glowing above it and two curved signal waves. Solid deep teal background (#0F6E6E), wristband in white, bell in warm orange (#F5A623). Minimalist, friendly and reassuring, not alarming. Thick clean shapes, centered composition with generous padding so it survives a circular crop, high contrast, readable at very small sizes. No text, no letters, no people, no medical cross. Square 1:1, 1024x1024.
```

Prompt negativo, para os geradores que têm esse campo:

```
text, letters, watermark, red cross, photorealistic, 3D render, gradients, busy background, thin lines, small details, clutter
```

Sem cruz vermelha: é um emblema protegido e passaria a ideia de um serviço médico oficial.

## Para quem o bot envia

Um bot do Telegram não manda mensagem para um número de telefone: só para uma conversa que alguém iniciou com
ele, identificada pelo `chat_id`. O `.env` aceita um `chat_id`:

- **conversa particular:** a pessoa abre `t.me/alerta_quarto_bot` e toca em **Iniciar**. Bom para testar;
- **grupo da equipe:** crie um grupo com os cuidadores, adicione o bot e mande `/start@alerta_quarto_bot` no grupo.
  Todos recebem o mesmo alerta. O `chat_id` de grupo é negativo (`-100…`).

Depois de trocar o `chat_id` no `.env`, recrie o notificador (`docker compose up -d notificador`): o container só
lê o `.env` quando é criado.
