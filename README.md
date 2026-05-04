# Simple Compiler

![Python](https://img.shields.io/badge/Python-3.12-blue) ![Type](https://img.shields.io/badge/Type-Bytecode%20VM-green) ![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

## Overview

A Python-subset compiler and virtual machine built from scratch. Source code is tokenized, parsed into an AST, compiled to bytecode, and executed by a custom stack-based VM — all implemented manually in Python.

---

## Pipeline

```
Stage 1 · Lexer     (lexer.py)
  tokenize(source_code) → token list

Stage 2 · Parser    (parser.py)
  Parser(tokens).parse_program() → AST

Stage 3 · Code Gen  (codegen.py)
  CodeGen().generate(ast) → bytecode instructions

Stage 4 · VM        (vm.py)
  VM().run(instructions) → stack, variables
```

---

## Project Structure

```
Simple_compiler/
├── main.py       # entry point — compile_and_run()
├── lexer.py      # tokenizer
├── parser.py     # grammar parser → AST
├── codegen.py    # bytecode code generator
└── vm.py         # stack-based virtual machine
```

---

## Usage

```bash
python main.py
```

The `compile_and_run(source_code)` function in `main.py` takes a source string, runs all four stages, and prints the bytecode followed by the final variable state.

---

## Sample Output

```
>>> Source: x = 5 + 3

Bytecode:
  LOAD_CONST 5
  LOAD_CONST 3
  BINARY_ADD
  STORE_NAME x

Variables: {'x': 8}
```

---

*Built with Python 3.12 · michellemutheu · University Project*
