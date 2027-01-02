#!/bin/bash
# get.sh NAME.ext ...   fetches files from the branch "clips": pictures into src/, films into clips/ (with their sound as wav)
cd /home/claude/amatly-reels && git fetch -q --depth 1 origin clips 2>/dev/null
for n in "$@"; do
  if ! git cat-file -e FETCH_HEAD:$n 2>/dev/null; then echo "$n not there yet"; continue; fi
  case $n in
  *.mp4) m=${n#w_}; git show FETCH_HEAD:$n > /home/claude/r29/clips/$m; ffmpeg -v error -y -i /home/claude/r29/clips/$m -vn -ac 2 -ar 48000 /home/claude/r29/clips/${m%.mp4}.wav; ffprobe -v error -select_streams v -show_entries stream=width,height,nb_frames,r_frame_rate,bit_rate -of csv=p=0 /home/claude/r29/clips/$m | sed "s#^#$m #";;
  *) git show FETCH_HEAD:$n > /home/claude/r29/src/$n; echo "$n $(stat -c %s /home/claude/r29/src/$n)";;
  esac
done
