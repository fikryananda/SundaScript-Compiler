# Fase 3: Syntax Analysis (Parser)

File: `src/parser.py`

Setelah teks berhasil dipecah menjadi kumpulan token, tugas Parser adalah memastikan urutan token tersebut masuk akal dan sesuai dengan aturan tata bahasa (Syntax) dari SundaScript.

## Cara Kerja (Recursive Descent Parsing)
1. Parser membaca token satu per satu dari Lexer.
2. Parser memeriksa struktur logika. Misalnya, setelah kata `lamun`, harus ada tanda kurung buka `(` dan kondisi, lalu ditutup dengan `)`.
3. Jika aturan ini dilanggar (contoh: kurang kurung tutup), Parser akan melempar `ParserError` atau *Syntax Error*.
4. Saat melakukan parsing, Parser tidak hanya mengecek kebenaran, tapi secara bersamaan merakit token-token tersebut menjadi struktur hierarki yang disebut **Abstract Syntax Tree (AST)**.

Hasil akhir dari fase ini adalah kumpulan logika yang terstruktur dalam bentuk Pohon (AST), yang dijelaskan pada fase selanjutnya.
