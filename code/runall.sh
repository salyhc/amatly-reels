#!/bin/bash
cd /home/claude/city
python3 mov.py fly 1080 2 f_fly 0 6 24 $1/2 > fly$1.log 2>&1
python3 mov.py year 1080 2 f_year 0 8 24 $1/2 > y$1.log 2>&1
