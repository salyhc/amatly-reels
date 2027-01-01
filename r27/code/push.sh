#!/bin/bash
# push.sh "message"  puts ref/*.jpg and the texts on the branch city, folder r27 (the browser reads them from there)
cd /tmp/cityrepo && mkdir -p r27 && cp /home/claude/r27/ref/*.jpg r27/ && cp /home/claude/r27/*.json r27/ 2>/dev/null; git add -A && git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -qm "${1:-Film 27}" && git push -q origin city 2>&1 | tail -2; git rev-parse --short HEAD
