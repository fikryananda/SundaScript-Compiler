from enum import Enum, auto
from dataclasses import dataclass

class TokenType(Enum):
    # Tipe Data Dasar
    NUMBER = auto()
    STRING = auto()
    IDENTIFIER = auto()
    
    # Kategori Khusus Bahasa Sunda
    KEYWORD = auto()
    BUILTIN = auto()
    
    # Operator Matematika & Logika
    OPERATOR = auto()
    
    # Tanda Baca / Pembatas
    LBRACE = auto()
    RBRACE = auto()
    LPAREN = auto()
    RPAREN = auto()
    COMMA = auto()
    
    # Penanda Akhir File (End Of File)
    EOF = auto()

@dataclass
class Token:
    type: TokenType
    value: str
    line: int
    column: int
