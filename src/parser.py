# ============================================================
#  parser.py  –  Recursive Descent Parser
#  DSL Compiler | Design Assessment 9.0
#
#  Grammar (simplified):
#    program    → statement* EOF
#    statement  → var_decl | assign | print_stmt | NEWLINE
#    var_decl   → 'var' IDENT '=' expr
#    assign     → IDENT '=' expr
#    print_stmt → 'print' expr
#    expr       → term (('+' | '-') term)*
#    term       → factor (('*' | '/') factor)*
#    factor     → NUMBER | IDENT | '(' expr ')'
# ============================================================

from lexer      import (Lexer, Token,
                         TT_VAR, TT_PRINT, TT_ASSIGN,
                         TT_IDENT, TT_NUMBER,
                         TT_PLUS, TT_MINUS, TT_STAR, TT_SLASH,
                         TT_LPAREN, TT_RPAREN,
                         TT_NEWLINE, TT_EOF)
from ast_nodes  import (Program, VarDecl, AssignStmt, PrintStmt,
                         BinaryOp, Identifier, NumberLiteral)


class ParseError(Exception):
    pass


class Parser:
    def __init__(self, tokens: list):
        self.tokens = tokens
        self.pos    = 0

    # ── Helpers ─────────────────────────────────────────────

    def current(self) -> Token:
        return self.tokens[self.pos]

    def peek(self, offset: int = 1) -> Token:
        idx = self.pos + offset
        return self.tokens[idx] if idx < len(self.tokens) else self.tokens[-1]

    def consume(self, expected_type: str = None) -> Token:
        tok = self.current()
        if expected_type and tok.type != expected_type:
            raise ParseError(
                f"Line {tok.line}: Expected {expected_type}, got {tok.type} ({tok.value!r})"
            )
        self.pos += 1
        return tok

    def skip_newlines(self):
        while self.current().type == TT_NEWLINE:
            self.consume()

    # ── Entry point ─────────────────────────────────────────

    def parse(self) -> Program:
        stmts = []
        self.skip_newlines()
        while self.current().type != TT_EOF:
            stmt = self.statement()
            if stmt is not None:
                stmts.append(stmt)
            self.skip_newlines()
        return Program(stmts)

    # ── Statements ──────────────────────────────────────────

    def statement(self):
        tok = self.current()
        if tok.type == TT_VAR:
            return self.var_decl()
        elif tok.type == TT_PRINT:
            return self.print_stmt()
        elif tok.type == TT_IDENT and self.peek().type == TT_ASSIGN:
            return self.assign_stmt()
        elif tok.type == TT_NEWLINE:
            self.consume()
            return None
        else:
            raise ParseError(f"Line {tok.line}: Unexpected token {tok.type} ({tok.value!r})")

    def var_decl(self) -> VarDecl:
        self.consume(TT_VAR)
        name = self.consume(TT_IDENT).value
        self.consume(TT_ASSIGN)
        expr = self.expr()
        return VarDecl(name, expr)

    def assign_stmt(self) -> AssignStmt:
        name = self.consume(TT_IDENT).value
        self.consume(TT_ASSIGN)
        expr = self.expr()
        return AssignStmt(name, expr)

    def print_stmt(self) -> PrintStmt:
        self.consume(TT_PRINT)
        expr = self.expr()
        return PrintStmt(expr)

    # ── Expressions (precedence climbing) ───────────────────

    def expr(self):
        node = self.term()
        while self.current().type in (TT_PLUS, TT_MINUS):
            op   = self.consume().value
            node = BinaryOp(op, node, self.term())
        return node

    def term(self):
        node = self.factor()
        while self.current().type in (TT_STAR, TT_SLASH):
            op   = self.consume().value
            node = BinaryOp(op, node, self.factor())
        return node

    def factor(self):
        tok = self.current()
        if tok.type == TT_NUMBER:
            self.consume()
            return NumberLiteral(tok.value)
        elif tok.type == TT_IDENT:
            self.consume()
            return Identifier(tok.value)
        elif tok.type == TT_LPAREN:
            self.consume(TT_LPAREN)
            node = self.expr()
            self.consume(TT_RPAREN)
            return node
        else:
            raise ParseError(f"Line {tok.line}: Unexpected token in expression: {tok.type}")


# ── Standalone test ──────────────────────────────────────────
if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.dirname(__file__))
    src = """
var x = 10
var y = 20
var z = x + y * 2
print z
"""
    tokens = Lexer(src).tokenize()
    ast    = Parser(tokens).parse()
    print("AST:")
    for stmt in ast.statements:
        print(" ", stmt)
