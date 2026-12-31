cd /home/claude/r26
while pgrep -f "hr26.py flyA" >/dev/null; do sleep 2; done
python3 hr26.py softA:40-92 lastB:28-44
