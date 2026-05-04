# --- AST Node Definitions ---
# These classes represent the nodes of the Abstract Syntax Tree (AST).
# Each node type corresponds to a different construct in the language.
class Num:
    # Represents a numeric literal (e.g., 3, 4.5)
    def __init__(self, value): self.value = float(value)

class Var:
    # Represents a variable reference by name (e.g., x, my_var)
    def __init__(self, name): self.name = name

class Bin0p:
    # Represents a binary operation between two expressions (e.g., 3 + 4, x * 2)
    def __init__(self, left, op, right):
        self.left, self.op, self.right = left, op, right

class Assign:
    # Represents a variable assignment statement (e.g., x = 3 + 4)
    def __init__(self, name, expr):
        self.name, self.expr = name, expr

# --- Parser ---
# Converts a flat list of tokens (from the lexer) into a structured AST.
# Uses recursive descent parsing to respect operator precedence and grammar rules.
class Parser:
    def __init__(self, tokens):
        self.tokens = tokens # Full token list produced by the lexer
        self.pos = 0 # Current position/cursor in the token list

    def peek(self):
        # Returns the current token without consuming it
        return self.tokens[self.pos]

    def eat(self, expected_type):
        # Consumes the current token if it matches the expected type.
        # Raises SyntaxError if the token type doesn't match.
        tok_type, tok_val = self.tokens[self.pos]
        if tok_type != expected_type:
            raise SyntaxError(f"Expected {expected_type}, got {tok_type}")
        self.pos += 1
        return tok_val

    def parse_program(self):
        # Entry point: parses all statements until EOF.
        # Skips blank newlines between statements and returns a list of AST nodes.
        statements = []
        while self.peek()[0] != 'EOF':
            if self.peek()[0] == 'NEWLINE':
                self.eat('NEWLINE')
                continue
            statements.append(self.parse_statement())
        return statements

    def parse_statement(self):
        # Determines whether the current statement is an assignment (x = ...)
        # or a standalone expression, and delegates to the appropriate parser.
        if self.peek()[0] == 'IDENT' and self.tokens[self.pos+1][0] == 'ASSIGN':
            name = self.eat('IDENT') # Consume the variable name
            self.eat('ASSIGN')# Consume the '=' sign
            expr = self.parse_expr()# Parse the right-hand side expression
            return Assign(name, expr)
        return self.parse_expr() # Fallback: treat it as a plain expression

    def parse_expr(self):
        # Handles addition and subtraction (lowest precedence).
        # Builds a left-associative BinOp tree for chains like: 1 + 2 - 3
        node = self.parse_term()
        while self.peek()[0] in ('PLUS', 'MINUS'):
            op = self.eat(self.peek()[0])
            node = Bin0p(node, op, self.parse_term())
        return node

    def parse_term(self):
        # Handles multiplication and division (higher precedence than +/-).
        # Builds a left-associative BinOp tree for chains like: 4 * 2 / 3
        node = self.parse_factor()
        while self.peek()[0] in ('MUL', 'DIV'):
            op = self.eat(self.peek()[0])
            node = Bin0p(node, op, self.parse_factor())
        return node

    def parse_factor(self):
        tok_type, tok_val = self.peek()
        if tok_type == 'NUMBER':
            self.eat('NUMBER')
            return Num(tok_val)
        elif tok_type == 'IDENT':
            self.eat('IDENT')
            return Var(tok_val)
        elif tok_type == 'LPAREN':
            self.eat('LPAREN')
            node = self.parse_expr()
            self.eat('RPAREN')
            return node
        raise SyntaxError(f"Unexpected token: {tok_type}")

if __name__ == "__main__":
    from lexer import tokenize
    tokens = tokenize("3 + 4 * 2")
    parser = Parser(tokens)
    ast = parser.parse_program()
    print(f"Parsed successfully! Statements: {len(ast)}")
