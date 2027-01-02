#!/bin/bash
# push.sh "message"  puts ref/*.jpg and the texts on the branch city, folder r29 (the browser reads them from there)
cd /tmp/cityrepo && mkdir -p r29 && cp /home/claude/r29/ref/*.jpg r29/ && cp /home/claude/r29/*.json r29/ 2>/dev/null; git add -A && git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -qm "${1:-Film 29}" && git push -q origin city 2>&1 | tail -2; git rev-parse --short HEAD
