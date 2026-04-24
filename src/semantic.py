# ============================================================
#  semantic.py  –  Semantic Analyser & Symbol Table
#  DSL Compiler | Design Assessment 9.0
#
#  Checks:
#    1. Variable declared before use
#    2. No duplicate declarations
#    3. Division-by-zero literals
# ============================================================

from ast_nodes import (Program, VarDecl, AssignStmt, PrintStmt,
                        BinaryOp, Identifier, NumberLiteral)


class SemanticError(Exception):
    pass


class SymbolTable:
    def __init__(self):
        self._table: dict = {}

    def declare(self, name: str, var_type: str = "int"):
        if name in self._table:
            raise SemanticError(f"Variable '{name}' already declared.")
        self._table[name] = {"type": var_type}

    def assign(self, name: str):
        if name not in self._table:
            raise SemanticError(f"Variable '{name}' used before declaration.")

    def lookup(self, name: str) -> dict:
        if name not in self._table:
            raise SemanticError(f"Undefined variable '{name}'.")
        return self._table[name]

    def dump(self):
        print("\n── Symbol Table ──────────────────────────────────")
        print(f"  {'Name':<15} {'Type'}")
        print("  " + "-" * 22)
        for name, info in self._table.items():
            print(f"  {name:<15} {info['type']}")
        print("──────────────────────────────────────────────────\n")


class SemanticAnalyser:
    def __init__(self, ast: Program):
        self.ast          = ast
        self.symbol_table = SymbolTable()
        self.errors       = []

    def analyse(self) -> bool:
        for stmt in self.ast.statements:
            self._check_stmt(stmt)
        return len(self.errors) == 0

    # ── Statement checks ────────────────────────────────────

    def _check_stmt(self, stmt):
        if isinstance(stmt, VarDecl):
            self._check_expr(stmt.expr)
            try:
                self.symbol_table.declare(stmt.name)
            except SemanticError as e:
                self.errors.append(str(e))

        elif isinstance(stmt, AssignStmt):
            try:
                self.symbol_table.assign(stmt.name)
            except SemanticError as e:
                self.errors.append(str(e))
            self._check_expr(stmt.expr)

        elif isinstance(stmt, PrintStmt):
            self._check_expr(stmt.expr)

    # ── Expression checks ────────────────────────────────────

    def _check_expr(self, node):
        if isinstance(node, NumberLiteral):
            return

        elif isinstance(node, Identifier):
            try:
                self.symbol_table.lookup(node.name)
            except SemanticError as e:
                self.errors.append(str(e))

        elif isinstance(node, BinaryOp):
            self._check_expr(node.left)
            self._check_expr(node.right)
            if node.operator == "/" and isinstance(node.right, NumberLiteral):
                if node.right.value == 0:
                    self.errors.append("Division by zero detected.")

    # ── Report ───────────────────────────────────────────────

    def report(self):
        self.symbol_table.dump()
        if self.errors:
            print("Semantic Errors:")
            for err in self.errors:
                print(f"  [ERROR] {err}")
        else:
            print("  Semantic analysis passed – no errors found.\n")


# ── Standalone test ──────────────────────────────────────────
if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.dirname(__file__))
    from lexer   import Lexer
    from parser  import Parser

    src = """
var x = 10
var y = 20
var z = x + y * 2
print z
"""
    tokens   = Lexer(src).tokenize()
    ast      = Parser(tokens).parse()
    analyser = SemanticAnalyser(ast)
    analyser.analyse()
    analyser.report()
