# ============================================================
#  lexer.py  –  Lexical Analyser (Tokeniser)
#  DSL Compiler | Design Assessment 9.0
#
#  Supported tokens:
#    VAR, PRINT, ASSIGN (=), IDENT, NUMBER,
#    PLUS, MINUS, STAR, SLASH,
#    LPAREN, RPAREN, NEWLINE, EOF
# ============================================================

import re

# ── Token types ──────────────────────────────────────────────
TT_VAR     = "VAR"
TT_PRINT   = "PRINT"
TT_ASSIGN  = "ASSIGN"
TT_IDENT   = "IDENT"
TT_NUMBER  = "NUMBER"
TT_PLUS    = "PLUS"
TT_MINUS   = "MINUS"
TT_STAR    = "STAR"
TT_SLASH   = "SLASH"
TT_LPAREN  = "LPAREN"
TT_RPAREN  = "RPAREN"
TT_NEWLINE = "NEWLINE"
TT_EOF     = "EOF"

KEYWORDS = {"var": TT_VAR, "print": TT_PRINT}

TOKEN_SPEC = [
    ("NUMBER",  r"\d+"),
    ("IDENT",   r"[A-Za-z_][A-Za-z0-9_]*"),
    ("ASSIGN",  r"="),
    ("PLUS",    r"\+"),
    ("MINUS",   r"-"),
    ("STAR",    r"\*"),
    ("SLASH",   r"/"),
    ("LPAREN",  r"\("),
    ("RPAREN",  r"\)"),
    ("NEWLINE", r"\n"),
    ("SKIP",    r"[ \t]+"),
    ("COMMENT", r"#[^\n]*"),
    ("MISMATCH",r"."),
]

MASTER_RE = re.compile("|".join(f"(?P<{name}>{pattern})"
                                for name, pattern in TOKEN_SPEC))


class Token:
    def __init__(self, type_: str, value, line: int):
        self.type  = type_
        self.value = value
        self.line  = line

    def __repr__(self):
        return f"Token({self.type}, {self.value!r}, line={self.line})"


class LexerError(Exception):
    pass


class Lexer:
    def __init__(self, source: str):
        self.source = source

    def tokenize(self) -> list:
        tokens = []
        line   = 1
        for mo in MASTER_RE.finditer(self.source):
            kind  = mo.lastgroup
            value = mo.group()

            if kind == "SKIP" or kind == "COMMENT":
                continue
            elif kind == "NEWLINE":
                tokens.append(Token(TT_NEWLINE, "\\n", line))
                line += 1
            elif kind == "NUMBER":
                tokens.append(Token(TT_NUMBER, int(value), line))
            elif kind == "IDENT":
                tt = KEYWORDS.get(value, TT_IDENT)
                tokens.append(Token(tt, value, line))
            elif kind == "MISMATCH":
                raise LexerError(f"Unexpected character {value!r} at line {line}")
            else:
                tokens.append(Token(kind, value, line))

        tokens.append(Token(TT_EOF, None, line))
        return tokens


# ── Standalone test ──────────────────────────────────────────
if __name__ == "__main__":
    src = """
var x = 10
var y = 20
var z = x + y * 2
print z
"""
    lexer  = Lexer(src)
    tokens = lexer.tokenize()
    print(f"{'Token Type':<12}  {'Value'}")
    print("-" * 30)
    for tok in tokens:
        print(f"{tok.type:<12}  {tok.value}")
