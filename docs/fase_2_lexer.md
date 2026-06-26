# Fase 2: Lexical Analysis (Lexer)

File: `src/lexer.py` & `src/tokens.py`

Lexer (Penganalisis Leksikal) bertugas membaca kode sumber SundaScript berupa teks mentah (string), lalu memecah dan mengklasifikasikannya ke dalam potongan-potongan kecil yang disebut **Token**.

## Cara Kerja
1. Lexer menggunakan modul *Regular Expression* (Regex) bawaan Python (`re`) untuk memindai karakter demi karakter.
2. Setiap kali menemukan kecocokan pola (misal pola angka `\d+` atau pola kata `[a-zA-Z_]+`), teks tersebut dibungkus menjadi objek `Token`.
3. Lexer akan memisahkan apakah sebuah kata adalah *Keyword* (seperti `lamun`, `citak`) atau sekadar *Identifier* (nama variabel).
4. Spasi, tab, dan komentar (`#`) akan diabaikan (di-skip) agar tidak membebani proses selanjutnya.

Output dari fase ini adalah **Daftar/List of Tokens** yang akan dikirimkan ke Fase 3 (Parser).
