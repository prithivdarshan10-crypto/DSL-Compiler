# DSL → LLVM IR Compiler
### Design Assessment 9.0 — End-to-End Custom Language Compiler

A complete compilation pipeline for a custom **Domain-Specific Language (DSL)** that compiles source code all the way down to **LLVM Intermediate Representation (IR)**, ready for native code generation via `llc`.

---

## Compilation Pipeline

```
Source (.dsl)
     │
     ▼
┌─────────────┐
│   Lexer     │  Tokenises source into structured tokens
└──────┬──────┘
       ▼
┌─────────────┐
│   Parser    │  Recursive descent → Abstract Syntax Tree (AST)
└──────┬──────┘
       ▼
┌─────────────────┐
│ Semantic Analyser│  Symbol table, type checks, undefined variable detection
└──────┬──────────┘
       ▼
┌─────────────┐
│  Code Gen   │  Emits LLVM IR targeting x86-64 via llc backend
└──────┬──────┘
       ▼
  output.ll  →  llc  →  output.s  →  clang  →  native binary
```

---

## DSL Syntax

```dsl
# Variable declaration
var x = 10
var y = 20

# Arithmetic (operator precedence respected)
var z = x + y * 2

# Print
print z
```

**Supported features:**
- Integer literals and variables
- Arithmetic operators: `+`, `-`, `*`, `/`
- Operator precedence and parentheses
- `var` declarations, reassignment, `print` statements
- Single-line comments (`#`)

---

## Project Structure

```
DSL-Compiler/
├── compiler.py            ← Main driver (runs full pipeline)
├── src/
│   ├── lexer.py           ← Lexical analyser / tokeniser
│   ├── parser.py          ← Recursive descent parser
│   ├── ast_nodes.py       ← AST node class definitions
│   ├── semantic.py        ← Semantic analyser & symbol table
│   └── codegen.py         ← LLVM IR emitter
├── examples/
│   └── sample.dsl         ← Example DSL program
└── output/
    └── output.ll          ← Generated LLVM IR (after compilation)
```

---

## How to Run

**Requirements:** Python 3.8+

```bash
# Clone the repository
git clone https://github.com/prithivdarshan10-crypto/DSL-Compiler.git
cd DSL-Compiler

# Compile a DSL source file
python compiler.py examples/sample.dsl
```

**To produce a native binary (requires LLVM):**
```bash
llc output/output.ll -o output/output.s
clang output/output.s -o output/program
./output/program
```

---

## Marking Criteria

| Criteria | Details |
|---|---|
| Compiler Functionality (DSL → LLVM IR via llc) | Full pipeline from `.dsl` to `.ll` |
| Technical Implementation (Lexer, Parser, AST, Semantics) | All four modules implemented |
| Code Quality & Design | Modular, well-commented, error-handled |
| Documentation & Repository Structure | README, examples, structured layout |

---

## Sample Output

```
[ Stage 1 ] Lexical Analysis …       → 68 tokens
[ Stage 2 ] Parsing → AST …          → 11 AST nodes
[ Stage 3 ] Semantic Analysis …      → Symbol table built, no errors
[ Stage 4 ] LLVM IR Generation …     → output/output.ll written
[ Compilation Successful ✓ ]
```
