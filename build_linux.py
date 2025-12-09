#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Orman Koruyuculari - Linux Executable Olusturucu
PyInstaller kullanarak Linux icin calistirilabilir dosya olusturur
"""

import subprocess
import sys
import os

def main():
    print("\n" + "="*55)
    print("  ORMAN KORUYUCULARI - LINUX EXECUTABLE OLUSTURUCU")
    print("="*55 + "\n")
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    venv_dir = os.path.join(script_dir, "build_venv")
    
    # Virtual environment olustur
    if not os.path.exists(venv_dir):
        print("[..] Virtual environment olusturuluyor...")
        subprocess.check_call([sys.executable, "-m", "venv", venv_dir])
        print("[OK] Virtual environment olusturuldu")
    
    # Venv icindeki python ve pip
    if sys.platform == "win32":
        venv_python = os.path.join(venv_dir, "Scripts", "python")
        venv_pip = os.path.join(venv_dir, "Scripts", "pip")
    else:
        venv_python = os.path.join(venv_dir, "bin", "python")
        venv_pip = os.path.join(venv_dir, "bin", "pip")
    
    # PyInstaller ve pygame kur
    print("[..] Gerekli paketler kuruluyor...")
    subprocess.check_call([venv_pip, "install", "pyinstaller", "pygame", "-q"])
    print("[OK] Paketler kuruldu")
    
    print("\n[..] Executable olusturuluyor...")
    print("    Bu islem 1-2 dakika surebilir...\n")
    
    # PyInstaller komutu - Linux icin
    cmd = [
        venv_python, "-m", "PyInstaller",
        "--onefile",
        "--windowed",
        "--name=OrmanKoruyuculari",
        "--add-data=config.py:.",
        "--add-data=harita.jpg:.",
        "--clean",
        "--distpath=" + os.path.join(script_dir, "dist"),
        "--workpath=" + os.path.join(script_dir, "build"),
        "--specpath=" + script_dir,
        os.path.join(script_dir, "main.py")
    ]
    
    try:
        subprocess.check_call(cmd, cwd=script_dir)
        
        print("\n" + "="*55)
        print("  BASARILI!")
        print("="*55)
        print("\nExecutable dosyasi olusturuldu:")
        print(f"  {os.path.join(script_dir, 'dist', 'OrmanKoruyuculari')}")
        print("\nCalistirmak icin:")
        print("  ./dist/OrmanKoruyuculari")
        print("\nDosyayi istedigin yere kopyalayabilirsin!")
        print("="*55 + "\n")
        
    except subprocess.CalledProcessError as e:
        print(f"\n[HATA] Build basarisiz: {e}")

if __name__ == "__main__":
    main()
