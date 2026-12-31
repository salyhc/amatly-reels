#!/bin/bash
# get.sh NAME...  fetches ny_NAME.mp4 (or .jpg) from the branch "clips"
cd /home/claude/amatly-reels && git fetch -q --depth 1 origin clips 2>/dev/null
for n in "$@"; do
  if git cat-file -e FETCH_HEAD:ny_$n.mp4 2>/dev/null; then git show FETCH_HEAD:ny_$n.mp4 > /home/claude/r26/clips/$n.mp4; ffmpeg -v error -y -i /home/claude/r26/clips/$n.mp4 -vn -ac 2 -ar 48000 /home/claude/r26/clips/$n.wav; ffprobe -v error -select_streams v -show_entries stream=width,height,nb_frames,r_frame_rate,bit_rate -of csv=p=0 /home/claude/r26/clips/$n.mp4 | sed "s#^#$n #"
  elif git cat-file -e FETCH_HEAD:ny_$n.jpg 2>/dev/null; then git show FETCH_HEAD:ny_$n.jpg > /home/claude/r26/src/$n.jpg; echo "$n.jpg $(stat -c %s /home/claude/r26/src/$n.jpg)"
  else echo "$n not there yet"; fi
done
