import re

#List of token types with their corresponding compiled regex patterns.
#Each tuple contains a token name and a pattern to match it in source code.
TOKEN_TYPES = [
    ('NUMBER', re.compile(r'\d+(\.\d+)?')),#Matches integers and floating point
    ('IDENT', re.compile(r'[a-zA-Z_]\w*')),#Matches variable/function names(identifiers)
    ('ASSIGN', re.compile(r'=')),# Matches the assignment operator '='
    ('PLUS', re.compile(r'\+')), # Matches the addition operator '+'
    ('MINUS', re.compile(r'-')),# Matches the subtraction operator '-'
    ('MUL', re.compile(r'\*')),# Matches the multiplication operator '*'
    ('DIV', re.compile(r'/')), # Matches the division operator '/'
    ('LPAREN', re.compile(r'\(')),# Matches the left parenthesis '('
    ('RPAREN', re.compile(r'\)')), # Matches the right parenthesis ')'
    ('NEWLINE', re.compile(r'\n')),# Matches newline characters (line breaks)
    ('SKIP', re.compile(r'[ \t]+')),# Matches whitespace/tabs to be ignored
]

def tokenize(code):
    tokens = []
    pos = 0# Current position/cursor in the source code string
    # Iterate through the source code character by character using pos
    while pos < len(code):
        match = None
        # Try each token pattern against the current position in the code
        for token_type, pattern in TOKEN_TYPES:
            regex = re.compile(pattern)
            match = regex.match(code, pos)
            if match:
                # Only collect meaningful tokens — skip whitespace/tabs
                if token_type not in ('SKIP',):
                    tokens.append((token_type, match.group()))
                # Advance the cursor past the matched characters
                pos = match.end()
                break  # Stop checking patterns once a match is found
        # If no pattern matched, the character is invalid/unsupported
        if not match:
            raise SyntaxError(f"Unknown character: {code[pos]!r}")
    # Append an EOF marker to signal the end of the token stream
    tokens.append(("EOF", None))
    return tokens

if __name__ == "__main__":
    # Run the tokenizer on a sample expression and print the resulting token list
    print(tokenize("x = 3 + 4 * 2"))