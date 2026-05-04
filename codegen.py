# Import AST node types defined in the parser module
from parser import Num, Var, Bin0p, Assign

# --- Code Generator ---
# Traverses the AST and emits a list of stack-based bytecode instructions.
# The output mimics how simple virtual machines (e.g., CPython) execute code
# using a push/pop stack model instead of registers.

class CodeGen:
    def __init__(self):
        self.instructions = []# Ordered list of emitted (opcode, operand) tuples

    def generate(self, nodes):
        # Entry point: iterates over all top-level AST nodes (statements)
        # and emits bytecode for each one. Returns the full instruction list.
        for node in nodes:
            self.emit_node(node)
        return self.instructions

    def emit_node(self, node):
        # Recursively walks the AST and emits the correct instruction(s)
        # for each node type, in post-order (children before parent).
        if isinstance(node, Assign):
            self.emit_node(node.expr)
            self.instructions.append(('STORE', node.name))

        elif isinstance(node, Bin0p):
            # For assignment: evaluate the right-hand expression first (pushes result onto stack),
            # then store the top of the stack into the named variable.
            self.emit_node(node.left)
            self.emit_node(node.right)
            op_map = {'+': 'ADD', '-': 'SUB', '*': 'MUL', '/': 'DIV'}
            self.instructions.append((op_map[node.op], None))

        elif isinstance(node, Num):
            self.instructions.append(('PUSH', node.value))

        elif isinstance(node, Var):
            self.instructions.append(('LOAD', node.name))

if __name__ == "__main__":
    from lexer import tokenize
    from parser import Parser

    # Tokenize and parse the sample expression into an AST
    tokens = tokenize("3 + 4 * 2")
    ast = Parser(tokens).parse_program()
    # Run the code generator on the AST to produce bytecode instructions
    codegen = CodeGen()
    instructions = codegen.generate(ast)

    # Print each bytecode instruction in a readable format
    # Operand is omitted for instructions that don't use one (e.g., ADD, MUL)
    print("Bytecode instructions:")
    for instr in instructions:
        print(f" {instr[0]} {instr[1] if instr[1] is not None else ''}")