#!/bin/bash
# Windows EXE build script - Wine kullanarak Linux'tan Windows exe olusturur

echo "======================================================="
echo "  ORMAN KORUYUCULARI - WINDOWS EXE OLUSTURUCU"
echo "======================================================="
echo ""

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

# Wine Python kontrolu
WINE_PYTHON="$HOME/.wine/drive_c/Python312/python.exe"

if [ ! -f "$WINE_PYTHON" ]; then
    echo "[!] Wine icinde Python bulunamadi!"
    echo ""
    echo "Windows Python kurulumu icin:"
    echo "1. https://www.python.org/downloads/windows/ adresinden"
    echo "   Python 3.12 Windows installer indirin"
    echo "2. wine python-3.12.x-amd64.exe calistirin"
    echo "3. Kurulum sirasinda 'Add to PATH' secenegini isaretleyin"
    echo "4. Bu scripti tekrar calistirin"
    echo ""
    exit 1
fi

echo "[OK] Wine Python bulundu"

# PyInstaller ve pygame kur
echo "[..] Gerekli paketler kuruluyor..."
wine "$WINE_PYTHON" -m pip install pyinstaller pygame -q 2>/dev/null

echo "[..] Windows EXE olusturuluyor..."
echo "    Bu islem 2-3 dakika surebilir..."
echo ""

# PyInstaller calistir
wine "$WINE_PYTHON" -m PyInstaller \
    --onefile \
    --windowed \
    --name=OrmanKoruyuculari \
    --add-data="config.py;." \
    --add-data="harita.jpg;." \
    --clean \
    --distpath=dist_windows \
    main.py

if [ $? -eq 0 ]; then
    echo ""
    echo "======================================================="
    echo "  BASARILI!"
    echo "======================================================="
    echo ""
    echo "Windows EXE olusturuldu:"
    echo "  $SCRIPT_DIR/dist_windows/OrmanKoruyuculari.exe"
    echo ""
    echo "Bu dosyayi Windows kullanicilarina gonderebilirsin!"
    echo "======================================================="
else
    echo ""
    echo "[HATA] Build basarisiz!"
fi
