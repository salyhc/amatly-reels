#!/bin/bash
cd /home/claude/city
while pgrep -f "mov.py year" >/dev/null; do sleep 2; done
python3 mov_soft.py fly 1080 2 f_fly2 0 6 24 $1/2 > fly2_$1.log 2>&1
