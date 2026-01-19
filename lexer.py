import re
from dataclasses import dataclass

# -------------------------------
# Token Definition
# -------------------------------
@dataclass
class Token:
    type: str
    value: str
    position: int

# -------------------------------
# Hindi Lexer (English Letters)
# -------------------------------
class HindiLexer:
    def __init__(self, source_code):
        self.code = source_code

        self.token_specification = [
            ('KEYWORD',    r'\b(agar|warna|jabtak|likho|lautao|sahi|galat)\b'),
            ('NUMBER',     r'\b\d+\b'),
            ('STRING',     r'"[^"]*"'),
            ('IDENTIFIER', r'[a-zA-Z_][a-zA-Z0-9_]*'),
            ('OPERATOR',   r'==|=|\+|-|\*|/|<|>'),
            ('DELIMITER',  r'[(){};]'),
            ('NEWLINE',    r'\n'),
            ('SKIP',       r'[ \t]+'),
            ('MISMATCH',   r'.')
        ]

        self.token_regex = '|'.join(
            f'(?P<{name}>{regex})' for name, regex in self.token_specification
        )

    def tokenize(self):
        tokens = []

        for match in re.finditer(self.token_regex, self.code):
            kind = match.lastgroup
            value = match.group()
            position = match.start()

            if kind in ('NEWLINE', 'SKIP'):
                continue
            elif kind == 'MISMATCH':
                raise RuntimeError(
                    f'Unexpected character {value!r} at position {position}'
                )
            else:
                tokens.append(Token(kind, value, position))

        return tokens
