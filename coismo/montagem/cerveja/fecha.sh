# monta o vídeo completo e a versão curta (rodar com as cenas já interpoladas)
set -e; cd /home/user/town-story-engine/bounce/clips/cerveja; export NODE_PATH=${NODE_PATH:-$(npm root -g)}
N=$(python3 -c "import json;print(int(json.load(open('d.json'))['dur']*30))"); Q=$((N/4+1)); : > l.txt
for k in 0 1 2 3; do I0=$((k*Q)) I1=$(((k+1)*Q)) OUT=c$k.mp4 node r.js & echo "file c$k.mp4" >> l.txt; done; wait
bash ../promete/junta.sh out.mp4
