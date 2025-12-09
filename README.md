# Orman Koruyuculari

Turkiye'nin ormanlarini ve yangin onleme bilincini ogreten egitici bir 2D macera oyunu.

## Kurulum

```bash
# Gereksinimleri kur
pip install -r requirements.txt

# Oyunu calistir
python main.py
```

## EXE Olusturma (Windows)

```bash
# Otomatik exe olustur
python build_exe.py

# veya manuel
dis
```

EXE dosyasi `dist/OrmanKoruyuculari.exe` konumunda olusturulur.

## Kontroller

- **WASD / Ok Tuslari**: Hareket
- **E**: NPC ile konus
- **Sol Tik**: Yangin sondur
- **TAB**: Bilgi kartlari
- **ESC**: Menu / Kapat

## Seviyeler

1. **Manavgat Ormani** (Akdeniz) - Cam kiriklari ve yangin tehlikesi
2. **Kazdaglari Ormani** (Marmara) - Yangin ucgeni ve ruzgar etkisi
3. **Amanos Ormanlari** (Hatay) - Elektrik ve sigara tehlikeleri
4. **Kozan Ormani** (Adana) - Ekosistem farkindaligi
5. **Buyuk Yangin** (Turkiye Geneli) - Final seviyesi

## Puanlama

- Dogru cevap: +10 puan
- Hayvan kurtarma: +15 puan
- Yangin sondurme: +20 puan
- Atik toplama: +25 puan
- Yanlis cevap: -10 puan
- Mukemmel seviye: +50 bonus

## Rutbeler

- 300+ puan: Ormanin Bekcisi
- 200+ puan: Orman Kahramani
- 100+ puan: Orman Dostu
- 50+ puan: Farkindali Baslangici
- 0+ puan: Ogrenci Gonullu
