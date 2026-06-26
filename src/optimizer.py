import src.ast_nodes as ast

class Optimizer:
    def optimize(self, node: ast.ASTNode) -> ast.ASTNode:
        if isinstance(node, ast.Program):
            node.body = [self.optimize(stmt) for stmt in node.body]
        elif isinstance(node, ast.Assignment):
            node.value = self.optimize(node.value)
        elif isinstance(node, ast.PrintStatement):
            node.expression = self.optimize(node.expression)
        elif isinstance(node, ast.IfStatement):
            node.condition = self.optimize(node.condition)
            node.true_body = [self.optimize(stmt) for stmt in node.true_body]
            if node.false_body:
                node.false_body = [self.optimize(stmt) for stmt in node.false_body]
        elif isinstance(node, ast.WhileStatement):
            node.condition = self.optimize(node.condition)
            node.body = [self.optimize(stmt) for stmt in node.body]
        elif isinstance(node, ast.BinaryOp):
            node.left = self.optimize(node.left)
            node.right = self.optimize(node.right)
            
            # Implementasi Constant Folding
            # Menghitung operasi aritmatika statis pada saat kompilasi
            # untuk mengurangi beban komputasi saat runtime.
            if isinstance(node.left, ast.NumberLiteral) and isinstance(node.right, ast.NumberLiteral):
                l = node.left.value
                r = node.right.value
                op = node.operator
                try:
                    if op == '+': return ast.NumberLiteral(l + r)
                    if op == '-': return ast.NumberLiteral(l - r)
                    if op == '*': return ast.NumberLiteral(l * r)
                    if op == '/': return ast.NumberLiteral(l / r)
                except Exception:
                    pass
        return node
