ffmpeg -v error -y -f concat -safe 0 -i l.txt -i a.wav -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5 -ar 48000 -movflags +faststart ${1:-out.mp4}
