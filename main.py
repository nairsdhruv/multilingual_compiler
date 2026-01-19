from lexer import HindiLexer
from pratt_parser import PrattParser

# -------------------------------
# Sample Hindi Program Expression
# -------------------------------
source_code = "a + b * 3 == 10"

# Lexical Analysis
lexer = HindiLexer(source_code)
tokens = lexer.tokenize()

print("TOKENS:")
for t in tokens:
    print(t)

# Parsing
parser = PrattParser(tokens)
ast = parser.parse_expression()

print("\nAST:")
print(ast)
