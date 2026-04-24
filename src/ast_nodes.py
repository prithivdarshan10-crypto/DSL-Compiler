# ============================================================
#  ast_nodes.py  –  Abstract Syntax Tree Node Definitions
#  DSL Compiler | Design Assessment 9.0
# ============================================================

class ASTNode:
    """Base class for every node in the AST."""
    pass

# ── Expressions ─────────────────────────────────────────────

class NumberLiteral(ASTNode):
    """Integer literal  e.g.  42"""
    def __init__(self, value: int):
        self.value = value

    def __repr__(self):
        return f"NumberLiteral({self.value})"


class Identifier(ASTNode):
    """Variable reference  e.g.  x"""
    def __init__(self, name: str):
        self.name = name

    def __repr__(self):
        return f"Identifier({self.name})"


class BinaryOp(ASTNode):
    """Binary operation  e.g.  x + y * 2"""
    def __init__(self, operator: str, left: ASTNode, right: ASTNode):
        self.operator = operator
        self.left     = left
        self.right    = right

    def __repr__(self):
        return f"BinaryOp({self.operator}, {self.left}, {self.right})"


# ── Statements ───────────────────────────────────────────────

class VarDecl(ASTNode):
    """Variable declaration  e.g.  var x = 10"""
    def __init__(self, name: str, expr: ASTNode):
        self.name = name
        self.expr = expr

    def __repr__(self):
        return f"VarDecl({self.name}, {self.expr})"


class PrintStmt(ASTNode):
    """Print statement  e.g.  print x"""
    def __init__(self, expr: ASTNode):
        self.expr = expr

    def __repr__(self):
        return f"PrintStmt({self.expr})"


class AssignStmt(ASTNode):
    """Assignment  e.g.  x = x + 1"""
    def __init__(self, name: str, expr: ASTNode):
        self.name = name
        self.expr = expr

    def __repr__(self):
        return f"AssignStmt({self.name}, {self.expr})"


class Program(ASTNode):
    """Root node – list of top-level statements."""
    def __init__(self, statements: list):
        self.statements = statements

    def __repr__(self):
        return f"Program({self.statements})"
