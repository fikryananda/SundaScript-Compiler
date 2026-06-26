# Fase 4: Abstract Syntax Tree (AST)

File: `src/ast_nodes.py`

Abstract Syntax Tree (AST) adalah representasi abstrak dari struktur kode sumber yang berbentuk pohon (Tree). Ini bukan file proses aktif, melainkan sekumpulan cetakan struktur data (*Class*) yang menyimpan makna dari program.

## Komponen AST
Beberapa jenis node (simpul) AST yang dibangun oleh Parser meliputi:
- `Program`: Root/Akar utama dari file SundaScript.
- `PrintStatement`: Node yang menyimpan instruksi `citak`.
- `IfStatement`: Node yang menyimpan kondisi, instruksi jika `leres`, dan instruksi jika `lepat`.
- `BinaryOp`: Node matematika yang memegang nilai Kiri (Left), Simbol (+-*/), dan nilai Kanan (Right).
- `Identifier` & `Literal`: Node penyimpan nilai variabel dan angka konstan.

Dengan AST, kompilator dapat dengan mudah menganalisis, mengoptimasi, dan mengubah kode tanpa harus pusing berurusan dengan spasi atau titik koma (teks mentah) lagi.
