# Fase 7: Code Generation & Executable

File: `src/codegen.py` & `sunda.py`

Fase ketujuh dan terakhir adalah mengubah pohon AST yang sudah dioptimasi kembali menjadi kode yang bisa dijalankan oleh mesin (Code Generation).

## Strategi Source-to-Source
SundaScript menggunakan metode transpilasi (Source-to-Source Compiler). Modul `codegen.py` menelusuri AST dan mencetak string berisi kode **Python Murni**. Python dipilih sebagai target karena portabilitas dan kestabilannya.

## Pembuatan Installer (.exe)
File `sunda.py` (CLI utama) akan:
1. Memanggil alur Fase 1 sampai 6.
2. Meminta string Python dari `codegen.py`.
3. Menjalankan string tersebut langsung jika pengguna menggunakan perintah `jalan`.
4. Jika pengguna memanggil perintah `rilis`, string Python tersebut disimpan dalam file sementara, lalu dipaketkan menjadi file *Standalone* `.exe` menggunakan library **PyInstaller**.
5. File `.exe` ini tidak lagi membutuhkan *compiler* SundaScript maupun Python untuk dapat berjalan di komputer lain.
