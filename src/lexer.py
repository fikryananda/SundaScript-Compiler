import re
from typing import List
from src.tokens import Token, TokenType 

# 1. kumpulan keyword bahasa sunda
KEYWORDS = {
    'leres', 'lepat', 'kosong',             # True, False, None
    'jeung', 'atawa', 'henteu',             # and, or, not
    'lamun', 'mun_teu',                     # if, else
    'pikeun', 'basa',                       # for, while
    'jieun', 'balikeun'                     # def, return
}

# 2. kumpulan fungsi bawaan bahasa sunda
BUILTINS = {
    'citak', # print
    'asupkeun', # input
}

class LexerError(Exception):
    def __init__(self, message: str, line: int, column: int):
        super().__init__(f"Error Kosakata di bari {line}, kolom {column}: {message}")

class Lexer:
    def __init__(self, source_code: str):
        self.source_code = source_code
        self.pos = 0
        self.line = 1
        self.column = 1
        
        # Aturan deteksi karakter (Regex)
        self.rules = [
            ('SKIP', r'[ \t]+'),                  # Abaikan spasi dan tab
            ('COMMENT', r'#.*'),                  # Abaikan komentar
            ('NEWLINE', r'\n'),                   # Baris baru
            ('STRING', r'"[^"]*"|\'[^\']*\''),    # Teks/String (diapit kutip)
            ('NUMBER', r'\d+\.\d+|\d+'),          # Angka bulat/desimal
            ('ID', r'[a-zA-Z_][a-zA-Z0-9_]*'),    # Huruf/Variabel
            ('OPERATOR', r'==|!=|<=|>=|<|>|\+|-|\*|/|='),
            ('LBRACE', r'\{'),
            ('RBRACE', r'\}'),
            ('LPAREN', r'\('),
            ('RPAREN', r'\)'),
            ('COMMA', r','),
            ('MISMATCH', r'.')                    # Karakter aneh yang tidak dikenali
        ]
        
        # Gabungkan semua aturan regex di atas
        self.regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in self.rules)
        self.scanner = re.compile(self.regex)
    def tokenize(self) -> List[Token]:
        tokens = []
        for match in self.scanner.finditer(self.source_code):
            kind = match.lastgroup
            value = match.group()
            
            if kind == 'SKIP' or kind == 'COMMENT':
                self.column += len(value)
                continue
            elif kind == 'NEWLINE':
                self.line += 1
                self.column = 1
                continue
            elif kind == 'MISMATCH':
                raise LexerError(f"Karakter aneh teu dipikawanoh '{value}'", self.line, self.column)
            
            # Tentukan tipe spesifik (Apakah keyword sunda, fungsi, atau variabel biasa?)
            token_type = self._determine_token_type(kind, value)
            tokens.append(Token(token_type, value, self.line, self.column))
            self.column += len(value)
            
        # Selalu akhiri dengan EOF
        tokens.append(Token(TokenType.EOF, "", self.line, self.column))
        return tokens
        
    def _determine_token_type(self, kind: str, value: str) -> TokenType:
        if kind == 'ID':
            if value in KEYWORDS:
                return TokenType.KEYWORD
            elif value in BUILTINS:
                return TokenType.BUILTIN
            else:
                return TokenType.IDENTIFIER # Variabel buatan user biasa
                
        mapping = {
            'STRING': TokenType.STRING,
            'NUMBER': TokenType.NUMBER,
            'OPERATOR': TokenType.OPERATOR,
            'LBRACE': TokenType.LBRACE,
            'RBRACE': TokenType.RBRACE,
            'LPAREN': TokenType.LPAREN,
            'RPAREN': TokenType.RPAREN,
            'COMMA': TokenType.COMMA
        }
        return mapping[kind]

if __name__ == "__main__":

    kode_sunda = """
    lamun (x == 10) {
        citak("Sepuluh")
    } mun_teu {
        citak("Bukan Sepuluh")
    }
    """
    
    print("Kode Sunda yang di-scan:\n", kode_sunda)
    print("-" * 30)
    
    lexer = Lexer(kode_sunda)
    hasil_tokens = lexer.tokenize()
    
    for t in hasil_tokens:
        print(f"[{t.type.name}] -> {t.value}")
