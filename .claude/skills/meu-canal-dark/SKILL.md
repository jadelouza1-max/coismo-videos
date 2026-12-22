---
name: meu-canal-dark
description: Produz um episódio completo do canal dark da Jade (sem aparecer) no estilo "Nesta cidade..." com personagens 3D tipo Roblox, em português do Brasil. Testa a ideia, escreve o roteiro, monta as cenas, narra, legenda, renderiza o Short vertical e entrega título, descrição e hashtags. Use quando ela escrever /meu-canal-dark, pedir vídeo, episódio, roteiro ou ideia para o canal dark, canal sem rosto ou "Nesta cidade", ou mandar uma regra absurda de cidade para virar vídeo, mesmo sem citar o comando.
---

# Meu canal dark

De uma ideia da Jade a um Short pronto para ela revisar e postar. Este arquivo cuida do que muda em português e no
canal dela. A montagem das cenas segue a skill `make-town-video` e `bounce/STORY_PIPELINE.md`, do próprio motor.

**Com ela:** português do Brasil, tom próximo, no feminino, direto, sem piada forçada. Discorde quando a ideia for
fraca. Mostre roteiro e imagem, nunca código ou JSON.

**Onde roda:** dentro da pasta do `town-story-engine` (a que tem `make_video.py`). Sem a pasta, clone
`https://github.com/CocajolaOffical/town-story-engine`. Sem `settings.json`, use antes a skill `setup`. Se não der
para renderizar ali, faça até a etapa 3, entregue o roteiro e diga o que ficou faltando.

## 1. Memória do canal

Leia `my-notes/meu-canal.md` e `my-notes/what-works.md`. Se o primeiro não existir, pergunte de uma vez: nome do
canal, para quem ele fala (adultos ou crianças) e o tema fixo, se houver. Salve as respostas nele.

O público importa: vídeo com visual de jogo pode ser entendido como infantil, e conteúdo "para crianças" no YouTube
perde anúncios personalizados e comentários. Se o canal é para adultos, use situações de adulto (boleto, chefe,
grupo da família, ex) e lembre a Jade de responder com verdade a pergunta "é conteúdo para crianças?".

Registre cada episódio nesse arquivo: data, regra, brecha, tipo de final e título.

## 2. Testar a ideia

Sem ideia dela, proponha três. Com ideia, responda a estas perguntas antes de escrever:

| pergunta | reprova se |
|---|---|
| A regra aparece no corpo ou no cenário? | só dá para explicar falando |
| Alguém se reconhece nela? | é absurda sem tocar em algo que as pessoas vivem e não admitem |
| A consequência é grave e imediata? | é só constrangedora |
| Existe uma brecha que resolve o final? | acaba em lição de moral |
| O motor consegue mostrar? | depende de cenário, objeto ou ação que não existe |
| É diferente dos episódios registrados? | repete regra, brecha ou tipo de final |

Se reprovar em alguma, diga qual e ofereça uma versão que passe. A última pergunta protege o canal: o YouTube não
monetiza conteúdo repetitivo ou feito em massa, e trocar só a regra num molde fixo é isso. Varie também a estrutura,
o narrador e o final. Se houver busca na internet, veja se a ideia já foi feita; nunca copie roteiro de outro canal.

## 3. Roteiro

Use a estrutura da skill `town-story-scripts` (regra, exemplos, brecha, alguém em perigo, virada, retomada do
começo), com estes ajustes para o português:

- Começa com "Nesta cidade," e traz regra e consequência em até 14 palavras.
- **Cerca de 2,7 palavras por segundo**, não as 4,3 do inglês: 30 s = 80 palavras, 45 s = 120, 60 s = 160. O
  comando de voz mostra o ritmo real; ajuste por ele. Sugira 30 a 45 s nos primeiros episódios.
- Português falado: "tá", "pra", "cê" quando couber. Frases de 4 a 12 palavras. Leia em voz alta na cabeça: se
  parece tradução, reescreva.
- Números, siglas e valores por extenso ("três mil reais"), porque a voz lê errado e a legenda sai do tempo.
- Sem travessão solto e sem emoji no texto narrado.

Mostre título e roteiro e pergunte se pode produzir. **Espere o sim:** renderizar demora, e o roteiro é onde o gosto
dela mais conta.

## 4. Cenas

Leia `bounce/STORY_PIPELINE.md`, o começo de `bounce/tools/plan_story.py` e `examples/demo/plan.json`. Escolha um
nome curto sem acento (`saldo_na_cabeca`) e crie com `python make_video.py new <nome> --text "<roteiro>"`.

Preencha o `plan.json`. Duas diferenças do inglês:

- Todo beat leva `"en"`, a tradução fiel da frase. O motor só entende inglês ao conferir se a imagem mostra o que a
  fala diz; sem esse campo, ele aprova qualquer coisa calado. Não omita da tradução um objeto que a cena não mostra.
- `"w3"` é a quarta palavra da frase **em português**.

Placas e textos em cena também ficam em português.

## 5. Voz e conferência

```
python <pasta desta skill>/scripts/voz_pt.py voz <nome> --segundos 45
python <pasta desta skill>/scripts/voz_pt.py conferir <nome>
python make_video.py check <nome>
```

Não use `make_video.py voice`: ele narra com sotaque americano. O `voz_pt.py` lê o texto do `plan.json`; mudou uma
fala, rode de novo.

| voz | como é |
|---|---|
| `kore` | mulher, Google AI Studio; narradora do canal, aprovada pela Jade |
| `aoede` | mulher, Google AI Studio; personagens femininas, aprovada pela Jade |
| `puck` | homem, Google AI Studio; personagens masculinos, aprovado pela Jade |
| `francisca` | mulher, Microsoft, precisa de internet; reserva sem chave, aprovada pela Jade; legenda no tempo exato |
| `antonio` | homem, Microsoft, aprovado pela Jade |
| `pf_dora` | mulher, offline; reserva automática; legenda com tempo aproximado |
| `pm_alex` | homem, offline |

Troque a voz do episódio com `--voz <nome>`.

**Dirija a narração.** A Jade reprovou voz lida no mesmo tom do começo ao fim: ela quer narradora empolgada e
persuasiva. No `plan.json`, dê a cada beat um `"tom"`: `gancho` (abertura), `susto` (queda, impacto), `empolgada`,
`fofoca` (confidência), `suspense` (antes da virada), `virada`, `normal`. Alterne, porque tudo empolgado também cansa.
Use `"quem": "antonio"` para outro personagem falar; frases curtas de diálogo funcionam melhor que narração dividida.
O tom e a troca de voz funcionam com as vozes do Google e da Microsoft; não misture as duas no mesmo episódio.
O tom `triste` serve para fala magoada ou disfarçada. Com o Google, `"estilo"` no beat descreve a atuação em palavras.

**Vozes do Google** (`--voz kore --velocidade 1.05`) precisam de uma chave do Google AI Studio: na nuvem, em Network
secrets (host `generativelanguage.googleapis.com`, header `x-goog-api-key`); no computador, `GEMINI_API_KEY` em
`keys.env`. Nunca peça a chave no chat. A conta gratuita permite 10 gravações por dia por modelo, por isso o script
grava uma tomada por voz (até 3 por episódio) e guarda em cache: mudar uma frase regrava só a voz que a fala.
Se aparecer `CONFERIR beat N`, ouça ou transcreva esse trecho antes de renderizar.

**Continuidade:** quem afundou continua afundado nas cenas seguintes. O 4º número de `place` é a profundidade inicial
(0.6 canela, 1.0 joelho, 2.0 cintura, 3.8 pescoço). Use `"belly": false` no plano para afundar sem engordar.

Corrija o `plan.json` até as duas conferências darem zero problemas.

## 6. Vídeo

`python make_video.py preview <nome>` e olhe as folhas `bounce/clips/<nome>/sheet_*.jpg`: lugar certo, rosto visível,
gancho em movimento, legenda com acento. Corrija, repita, e só então `python make_video.py final <nome>`, em segundo
plano. Sem placa de vídeo, meça alguns quadros antes e diga a previsão; pode levar horas.

## 7. Entrega

- O vídeo (`bounce/clips/<nome>/out.mp4`).
- Três títulos de 2 a 6 palavras, com o seu preferido e o motivo.
- Descrição de até duas linhas e de 3 a 5 hashtags.
- Uma pergunta para fixar nos comentários que faça a pessoa contar algo dela.
- O que você conferiu e o que não: você não ouve o áudio, então peça que ela escute a voz.

**Não poste nem agende** sem um pedido explícito dela. Não prometa visualizações nem renda. Anote o episódio em
`my-notes/meu-canal.md` e, quando ela trouxer resultados, registre em `my-notes/what-works.md`.
