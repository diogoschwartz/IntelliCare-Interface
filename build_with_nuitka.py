#!/usr/bin/env python3
"""
Script para gerar um executável do IntelliCare Interface usando Nuitka.
Inclui automaticamente imagens e assets.
"""

import os
import subprocess
import sys
import shutil
from pathlib import Path

def build_executable():
    # Diretório do projeto
    project_dir = Path(__file__).parent
    
    # Pastas que precisam ser incluídas
    assets_dir = project_dir / "assets"
    ui_dir = project_dir / "ui"
    
    print("🔨 Iniciando build do executável com Nuitka...")
    print(f"📁 Diretório do projeto: {project_dir}")
    
    # Comando Nuitka
    cmd = [
        sys.executable,
        "-m", "nuitka",
        "--onefile",
        "--follow-imports",
        "--include-data-dir=" + str(assets_dir) + "=assets",
        "--include-data-dir=" + str(ui_dir) + "=ui",
        "--output-dir=" + str(project_dir / "dist"),
        "--remove-output",
        str(project_dir / "main.py")
    ]
    
    print(f"🚀 Executando compilação...\n")
    
    try:
        result = subprocess.run(cmd, check=True)
        
        # Encontrar o executável gerado
        exe_path = project_dir / "dist" / "main.bin" if sys.platform != "win32" else project_dir / "dist" / "main.exe"
        if not exe_path.exists():
            exe_path = list((project_dir / "dist").glob("main*"))[0]
        
        # Renomear para IntelliCare
        final_name = "IntelliCare" if sys.platform != "win32" else "IntelliCare.exe"
        final_path = project_dir / "dist" / final_name
        
        if exe_path.exists():
            exe_path.rename(final_path)
        
        print("\n✅ Executável gerado com sucesso!")
        print(f"📦 Localização: {final_path}")
        print(f"📊 Tamanho: {final_path.stat().st_size / (1024*1024):.2f} MB")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Erro ao gerar executável: {e}")
        return False

if __name__ == "__main__":
    success = build_executable()
    sys.exit(0 if success else 1)
