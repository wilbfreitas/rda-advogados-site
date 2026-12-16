#!/bin/bash
# Publica os artigos da fila (tools/queue) cuja data ja chegou. Uso: bash tools/publish_due.sh [AAAA-MM-DD]
set -e
cd "$(dirname "$0")/.."
git pull --rebase -q
TODAY=${1:-$(TZ=America/Fortaleza date +%F)}
python3 tools/inject.py "$TODAY"
python3 tools/prerender.py | tail -2
python3 tools/sitemap.py "$TODAY"
if [ -z "$(git status --porcelain)" ]; then echo "Nada novo para publicar em $TODAY"; exit 0; fi
git add -A
git commit -q -m "Blog: publicacao agendada de $TODAY" -m "Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>" -m "Claude-Session: https://claude.ai/code/session_01Dm2DnxBXc7pmHDGjJvHPGZ"
git push -q
echo "Publicado em $TODAY"
