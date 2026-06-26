import sys
import os
import subprocess
from src.lexer import Lexer
from src.parser import Parser
from src.semantic import SemanticAnalyzer
from src.optimizer import Optimizer
from src.codegen import CodeGen

def compile_code(source_code):
    try:
        # 1. Lexical Analysis
        lexer = Lexer(source_code)
        tokens = lexer.tokenize()
        
        # 2. Syntax Analysis (AST Builder)
        parser = Parser(tokens)
        ast = parser.parse()
        
        # 3. Semantic Analysis
        semantic = SemanticAnalyzer()
        semantic.analyze(ast)
        
        # 4. Code Optimization
        optimizer = Optimizer()
        optimized_ast = optimizer.optimize(ast)
        
        # 5. Code Generation
        codegen = CodeGen()
        python_code = codegen.generate(optimized_ast)
        
        return python_code
        
    except Exception as e:
        print(f"[ERROR KOMPILASI] {str(e)}")
        sys.exit(1)

def run_file(filepath):
    if not os.path.exists(filepath):
        print(f"[ERROR] File '{filepath}' teu aya (tidak ditemukan)!")
        sys.exit(1)
        
    with open(filepath, 'r', encoding='utf-8') as f:
        source_code = f.read()
    
    python_code = compile_code(source_code)
    
    # Eksekusi langsung kode python hasil kompilasi
    print(f"--- Menjalankan Program {filepath} ---")
    exec(python_code, {})

def build_executable(filepath, exe_name=None):
    if not os.path.exists(filepath):
        print(f"[ERROR] File '{filepath}' teu aya!")
        sys.exit(1)
        
    with open(filepath, 'r', encoding='utf-8') as f:
        source_code = f.read()
        
    python_code = compile_code(source_code)
    
    # Membuat file intermediate Python untuk dikompilasi
    temp_py = filepath.replace(".sunda", "_compiled.py")
    with open(temp_py, 'w', encoding='utf-8') as f:
        f.write(python_code)
        
    print(f"--- Mulai mem-build {filepath} menjadi aplikasi (.exe) ---")
    
    # Menjalankan PyInstaller untuk memaketkan executable
    try:
        cmd = [sys.executable, "-m", "PyInstaller", "--onefile"]
        if exe_name:
            cmd.extend(["--name", exe_name])
        cmd.append(temp_py)
        
        subprocess.run(cmd, check=True)
        print("\n--- BERHASIL! ---")
        print(f"Aplikasi Installer-mu sudah siap di dalam folder 'dist'")
    except FileNotFoundError:
        print("[ERROR] PyInstaller teu aya. Tolong install dulu: 'pip install pyinstaller'")
    except Exception as e:
        print(f"[ERROR] Gagal mem-build: {e}")
    finally:
        # Cleanup file intermediate
        if os.path.exists(temp_py):
            os.remove(temp_py)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Cara Penggunaan:")
        print("1. Jalan langsung : python sunda.py jalan <namafile.sunda>")
        print("2. Buat .exe      : python sunda.py rilis <namafile.sunda> [NamaAplikasi]")
        sys.exit(1)
        
    command = sys.argv[1]
    filepath = sys.argv[2]
    
    if command == "jalan":
        run_file(filepath)
    elif command == "rilis":
        exe_name = sys.argv[3] if len(sys.argv) > 3 else None
        build_executable(filepath, exe_name)
    else:
        print(f"Perintah '{command}' teu dikenal. Gunakan 'jalan' atau 'rilis'.")
