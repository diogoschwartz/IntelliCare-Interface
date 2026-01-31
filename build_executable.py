#!/usr/bin/env python3
"""
Script para gerar um executável do IntelliCare Interface usando PyInstaller.
Inclui automaticamente imagens e assets.
"""

import os
import subprocess
import sys
from pathlib import Path

def build_executable():
    # Diretório do projeto
    project_dir = Path(__file__).parent
    
    # Pastas que precisam ser incluídas
    assets_dir = project_dir / "assets"
    ui_dir = project_dir / "ui"
    
    print("🔨 Iniciando build do executável...")
    print(f"📁 Diretório do projeto: {project_dir}")
    
    # Comando PyInstaller
    cmd = [
        "pyinstaller",
        "--onedir",  # Gera em diretório (mais compatível)
        "--windowed",  # Modo janela (sem console)
        "--add-data", f"{assets_dir}{os.pathsep}assets",  # Inclui assets
        "--add-data", f"{ui_dir}{os.pathsep}ui",  # Inclui ui
        "--name", "IntelliCare",
        "--distpath", "dist",
        "--workpath", "build",
        "--specpath", ".",
        str(project_dir / "main.py")
    ]
    
    # Remove strings vazias do comando
    cmd = [arg for arg in cmd if arg]
    
    print(f"🚀 Executando: {' '.join(cmd)}\n")
    
    try:
        result = subprocess.run(cmd, check=True)
        print("\n✅ Executável gerado com sucesso!")
        print(f"📦 Localização: {project_dir / 'dist' / 'IntelliCare'}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Erro ao gerar executável: {e}")
        return False
    except FileNotFoundError:
        print("\n⚠️  PyInstaller não encontrado.")
        print("Instalando PyInstaller...")
        subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller"], check=True)
        return build_executable()

if __name__ == "__main__":
    success = build_executable()
    sys.exit(0 if success else 1)
