from unittest.loader import VALID_MODULE_NAME

# Import each stage of the language pipeline
from lexer import tokenize# Stage 1: converts raw source code into token
from parser import Parser# Stage 2: converts tokens into an AST
from codegen import CodeGen # Stage 3: converts the AST into bytecode instructions
from vm import VM # Stage 4: executes the bytecode instructions


def compile_and_run(source_code):
    print(f"\n>>> Source: {source_code}")

    tokens = tokenize(source_code)

    ast = Parser(tokens).parse_program()

    instructions = CodeGen().generate(ast)
    print("Bytecode:")
    for instr in instructions:
        print(f" {instr[0]} {instr[1] if instr[1] is not None else ''}")

    vm = VM()
    stack, variables = vm.run(instructions)

    if variables:
        print("Variables:", variables)
    else:
        print(f"Result: {stack[0]}")

if __name__ == "__main__":
    compile_and_run("3 + 4 * 2")