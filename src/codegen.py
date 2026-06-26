import src.ast_nodes as ast

class CodeGen:
    def __init__(self):
        self.code = ""
        self.indent_level = 0

    def add_line(self, line: str):
        self.code += ("    " * self.indent_level) + line + "\n"

    def generate(self, node: ast.ASTNode) -> str:
        self.code = ""
        self._visit(node)
        return self.code

    def _visit(self, node: ast.ASTNode):
        if isinstance(node, ast.Program):
            for stmt in node.body:
                self._visit(stmt)
        elif isinstance(node, ast.Assignment):
            self.add_line(f"{node.name} = {self._eval_expr(node.value)}")
        elif isinstance(node, ast.PrintStatement):
            self.add_line(f"print({self._eval_expr(node.expression)})")
        elif isinstance(node, ast.IfStatement):
            self.add_line(f"if {self._eval_expr(node.condition)}:")
            self.indent_level += 1
            for stmt in node.true_body:
                self._visit(stmt)
            self.indent_level -= 1
            if node.false_body:
                self.add_line("else:")
                self.indent_level += 1
                for stmt in node.false_body:
                    self._visit(stmt)
                self.indent_level -= 1
        elif isinstance(node, ast.WhileStatement):
            self.add_line(f"while {self._eval_expr(node.condition)}:")
            self.indent_level += 1
            for stmt in node.body:
                self._visit(stmt)
            self.indent_level -= 1

    def _eval_expr(self, expr: ast.ASTNode) -> str:
        if isinstance(expr, ast.NumberLiteral):
            # Format integer jika tidak ada nilai desimal
            if expr.value.is_integer():
                return str(int(expr.value))
            return str(expr.value)
        elif isinstance(expr, ast.StringLiteral):
            return f'"{expr.value}"'
        elif isinstance(expr, ast.Identifier):
            return expr.name
        elif isinstance(expr, ast.BooleanLiteral):
            return "True" if expr.value else "False"
        elif isinstance(expr, ast.InputExpression):
            return f"input({self._eval_expr(expr.prompt)})"
        elif isinstance(expr, ast.BinaryOp):
            return f"({self._eval_expr(expr.left)} {expr.operator} {self._eval_expr(expr.right)})"
        return ""
