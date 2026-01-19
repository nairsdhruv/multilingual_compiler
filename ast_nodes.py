from dataclasses import dataclass

# -------------------------------
# AST Base Class
# -------------------------------
@dataclass
class ASTNode:
    pass

# -------------------------------
# Expression Nodes
# -------------------------------
@dataclass
class Number(ASTNode):
    value: int

@dataclass
class Identifier(ASTNode):
    name: str

@dataclass
class BinaryOp(ASTNode):
    left: ASTNode
    operator: str
    right: ASTNode
