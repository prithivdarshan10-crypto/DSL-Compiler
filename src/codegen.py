# ============================================================
#  codegen.py  –  LLVM IR Code Generator
#  DSL Compiler | Design Assessment 9.0
#
#  Emits valid LLVM IR (.ll) that can be compiled with:
#      llc output.ll -o output.s
#      clang output.s -o program
# ============================================================

from ast_nodes import (Program, VarDecl, AssignStmt, PrintStmt,
                        BinaryOp, Identifier, NumberLiteral)


class CodeGenError(Exception):
    pass


class LLVMCodeGen:
    def __init__(self, ast: Program, module_name: str = "dslmodule"):
        self.ast         = ast
        self.module_name = module_name
        self._lines      = []          # IR lines
        self._reg        = 0           # virtual register counter
        self._vars       = {}          # name → alloca register (%var_x)

    # ── Register / label helpers ─────────────────────────────

    def _new_reg(self) -> str:
        self._reg += 1
        return f"%t{self._reg}"

    def _emit(self, line: str):
        self._lines.append(line)

    # ── Module preamble ──────────────────────────────────────

    def _emit_preamble(self):
        self._emit(f'; ModuleID = \'{self.module_name}\'')
        self._emit('source_filename = "dsl_source.dsl"')
        self._emit('target triple = "x86_64-pc-linux-gnu"')
        self._emit('')
        self._emit('@fmt = private unnamed_addr constant [4 x i8] c"%d\\0A\\00", align 1')
        self._emit('')
        self._emit('declare i32 @printf(i8* nocapture, ...) #1')
        self._emit('')

    # ── Entry / exit ─────────────────────────────────────────

    def _emit_main_open(self):
        self._emit('define i32 @main() #0 {')
        self._emit('entry:')

    def _emit_main_close(self):
        self._emit('  ret i32 0')
        self._emit('}')
        self._emit('')
        self._emit('attributes #0 = { noinline nounwind optnone }')
        self._emit('attributes #1 = { nounwind }')

    # ── Statement codegen ────────────────────────────────────

    def _gen_stmt(self, stmt):
        if isinstance(stmt, VarDecl):
            ptr = f"%var_{stmt.name}"
            self._emit(f'  {ptr} = alloca i32, align 4')
            val_reg = self._gen_expr(stmt.expr)
            self._emit(f'  store i32 {val_reg}, i32* {ptr}, align 4')
            self._vars[stmt.name] = ptr

        elif isinstance(stmt, AssignStmt):
            if stmt.name not in self._vars:
                raise CodeGenError(f"Undeclared variable '{stmt.name}'")
            val_reg = self._gen_expr(stmt.expr)
            ptr     = self._vars[stmt.name]
            self._emit(f'  store i32 {val_reg}, i32* {ptr}, align 4')

        elif isinstance(stmt, PrintStmt):
            val_reg  = self._gen_expr(stmt.expr)
            fmt_ptr  = self._new_reg()
            self._emit(f'  {fmt_ptr} = getelementptr inbounds [4 x i8], [4 x i8]* @fmt, i32 0, i32 0')
            self._emit(f'  call i32 (i8*, ...) @printf(i8* {fmt_ptr}, i32 {val_reg})')

    # ── Expression codegen ───────────────────────────────────

    def _gen_expr(self, node) -> str:
        if isinstance(node, NumberLiteral):
            return str(node.value)

        elif isinstance(node, Identifier):
            if node.name not in self._vars:
                raise CodeGenError(f"Undeclared variable '{node.name}'")
            ptr = self._vars[node.name]
            reg = self._new_reg()
            self._emit(f'  {reg} = load i32, i32* {ptr}, align 4')
            return reg

        elif isinstance(node, BinaryOp):
            left  = self._gen_expr(node.left)
            right = self._gen_expr(node.right)
            reg   = self._new_reg()
            op_map = {"+": "add", "-": "sub", "*": "mul", "/": "sdiv"}
            llvm_op = op_map.get(node.operator)
            if not llvm_op:
                raise CodeGenError(f"Unknown operator '{node.operator}'")
            self._emit(f'  {reg} = {llvm_op} i32 {left}, {right}')
            return reg

        raise CodeGenError(f"Unknown AST node: {type(node)}")

    # ── Public API ───────────────────────────────────────────

    def generate(self) -> str:
        self._emit_preamble()
        self._emit_main_open()
        for stmt in self.ast.statements:
            self._gen_stmt(stmt)
        self._emit_main_close()
        return "\n".join(self._lines)


# ── Standalone test ──────────────────────────────────────────
if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.dirname(__file__))
    from lexer   import Lexer
    from parser  import Parser
    from semantic import SemanticAnalyser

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
    ir = LLVMCodeGen(ast).generate()
    print(ir)
