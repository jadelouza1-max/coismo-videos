# COISMO: ferramentas dos vídeos

Tudo o que é preciso para continuar as séries em uma conversa nova.

| pasta | o que tem |
|---|---|
| `cenas3d/` | os cenários em 3D de cada episódio (`cerv`, `rato`, `carne`, `past`, `darw`) e a fila de gravação (`fila.sh`) |
| `montagem/<episódio>/` | falas, tempos, textos da tela, personagem e montagem |
| `montagem/poyais/` | episódio 1 de "Bom demais para ser verdade": falas gravadas (`vo.flac`) e o Coisinho detetive (`coisinho.js`) |
| `roteiros/` | roteiros e legendas |
| `ferramentas/` | transcrição para conferir as falas, junção do vídeo, letras e logo |

## Para continuar
1. Copiar `montagem/<episódio>/` para `bounce/clips/<episódio>/`, junto com o logo e as letras de `ferramentas/`. O `vo.flac` volta a ser `audio/vo.wav`.
2. Os caminhos em `cenas3d/`, `r.js` e `interp.sh` apontam para a pasta temporária antiga: trocar pelo caminho novo.
3. Ordem: `prep.py`, `linha.py`, cenas em 3D (`fila.sh`), `interp.sh`, conferência com `r.js`, `fecha.sh`, `curta.py`.
4. Movimento rápido borra na suavização: regravar o trecho quadro a quadro com `finod.py`.

## Onde paramos
- Série "Quem foi o primeiro?": episódios 1 a 4 prontos. Faltam o 5 (raio dentro do vidro) e o 6 (asteroide Bennu).
- Série "Bom demais para ser verdade": episódio 1 (o país que não existia) com roteiro e falas prontos. Faltam a conferência do chapéu do detetive, os cenários, o vídeo, a capa e as legendas. Depois: Centralia, o aeroporto de mentira, a ilha das cobras e a Torre Eiffel.
- Depois dela: "O Tribunal das Coisas", com as formigas do Maranhão.
