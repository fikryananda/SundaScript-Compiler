import src.ast_nodes as ast

class SemanticError(Exception):
    pass

class SemanticAnalyzer:
    def __init__(self):
        self.symbol_table = set()

    def analyze(self, node: ast.ASTNode):
        if isinstance(node, ast.Program):
            for stmt in node.body:
                self.analyze(stmt)
        elif isinstance(node, ast.Assignment):
            self.analyze(node.value)
            self.symbol_table.add(node.name)
        elif isinstance(node, ast.PrintStatement):
            self.analyze(node.expression)
        elif isinstance(node, ast.IfStatement):
            self.analyze(node.condition)
            for stmt in node.true_body:
                self.analyze(stmt)
            if node.false_body:
                for stmt in node.false_body:
                    self.analyze(stmt)
        elif isinstance(node, ast.WhileStatement):
            self.analyze(node.condition)
            for stmt in node.body:
                self.analyze(stmt)
        elif isinstance(node, ast.BinaryOp):
            self.analyze(node.left)
            self.analyze(node.right)
        elif isinstance(node, ast.Identifier):
            if node.name not in self.symbol_table:
                raise SemanticError(f"Variabel '{node.name}' digunakeun tapi acan didamel (belum didefinisikan)!")
        return node
