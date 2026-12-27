cd /tmp/claude-0/s/471437526342/scratchpad/bp3d; P=/opt/blender5/venv/bin/python
for id in 1 3 6; do mkdir -p f2_$id; for k in 0 1 2 3; do $P finod.py $id $k 4 | tail -1 & done; wait
for f in f2_$id/*.jpg; do ffmpeg -v error -y -i $f -vf 'scale=1080:1920:flags=lanczos,unsharp=5:5:.55' -q:v 3 id/$id/$(basename $f); done; echo "$id $(ls f2_$id | wc -l) $(ls id/$id | wc -l)"; done
