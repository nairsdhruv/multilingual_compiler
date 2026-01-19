from ast_nodes import Number, Identifier, BinaryOp

# -------------------------------
# Pratt Parser
# -------------------------------
class PrattParser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

        self.precedence = {
            '==': 10,
            '<': 10,
            '>': 10,
            '+': 20,
            '-': 20,
            '*': 30,
            '/': 30
        }

    # -------------------------------
    # Utilities
    # -------------------------------
    def current(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def advance(self):
        token = self.current()
        self.pos += 1
        return token

    # -------------------------------
    # Parse Expression (Pratt)
    # -------------------------------
    def parse_expression(self, min_prec=0):
        left = self.parse_primary()

        while True:
            token = self.current()
            if token is None or token.type != 'OPERATOR':
                break

            prec = self.precedence.get(token.value, -1)
            if prec < min_prec:
                break

            op = self.advance()
            right = self.parse_expression(prec + 1)
            left = BinaryOp(left, op.value, right)

        return left

    # -------------------------------
    # Parse Primary
    # -------------------------------
    def parse_primary(self):
        token = self.advance()

        if token.type == 'NUMBER':
            return Number(int(token.value))

        if token.type == 'IDENTIFIER':
            return Identifier(token.value)

        if token.value == '(':
            expr = self.parse_expression()
            if self.current().value != ')':
                raise SyntaxError("Expected ')'")
            self.advance()
            return expr

        raise SyntaxError(f"Unexpected token {token}")
