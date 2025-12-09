#!/bin/bash
# Orman Koruyuculari - Linux Build Script (venv ile)

echo ""
echo "======================================================="
echo "  ORMAN KORUYUCULARI - LINUX BUILD"
echo "======================================================="
echo ""

# Virtual environment olustur
echo "[1/5] Virtual environment olusturuluyor..."
python3 -m venv venv

# venv aktif et
echo "[2/5] Virtual environment aktif ediliyor..."
source venv/bin/activate

# Gereksinimleri kur
echo "[3/5] Gereksinimler kuruluyor..."
pip install --upgrade pip
pip install pygame pyinstaller

# Build
echo "[4/5] Executable olusturuluyor..."
echo "      (Bu islem 1-2 dakika surebilir)"
echo ""
pyinstaller \
    --onefile \
    --windowed \
    --name=OrmanKoruyuculari \
    --add-data="config.py:." \
    --clean \
    --noconfirm \
    main.py

# Sonuc
if [ -f "dist/OrmanKoruyuculari" ]; then
    echo ""
    echo "[5/5] Calistirilabilir yapiliyor..."
    chmod +x dist/OrmanKoruyuculari
    
    # venv deaktif
    deactivate
    
    echo ""
    echo "======================================================="
    echo "  BASARILI!"
    echo "======================================================="
    echo ""
    echo "  Executable: ./dist/OrmanKoruyuculari"
    echo ""
    echo "  Calistirmak icin:"
    echo "    ./dist/OrmanKoruyuculari"
    echo ""
    echo "  Bu dosyayi istedigin yere kopyalayabilirsin!"
    echo "======================================================="
    echo ""
else
    deactivate 2>/dev/null
    echo ""
    echo "[HATA] Build basarisiz oldu!"
    echo ""
fi
