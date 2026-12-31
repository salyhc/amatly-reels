#!/bin/bash
# prep.sh SCENE pictures...   distances, car mask, empty road, plates
cd /home/claude/city; s=$1; shift
[ -f dep_$s.npy ] || timeout 300 python3 shot.py $s 1080 1 dep_$s.npy 2>&1 | cut -c1-90
timeout 300 python3 shot.py $s 1080 1 car_$s.npy 2>&1 | cut -c1-90
[ -f L_${s}_nc.jpg ] || timeout 300 python3 shot.py $s 2160 1 L_${s}_nc.jpg 2>&1 | cut -c1-90
python3 - "$s" <<'P'
import numpy as np,cv2,sys
s=sys.argv[1]; c=np.load(f'car_{s}.npy'); d=np.load(f'dep_{s}.npy')
if c.shape==d.shape: m=((c>0)&(np.abs(c-d)<.6)); np.save(f'car_{s}.npy',(cv2.resize(m.astype(np.float32),(540,960),interpolation=cv2.INTER_AREA)>.05).astype(np.uint8)); print('cars',int(m.sum()))
P
python3 plates.py $s "$@"
