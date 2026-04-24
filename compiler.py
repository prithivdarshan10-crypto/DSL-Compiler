#!/usr/bin/env python3
# ============================================================
#  compiler.py  –  Main Compiler Driver
#  DSL Compiler | Design Assessment 9.0
#
#  Pipeline:  Source → Lexer → Parser → Semantic → LLVM IR
#
#  Usage:
#      python compiler.py examples/sample.dsl
# ============================================================

import sys
import os

# Allow imports from src/
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from lexer    import Lexer,   LexerError
from parser   import Parser,  ParseError
from semantic import SemanticAnalyser, SemanticError
from codegen  import LLVMCodeGen, CodeGenError


BANNER = """
╔══════════════════════════════════════════════════════╗
║         DSL → LLVM IR Compiler  (Design 9.0)        ║
║   Pipeline: Lex → Parse → Semantic → IR Emission    ║
╚══════════════════════════════════════════════════════╝
"""


def compile_source(source: str, output_path: str = "output/output.ll",
                   verbose: bool = True) -> bool:
    if verbose:
        print(BANNER)

    # ── Stage 1 : Lexer ─────────────────────────────────────
    print("[ Stage 1 ] Lexical Analysis …")
    try:
        tokens = Lexer(source).tokenize()
    except LexerError as e:
        print(f"  [LEXER ERROR] {e}")
        return False

    if verbose:
        print(f"  Tokens generated : {len(tokens)}")
        for tok in tokens:
            print(f"    {tok}")

    # ── Stage 2 : Parser ─────────────────────────────────────
    print("\n[ Stage 2 ] Parsing → AST Construction …")
    try:
        ast = Parser(tokens).parse()
    except ParseError as e:
        print(f"  [PARSE ERROR] {e}")
        return False

    if verbose:
        print(f"  Statements parsed : {len(ast.statements)}")
        for stmt in ast.statements:
            print(f"    {stmt}")

    # ── Stage 3 : Semantic Analysis ──────────────────────────
    print("\n[ Stage 3 ] Semantic Analysis …")
    analyser = SemanticAnalyser(ast)
    ok       = analyser.analyse()
    analyser.report()
    if not ok:
        print("  [FAILED] Semantic errors found. Compilation aborted.")
        return False

    # ── Stage 4 : LLVM IR Emission ───────────────────────────
    print("[ Stage 4 ] LLVM IR Generation …")
    try:
        ir_code = LLVMCodeGen(ast, module_name="dslmodule").generate()
    except CodeGenError as e:
        print(f"  [CODEGEN ERROR] {e}")
        return False

    # ── Write output ─────────────────────────────────────────
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w") as f:
        f.write(ir_code)

    print(f"\n  LLVM IR written to → {output_path}")
    print("\n── Generated IR ──────────────────────────────────────")
    print(ir_code)
    print("──────────────────────────────────────────────────────")
    print("\n  To compile to native binary:")
    print(f"    llc {output_path} -o output/output.s")
    print("    clang output/output.s -o output/program")
    print("    ./output/program")
    print("\n[ Compilation Successful ✓ ]\n")
    return True


# ── CLI entry point ──────────────────────────────────────────
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python compiler.py <source.dsl>")
        sys.exit(1)

    src_path = sys.argv[1]
    if not os.path.exists(src_path):
        print(f"Error: File not found – {src_path}")
        sys.exit(1)

    with open(src_path) as f:
        source = f.read()

    success = compile_source(source, output_path="output/output.ll", verbose=True)
    sys.exit(0 if success else 1)
