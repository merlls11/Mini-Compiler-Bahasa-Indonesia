import sys
from lexer    import Lexer
from parser   import Parser
from semantic import SemanticAnalyzer
from codegen  import CodeGenerator

def compile_indonesia(source):
    print("=" * 45)
    print("   COMPILER BAHASA INDONESIA")
    print("=" * 45)

    # Step 1: Lexer
    print("\n[1] Tokenisasi (Lexer)...")
    lexer  = Lexer(source)
    tokens = lexer.tokenize()
    for tok in tokens:
        if tok.type != 'EOF':
            print(f'    {tok}')

    # Step 2: Parser → AST
    print("\n[2] Parsing ke AST...")
    parser = Parser(tokens)
    ast    = parser.parse()
    print("    AST berhasil dibuat ✓")

    # Step 3: Semantic Analysis
    print("\n[3] Analisis Semantik...")
    semantic = SemanticAnalyzer()
    semantic.analyze(ast)
    print("    Analisis selesai ✓")

    # Step 4: Code Generation
    print("\n[4] Generasi Kode Python...")
    codegen = CodeGenerator()
    py_code = codegen.generate(ast)
    print("    Kode berhasil digenerate ✓")

    print("\n" + "=" * 45)
    print("   HASIL KODE PYTHON:")
    print("=" * 45)
    print(py_code)

    print("\n" + "=" * 45)
    print("   OUTPUT PROGRAM:")
    print("=" * 45)
    exec(py_code, {})

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Cara pakai: python main.py <file.id>")
        sys.exit(1)

    with open(sys.argv[1], 'r') as f:
        source = f.read()

    try:
        compile_indonesia(source)
    except (SyntaxError, NameError) as e:
        print(f'\n❌ Error: {e}')
        sys.exit(1)