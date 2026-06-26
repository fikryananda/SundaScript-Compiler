# Fase 5: Semantic Analysis

File: `src/semantic.py`

Setelah struktur logika (AST) terbentuk dan tata bahasanya dianggap benar, kompilator perlu mengecek "Makna" atau Semantik dari kodenya. Kode yang tata bahasanya benar belum tentu logikanya benar secara teknis komputasi.

## Tugas Semantic Analyzer
1. **Pengecekan Variabel**: Modul ini akan berjalan menelusuri AST untuk memastikan tidak ada pemanggilan variabel yang "gaib" (belum pernah dideklarasikan/diberi nilai).
2. **Symbol Table**: Semantic Analyzer mencatat semua nama variabel baru ke dalam `symbol_table`. Jika ada `Identifier` yang dipanggil tapi tidak ada di `symbol_table`, ia akan melempar pesan error berbahasa Indonesia: *"Variabel 'x' digunakeun tapi acan didamel (belum didefinisikan)!"*.

Fase ini menjamin program SundaScript tidak akan *crash* di tengah jalan akibat masalah referensi variabel.
