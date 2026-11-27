#!/usr/bin/env bash
cd "$(dirname "$0")"
PORT=8090
python3 -m http.server $PORT --bind 127.0.0.1 >/dev/null 2>&1 &
sleep 1
xdg-open "http://127.0.0.1:$PORT/index.html" >/dev/null 2>&1 || echo "Открой в браузере: http://127.0.0.1:$PORT/index.html"
echo "SKY EXPORT Mini App запущено: http://127.0.0.1:$PORT/index.html (остановить: kill $!)"
wait
