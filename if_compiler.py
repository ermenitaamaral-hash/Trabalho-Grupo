# mini_cfg_checker.py

import re

# === TOKEN DEFINITIONS ===
token_spec = [
    ('IF',        r'if'),
    ('LPAREN',    r'\('),
    ('RPAREN',    r'\)'),
    ('LBRACE',    r'\{'),
    ('RBRACE',    r'\}'),
    ('EQ',        r'=='),
    ('ASSIGN',    r'='),
    ('NUMBER',    r'\d+'),
    ('IDENTIFIER', r'[a-zA-Z_]\w*'),
    ('SEMICOLON', r';'),
    ('SKIP',      r'[ \t\n]+'),
    ('MISMATCH',  r'.'),
]

token_regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in token_spec)

# === LEXER ===
def lexer(code):
    tokens = []
    for match in re.finditer(token_regex, code):
        kind = match.lastgroup
        value = match.group()
        if kind == 'SKIP':
            continue
        elif kind == 'MISMATCH':
            raise SyntaxError(f"Unexpected character: {value}")
        elif kind in ('NUMBER', 'IDENTIFIER'):
            tokens.append(f"[{kind}:{value}]")
        else:
            tokens.append(f"[{kind}]")
    return tokens

# === SYNTAX CHECK (CFG-BASED) ===
def check_syntax(code):
    errors = []
    if "if" not in code:
        errors.append("Missing keyword 'if'")
    if "(" not in code:
        errors.append("LPAREN '(' is missing")
    if ")" not in code:
        errors.append("RPAREN ')' is missing")
    if "{" not in code:
        errors.append("LBRACE '{' is missing")
    if "}" not in code:
        errors.append("RBRACE '}' is missing")
    if "=" not in code:
        errors.append("Assignment operator '=' is missing")
    if ";" not in code:
        errors.append("Semicolon ';' is missing")
    return errors

# === MAIN ===
user_input = input("Enter your code: ").strip()

try:
    tokens = lexer(user_input)
    print("\nLexer Output (tokens):")
    print(' '.join(tokens))

    errors = check_syntax(user_input)

    if not errors:
        # Verify structure matches CFG
        pattern = re.compile(
            r'^if\s*\(\s*[a-zA-Z_]\w*\s*==\s*\d+\s*\)\s*\{\s*[a-zA-Z_]\w*\s*=\s*\d+\s*;\s*\}$'
        )
        if pattern.match(user_input):
            print("\n✅ Syntax correct according to CFG!")
        else:
            print("\n❌ Syntax Error: Structure doesn't match CFG.")
    else:
        print("\n❌ Syntax Error(s) Detected:")
        for e in errors:
            print(" -", e)

except SyntaxError as e:
    print("\n❌ Lexer Error:", e)
