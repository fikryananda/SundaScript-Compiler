from dataclasses import dataclass
from typing import List, Optional, Any

class ASTNode:
    pass

@dataclass
class Program(ASTNode):
    body: List[ASTNode]

@dataclass
class NumberLiteral(ASTNode):
    value: float

@dataclass
class StringLiteral(ASTNode):
    value: str

@dataclass
class Identifier(ASTNode):
    name: str

@dataclass
class BooleanLiteral(ASTNode):
    value: bool

@dataclass
class BinaryOp(ASTNode):
    left: ASTNode
    operator: str
    right: ASTNode

@dataclass
class Assignment(ASTNode):
    name: str
    value: ASTNode

@dataclass
class PrintStatement(ASTNode):
    expression: ASTNode

@dataclass
class InputExpression(ASTNode):
    prompt: ASTNode

@dataclass
class IfStatement(ASTNode):
    condition: ASTNode
    true_body: List[ASTNode]
    false_body: Optional[List[ASTNode]]

@dataclass
class WhileStatement(ASTNode):
    condition: ASTNode
    body: List[ASTNode]
