# --- Virtual Machine (VM) ---
# Executes the stack-based bytecode instructions produced by CodeGen.
# Operates on two core data structures:
#   - stack: a temporary working area for intermediate values
#   - variables: a dictionary that persists named variable values

class VM:
    def __init__(self):
        self.stack = []
        self.variables = {}

    def run(self, instructions):
        for op, arg in instructions:
            if op == 'PUSH':
                self.stack.append(arg)
            elif op == 'LOAD':
                if arg not in self.variables:
                    raise NameError(f"Undefined variable: {arg}")
                self.stack.append(self.variables[arg])
            elif op == 'STORE':
                self.variables[arg] = self.stack.pop()
            elif op == 'ADD':
                b, a = self.stack.pop(), self.stack.pop()
                self.stack.append(a + b)
            elif op == 'SUB':
                b, a = self.stack.pop(), self.stack.pop()
            elif op == 'MUL':
                b, a = self.stack.pop(), self.stack.pop()
                self.stack.append(a * b)
            elif op == 'DIV':
                b, a = self.stack.pop(), self.stack.pop()
                self.stack.append(a / b)
        return self.stack, self.variables

if __name__ == "__main__":
    from lexer import tokenize
    from parser import Parser
    from codegen import CodeGen

    tokens = tokenize("3 + 4 * 2")
    ast = Parser(tokens).parse_program()
    instructions = CodeGen().generate(ast)

    # Run the bytecode on the VM and print the top of the stack as the result
    vm = VM()
    stack, variables = vm.run(instructions)

    print(f"Result: {stack[0]}")