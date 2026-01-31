#!/usr/bin/env python3
"""
IntelliCare Interface - Launcher Executável
Descompacta e executa a aplicação com todos os recursos incluídos.
"""

import zipfile
import sys
import os
import tempfile
import subprocess
from pathlib import Path

def main():
    # Obter o diretório do script e do arquivo ZIP
    script_dir = Path(__file__).parent.absolute()
    zip_path = script_dir / "IntelliCare.zip"
    
    if not zip_path.exists():
        # Tentar em subdiretor dist
        zip_path = script_dir / "dist" / "IntelliCare.zip"
    
    if not zip_path.exists():
        print(f"❌ Erro: Arquivo IntelliCare.zip não encontrado")
        print(f"   Procurado em: {script_dir / 'IntelliCare.zip'}")
        print(f"   Ou em: {script_dir / 'dist' / 'IntelliCare.zip'}")
        sys.exit(1)
    
    print(f"🚀 Iniciando IntelliCare Interface...")
    print(f"📦 Carregando recursos de: {zip_path.name}")
    
    try:
        # Criar diretório temporário
        with tempfile.TemporaryDirectory() as tmpdir:
            # Extrair o ZIP
            print(f"📂 Descompactando arquivos...")
            with zipfile.ZipFile(zip_path, 'r') as zipf:
                zipf.extractall(tmpdir)
            
            # Adicionar diretório temporário ao path
            sys.path.insert(0, tmpdir)
            os.chdir(tmpdir)
            
            # Importar e executar main
            print(f"✨ Carregando aplicação...")
            import main
            main.main()
            
    except Exception as e:
        print(f"❌ Erro ao executar aplicação: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
