#!/usr/bin/env python3
"""
Script para criar um pacote executável do IntelliCare Interface.
Cria um arquivo ZIP com o programa Python e todos os seus arquivos necessários.
"""

import os
import subprocess
import sys
import zipfile
import shutil
from pathlib import Path

def create_executable_package():
    # Diretório do projeto
    project_dir = Path(__file__).parent
    
    print("🔨 Criando pacote executável...")
    print(f"📁 Diretório do projeto: {project_dir}")
    
    # Criar diretório de saída
    dist_dir = project_dir / "dist"
    dist_dir.mkdir(exist_ok=True)
    
    # Criar o arquivo ZIP
    zip_path = dist_dir / "IntelliCare.zip"
    
    print(f"📦 Criando arquivo: {zip_path.name}")
    
    try:
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            # Adicionar arquivo principal
            zipf.write(project_dir / "main.py", "main.py")
            
            # Adicionar módulos
            zipf.write(project_dir / "triage_logic.py", "triage_logic.py")
            
            # Adicionar diretório ui
            for ui_file in (project_dir / "ui").glob("*.py"):
                zipf.write(ui_file, f"ui/{ui_file.name}")
            
            # Adicionar assets (imagens e estilos)
            for asset_file in (project_dir / "assets").rglob("*"):
                if asset_file.is_file():
                    rel_path = asset_file.relative_to(project_dir)
                    zipf.write(asset_file, rel_path)
            
            # Adicionar requirements
            zipf.write(project_dir / "requirements.txt", "requirements.txt")
        
        print(f"✅ Arquivo ZIP criado: {zip_path}")
        print(f"📊 Tamanho: {zip_path.stat().st_size / (1024*1024):.2f} MB")
        
        # Criar script executável launcher
        launcher_path = dist_dir / "IntelliCare"
        launcher_content = f"""#!/usr/bin/env python3
import zipfile
import sys
import os
import tempfile
import subprocess
from pathlib import Path

# Caminho do arquivo ZIP
zip_path = Path(__file__).with_suffix('.zip')

# Extrair para diretório temporário
with tempfile.TemporaryDirectory() as tmpdir:
    with zipfile.ZipFile(zip_path, 'r') as zipf:
        zipf.extractall(tmpdir)
    
    # Executar main.py
    sys.path.insert(0, tmpdir)
    os.chdir(tmpdir)
    
    # Importar e executar
    import main
    main.main()
"""
        
        with open(launcher_path, 'w') as f:
            f.write(launcher_content)
        
        launcher_path.chmod(0o755)
        print(f"✅ Script executável criado: IntelliCare")
        
        # Criar arquivo batch para Windows
        bat_path = dist_dir / "IntelliCare.bat"
        bat_content = f"""@echo off
cd /d "%~dp0"
python -m zipfile -e IntelliCare.zip "%TEMP%\\IntelliCare" && cd "%TEMP%\\IntelliCare" && python main.py
"""
        with open(bat_path, 'w') as f:
            f.write(bat_content)
        
        print(f"✅ Script Windows criado: IntelliCare.bat")
        print(f"\n📋 Como usar:")
        print(f"   Linux/Mac: ./IntelliCare")
        print(f"   Windows: Double-click IntelliCare.bat")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Erro ao criar pacote: {e}")
        return False

if __name__ == "__main__":
    success = create_executable_package()
    sys.exit(0 if success else 1)
