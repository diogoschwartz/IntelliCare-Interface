# 📦 Construção de Executável - IntelliCare Interface

## 📋 Descrição

Este diretório contém scripts para gerar arquivos executáveis da aplicação IntelliCare Interface com todas as imagens e recursos incluídos.

## 🚀 Opções de Build

### 1. **Pacote Executável (Recomendado)**
```bash
python build_package.py
```

**Saída:**
- `dist/IntelliCare.zip` - Arquivo compactado com o programa
- `dist/IntelliCare` - Script executável para Linux/Mac
- `dist/IntelliCare.bat` - Script executável para Windows

**Como usar:**
- **Linux/Mac:** `./dist/IntelliCare`
- **Windows:** Double-click em `dist/IntelliCare.bat`

**Vantagens:**
✅ Funciona em qualquer Python 3.6+
✅ Tamanho compacto (~2.3 MB)
✅ Multiplataforma
✅ Inclui todas as imagens e assets
✅ Sem dependências externas

---

### 2. **Executável Tradicional (PyInstaller)**
```bash
python build_traditional.py
```

**Saída:**
- `dist/IntelliCare/` - Pasta com o executável e dependências

**Como usar:**
- **Linux/Mac:** `./dist/IntelliCare/IntelliCare`
- **Windows:** `dist/IntelliCare/IntelliCare.exe`

**Vantagens:**
✅ Execução mais direta
✅ Sem necessidade de descompactação
⚠️ Requer Python com suporte a shared library (nem sempre disponível)

---

## 📦 O que está incluído

✅ Código principal do programa (`main.py`)
✅ Lógica de triagem (`triage_logic.py`)
✅ Interface gráfica (`ui/`)
✅ Todas as imagens e ícones (`assets/images/`)
✅ Estilos QSS (`assets/styles.qss`)
✅ Dependências Python (PyQt6, matplotlib)

## 🔧 Requisitos

- Python 3.6 ou superior
- PyQt6
- matplotlib
- (Para pacote ZIP) Qualquer versão de Python

## 💾 Distribuição

O executável `IntelliCare` (ou `.bat` no Windows) pode ser distribuído junto com `IntelliCare.zip` para criar uma aplicação portável e independente.

Para um único arquivo executável, veja a opção **PyInstaller** acima.

## ❓ Troubleshooting

### "Erro de biblioteca compartilhada"
Se receber erro sobre Python sem shared library:
- Use o **Pacote Executável** em vez do PyInstaller
- Ou reinstale Python com `--enable-shared`

### "Módulo não encontrado"
- Certifique-se que todas as dependências estão em `requirements.txt`
- Execute: `pip install -r requirements.txt`

### Arquivo ZIP corrompido
- Delete `dist/IntelliCare.zip` e execute `python build_package.py` novamente

---

**Desenvolvido com PyQt6 e Python 3** 🐍
