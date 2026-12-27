cd /tmp/claude-0/s/471437526342/scratchpad/bp3d
echo $1 | tr ',' '\n' | xargs -P 4 -I{} sh -c "timeout 200 /opt/blender5/venv/bin/python darw.py {} t $2 > ld_{}.txt 2>&1 || true"
for i in $(echo $1|tr ',' ' '); do grep -HE "Error|line [0-9]+, in E|Segm" ld_$i.txt; done
python3 folha.py $(echo $1|sed 's/\([0-9]*\)/d\1/g') $2 ${3:-2}
grep -h TEMPO ld_*.txt | tail -4
