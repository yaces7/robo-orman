#!/bin/bash
# Orman Koruyucuları Oyununu Başlat

SCRIPT_DIR="$(dirname "$0")"

# Virtual environment kontrolü
if [ ! -d "$SCRIPT_DIR/venv" ]; then
    echo "Virtual environment oluşturuluyor..."
    python3 -m venv "$SCRIPT_DIR/venv"
    "$SCRIPT_DIR/venv/bin/pip" install pygame
fi

# Oyunu başlat
echo "Orman Koruyucuları başlatılıyor..."
"$SCRIPT_DIR/venv/bin/python" "$SCRIPT_DIR/main.py"
