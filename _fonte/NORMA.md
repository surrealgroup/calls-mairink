# Norma dos cartões de link · Grupo Mairink

Todo link enviado ao cliente (agendar, confirmar, lembrar, remarcar, cancelar) tem UM objetivo,
uma página de cartão própria e o mesmo banner. Fonte única: `cartoes.json` + `cartao.template.html`.
Para criar ou alterar um cartão: edite `cartoes.json`, rode `python3 _fonte/gerar.py`, commit e push.
Nunca edite os `index.html` dos cartões à mão.

## Regras (o gerador bloqueia o que quebrar)
- Agenda (`/`, único link enviado à mão): banner grande 1200x630 (1,91:1). Cartões automáticos (confirmada, lembrete, reuniao, remarcar, cancelar): miniatura quadrada 800x800 (`cartao/thumb-quadrada-800.jpg`), o formato que o STEVO entrega. Imagens leves, URL absoluta https.
- Título até 60 caracteres: "<Ação> · Grupo Mairink". Resumo até 125 caracteres, diz o que acontece ao tocar.
- Sem travessão. PT-BR. Sem dado pessoal na URL: só o código da sala (`?m=`) ou o id do compromisso (`?e=`).
- O código é validado (letras, números, `-`, `_`, 8 a 40) antes do redirecionamento; sem código, abre a agenda.
- A página da agenda (`/index.html`) só tem meta tags alteradas; calendário e foto do Gustavo não se tocam.
- Conferir no opengraph.xyz (0 erros) antes de dizer "pronto".

## Cartões
| Link | Objetivo | Destino |
|---|---|---|
| `/` | Agendar a call | agenda (GHL) |
| `/confirmada/` | Confirmar o horário reservado | Meet (`?m=`) |
| `/lembrete/` | Lembrar a reunião (24h e 1h) | Meet (`?m=`) |
| `/reuniao/` | Entrar na chamada (5 min antes) | Meet (`?m=`) |
| `/remarcar/` | Escolher novo dia e horário | GHL (`?e=`) |
| `/cancelar/` | Cancelar e liberar o horário | GHL (`?e=`) |

## Envio
Pelo STEVO o cartão sai compacto (a API só anexa miniatura pequena). Formato grande: aguardando o suporte do STEVO.
Ver a nota de memória `mairink-cartao-whatsapp-stevo`.
