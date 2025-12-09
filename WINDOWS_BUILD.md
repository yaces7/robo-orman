# Windows EXE Oluşturma Rehberi

Linux'tan Windows için doğrudan EXE oluşturulamıyor. İki seçenek var:

## Seçenek 1: Windows Bilgisayarda Build Al (Önerilen)

1. Bu klasörü Windows bilgisayara kopyala
2. Python 3.12 indir ve kur: https://www.python.org/downloads/
   - Kurulumda "Add Python to PATH" seçeneğini işaretle!
3. Komut istemcisini (CMD) aç ve klasöre git
4. Şu komutları çalıştır:

```cmd
pip install pyinstaller pygame
pyinstaller --onefile --windowed --name=OrmanKoruyuculari --add-data="config.py;." --add-data="harita.jpg;." main.py
```

5. `dist\OrmanKoruyuculari.exe` dosyası oluşacak

## Seçenek 2: Wine ile Build (Linux'ta)

1. Windows Python'u Wine'a kur:
```bash
# Python installer indir
wget https://www.python.org/ftp/python/3.12.0/python-3.12.0-amd64.exe

# Wine ile kur
wine python-3.12.0-amd64.exe
```

2. Build scriptini çalıştır:
```bash
./build_windows.sh
```

## Seçenek 3: GitHub Actions (Otomatik)

GitHub'a push yaptığında otomatik Windows build alabilirsin.
`.github/workflows/build.yml` dosyası oluştur.
