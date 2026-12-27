# uso: provas.sh "ids" "us"
echo $1 | tr ',' '\n' | xargs -P 4 -I{} sh -c "timeout 120 /opt/blender5/venv/bin/python cenas.py {} t $2 > log_{}.txt 2>&1 || true"
for i in $(echo $1|tr ',' ' '); do grep -HE "^[A-Za-z]*Error|line [0-9]+, in P|Segm" log_$i.txt; done
