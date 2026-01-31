#!/usr/bin/env python3
"""
Script para gerar um executável tradicional do IntelliCare Interface.
Cria uma pasta self-contained com o programa e todos os recursos.
"""

import os
import subprocess
import sys
import shutil
from pathlib import Path

def build_traditional_executable():
    # Diretório do projeto
    project_dir = Path(__file__).parent
    
    # Pastas que precisam ser incluídas
    assets_dir = project_dir / "assets"
    ui_dir = project_dir / "ui"
    
    print("🔨 Construindo executável tradicional...")
    print(f"📁 Diretório do projeto: {project_dir}")
    
    # Limpar builds anteriores
    if (project_dir / "build").exists():
        shutil.rmtree(project_dir / "build")
    
    # Comando PyInstaller (modo onedir sem exigir shared library)
    cmd = [
        sys.executable,
        "-m", "PyInstaller",
        "--onedir",
        "--windowed",
        "--add-data", f"{assets_dir}{os.pathsep}assets",
        "--add-data", f"{ui_dir}{os.pathsep}ui",
        "--name", "IntelliCare",
        "--distpath", str(project_dir / "dist"),
        "--workpath", str(project_dir / "build"),
        "--specpath", str(project_dir),
        "--noconfirm",
        str(project_dir / "main.py")
    ]
    
    print(f"🚀 Tentando compilação com PyInstaller (modo compatível)...\n")
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=False)
        
        exe_dir = project_dir / "dist" / "IntelliCare"
        if exe_dir.exists():
            print("\n✅ Executável gerado com sucesso!")
            print(f"📦 Localização: {exe_dir}")
            print(f"🚀 Para executar: {exe_dir / 'IntelliCare'}")
            
            # Calcular tamanho total
            total_size = sum(f.stat().st_size for f in exe_dir.rglob('*') if f.is_file())
            print(f"📊 Tamanho total: {total_size / (1024*1024):.2f} MB")
            return True
        else:
            print("⚠️  Executável gerado mas não encontrado no local esperado")
            return False
            
    except subprocess.CalledProcessError as e:
        print(f"\n⚠️  PyInstaller falhou: {e}")
        print("\n💡 Use o pacote ZIP em vez disso:")
        print(f"   dist/IntelliCare.zip + IntelliCare (script executável)")
        return False

if __name__ == "__main__":
    # Tentar instalar PyInstaller se não estiver disponível
    try:
        import PyInstaller
    except ImportError:
        print("Instalando PyInstaller...")
        subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller", "-q"], check=True)
    
    success = build_traditional_executable()
    sys.exit(0 if success else 1)
