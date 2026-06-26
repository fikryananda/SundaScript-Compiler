from typing import List
from src.tokens import Token, TokenType
import src.ast_nodes as ast

class ParserError(Exception):
    pass

class Parser:
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0

    def current_token(self) -> Token:
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return self.tokens[-1]

    def consume(self, expected_type: TokenType = None, expected_value: str = None) -> Token:
        token = self.current_token()
        if expected_type and token.type != expected_type:
            raise ParserError(f"Diharapkan {expected_type}, tapi dapat {token.type} di baris {token.line}")
        if expected_value and token.value != expected_value:
            raise ParserError(f"Diharapkan '{expected_value}', tapi dapat '{token.value}' di baris {token.line}")
        self.pos += 1
        return token

    def parse(self) -> ast.Program:
        statements = []
        while self.current_token().type != TokenType.EOF:
            statements.append(self.parse_statement())
        return ast.Program(statements)

    def parse_statement(self) -> ast.ASTNode:
        token = self.current_token()
        
        if token.type == TokenType.KEYWORD:
            if token.value == "lamun":
                return self.parse_if()
            elif token.value == "basa":
                return self.parse_while()
        elif token.type == TokenType.BUILTIN:
            if token.value == "citak":
                return self.parse_print()
                
        # Cek parsing untuk node assignment (Variabel = ...)
        if token.type == TokenType.IDENTIFIER:
            next_token = self.tokens[self.pos + 1] if self.pos + 1 < len(self.tokens) else None
            if next_token and next_token.value == "=":
                return self.parse_assignment()

        # Parsing ekspresi jika bukan keyword khusus
        expr = self.parse_expression()
        return expr

    def parse_assignment(self) -> ast.Assignment:
        name_token = self.consume(TokenType.IDENTIFIER)
        self.consume(TokenType.OPERATOR, "=")
        value = self.parse_expression()
        return ast.Assignment(name_token.value, value)

    def parse_print(self) -> ast.PrintStatement:
        self.consume(TokenType.BUILTIN, "citak")
        self.consume(TokenType.LPAREN)
        expr = self.parse_expression()
        self.consume(TokenType.RPAREN)
        return ast.PrintStatement(expr)

    def parse_if(self) -> ast.IfStatement:
        self.consume(TokenType.KEYWORD, "lamun")
        self.consume(TokenType.LPAREN)
        condition = self.parse_expression()
        self.consume(TokenType.RPAREN)
        
        self.consume(TokenType.LBRACE)
        true_body = []
        while self.current_token().type != TokenType.RBRACE and self.current_token().type != TokenType.EOF:
            true_body.append(self.parse_statement())
        self.consume(TokenType.RBRACE)
        
        false_body = None
        if self.current_token().type == TokenType.KEYWORD and self.current_token().value == "mun_teu":
            self.consume(TokenType.KEYWORD, "mun_teu")
            self.consume(TokenType.LBRACE)
            false_body = []
            while self.current_token().type != TokenType.RBRACE and self.current_token().type != TokenType.EOF:
                false_body.append(self.parse_statement())
            self.consume(TokenType.RBRACE)
            
        return ast.IfStatement(condition, true_body, false_body)
        
    def parse_while(self) -> ast.WhileStatement:
        self.consume(TokenType.KEYWORD, "basa")
        self.consume(TokenType.LPAREN)
        condition = self.parse_expression()
        self.consume(TokenType.RPAREN)
        
        self.consume(TokenType.LBRACE)
        body = []
        while self.current_token().type != TokenType.RBRACE and self.current_token().type != TokenType.EOF:
            body.append(self.parse_statement())
        self.consume(TokenType.RBRACE)
        return ast.WhileStatement(condition, body)

    def parse_expression(self) -> ast.ASTNode:
        # Paling sederhana: Cek Persamaan (==, !=, <, >)
        left = self.parse_term()
        while self.current_token().type == TokenType.OPERATOR and self.current_token().value in ["==", "!=", "<", ">", "<=", ">="]:
            op = self.consume().value
            right = self.parse_term()
            left = ast.BinaryOp(left, op, right)
        return left

    def parse_term(self) -> ast.ASTNode:
        # Tambah kurang (+, -)
        left = self.parse_factor()
        while self.current_token().type == TokenType.OPERATOR and self.current_token().value in ["+", "-"]:
            op = self.consume().value
            right = self.parse_factor()
            left = ast.BinaryOp(left, op, right)
        return left

    def parse_factor(self) -> ast.ASTNode:
        # Kali bagi (*, /)
        left = self.parse_primary()
        while self.current_token().type == TokenType.OPERATOR and self.current_token().value in ["*", "/"]:
            op = self.consume().value
            right = self.parse_primary()
            left = ast.BinaryOp(left, op, right)
        return left

    def parse_primary(self) -> ast.ASTNode:
        token = self.current_token()
        
        if token.type == TokenType.NUMBER:
            self.consume()
            return ast.NumberLiteral(float(token.value))
            
        elif token.type == TokenType.STRING:
            self.consume()
            # Hapus tanda kutip dari string
            return ast.StringLiteral(token.value[1:-1])
            
        elif token.type == TokenType.IDENTIFIER:
            self.consume()
            return ast.Identifier(token.value)
            
        elif token.type == TokenType.KEYWORD and token.value in ["leres", "lepat"]:
            self.consume()
            return ast.BooleanLiteral(token.value == "leres")
            
        elif token.type == TokenType.BUILTIN and token.value == "asupkeun":
            self.consume()
            self.consume(TokenType.LPAREN)
            prompt = self.parse_expression()
            self.consume(TokenType.RPAREN)
            return ast.InputExpression(prompt)
            
        elif token.type == TokenType.LPAREN:
            self.consume()
            expr = self.parse_expression()
            self.consume(TokenType.RPAREN)
            return expr
            
        raise ParserError(f"Sintaks tidak dikenal '{token.value}' di baris {token.line}")

# ==========================================
# TESTER PARSER
# ==========================================
if __name__ == "__main__":
    import pprint
    from lexer import Lexer
    
    kode_sunda = """
    lamun (10 > 5) {
        citak("Sepuluh leuwih gede ti lima")
    }
    """
    
    print("Membaca Kode:")
    print(kode_sunda)
    
    # Tahap 1: Lexer
    lexer = Lexer(kode_sunda)
    tokens = lexer.tokenize()
    
    # Tahap 2: Parser -> AST
    parser = Parser(tokens)
    ast_tree = parser.parse()
    
    print("-" * 30)
    print("HASIL ABSTRACT SYNTAX TREE (AST):")
    pprint.pprint(ast_tree)
