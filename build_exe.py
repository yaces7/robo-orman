#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Orman Koruyuculari - Windows Executable Olusturucu
Bu script WINDOWS bilgisayarda calistirilmalidir!
"""

import subprocess
import sys
import os

def main():
    print("\n" + "="*55)
    print("  ORMAN KORUYUCULARI - WINDOWS EXECUTABLE OLUSTURUCU")
    print("="*55 + "\n")
    
    if sys.platform != "win32":
        print("[!] UYARI: Bu script Windows'ta calistirilmalidir!")
        print("    Linux icin build_linux.py kullanin.")
        print("\n    Windows kullanicisi icin:")
        print("    1. Bu klasoru Windows'a kopyalayin")
        print("    2. Python 3 yukleyin (python.org)")
        print("    3. python build_exe.py calistirin")
        return
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    venv_dir = os.path.join(script_dir, "build_venv_win")
    
    # Virtual environment olustur
    if not os.path.exists(venv_dir):
        print("[..] Virtual environment olusturuluyor...")
        subprocess.check_call([sys.executable, "-m", "venv", venv_dir])
        print("[OK] Virtual environment olusturuldu")
    
    # Venv icindeki python ve pip
    venv_python = os.path.join(venv_dir, "Scripts", "python.exe")
    venv_pip = os.path.join(venv_dir, "Scripts", "pip.exe")
    
    # PyInstaller ve pygame kur
    print("[..] Gerekli paketler kuruluyor...")
    subprocess.check_call([venv_pip, "install", "pyinstaller", "pygame", "-q"])
    print("[OK] Paketler kuruldu")
    
    print("\n[..] Windows executable olusturuluyor...")
    print("    Bu islem 2-3 dakika surebilir...\n")
    
    # PyInstaller komutu - Windows icin
    cmd = [
        venv_python, "-m", "PyInstaller",
        "--onefile",
        "--windowed",
        "--name=OrmanKoruyuculari",
        "--add-data=config.py;.",           # Windows ; kullanir
        "--add-data=harita.jpg;.",
        "--clean",
        "--distpath=" + os.path.join(script_dir, "dist_windows"),
        "--workpath=" + os.path.join(script_dir, "build_win"),
        "--specpath=" + script_dir,
        os.path.join(script_dir, "main.py")
    ]
    
    try:
        subprocess.check_call(cmd, cwd=script_dir)
        
        print("\n" + "="*55)
        print("  BASARILI!")
        print("="*55)
        print("\nWindows executable olusturuldu:")
        print(f"  {os.path.join(script_dir, 'dist_windows', 'OrmanKoruyuculari.exe')}")
        print("\nBu .exe dosyasini Windows kullanicilarina gonderebilirsin!")
        print("="*55 + "\n")
        
    except subprocess.CalledProcessError as e:
        print(f"\n[HATA] Build basarisiz: {e}")

if __name__ == "__main__":
    main()
