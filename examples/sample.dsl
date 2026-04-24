# ─────────────────────────────────────────────────────────────
#  sample.dsl  –  Example program in the custom DSL
#  DSL Compiler | Design Assessment 9.0
# ─────────────────────────────────────────────────────────────

# Declare and initialise variables
var a = 5
var b = 10
var c = 3

# Arithmetic expressions (operator precedence respected)
var sum   = a + b
var diff  = b - a
var prod  = a * c
var mixed = a + b * c

# Print results
print sum
print diff
print prod
print mixed
