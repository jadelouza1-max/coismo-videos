# fila única: script, lista, pasta. Pula o que já está pronto; retoma de onde parou
cd /tmp/claude-0/s/471437526342/scratchpad/bp3d
xargs -P 4 -L 1 sh -c 'n=$(ls '$3'/$0 2>/dev/null | wc -l); [ "$n" -ge "$1" ] && [ "$0" != 13 ] || nice /opt/blender5/venv/bin/python '$1' $0 f $1 > g_'$3'_$0.txt 2>&1' < $2
while read i n; do k=$(ls $3/$i 2>/dev/null | wc -l); [ $k -ge $n ] || echo "falta $i $k/$n"; done < $2; echo "fim $3"
