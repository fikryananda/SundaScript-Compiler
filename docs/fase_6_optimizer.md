# Fase 6: Code Optimization

File: `src/optimizer.py`

Sebelum kode siap diubah ke tahap akhir, AST akan dilewatkan pada fase Optimasi. Tujuannya adalah mempercepat kinerja eksekusi dari program yang ditulis pengguna.

## Implementasi: Constant Folding
SundaScript mengimplementasikan teknik optimasi yang disebut **Constant Folding** (Pelipatan Konstanta).
- Jika pengguna menulis operasi matematika statis seperti `100 + 10 * 5`.
- Daripada menyuruh komputer menghitung angka mati ini berulang-ulang setiap kali program dieksekusi, Optimizer akan menghitung hasilnya langsung di dalam *Compiler* (saat proses *build*).
- Hasil evaluasi (yaitu `150`) akan menimpa node matematika yang panjang tadi, mengubahnya menjadi satu node konstan sederhana (`NumberLiteral(150)`).

Fitur ini membuat eksekusi akhir (runtime) berjalan lebih instan tanpa buang-buang siklus CPU.
