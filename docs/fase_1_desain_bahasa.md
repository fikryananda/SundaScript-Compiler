# Fase 1: Desain Bahasa (SundaScript)

Pada fase pertama ini, dilakukan perancangan tata bahasa (grammar) dan pemetaan kosakata dari bahasa pemrograman Python standar ke dalam bahasa daerah Sunda.

## Tujuan
Tujuan utama desain bahasa ini adalah untuk mempermudah logika pemrograman bagi penutur bahasa Sunda, namun tetap mempertahankan alur logika yang komprehensif layaknya bahasa pemrograman modern.

## Pemetaan Utama
Desain bahasa ini memetakan kontrol alur dasar:
1. **Percabangan**: Menggunakan `lamun` (if) dan `mun_teu` (else).
2. **Operasi I/O**: Menggunakan `citak` (print) untuk output, dan `asupkeun` (input) untuk menerima masukan pengguna.
3. **Logika & Nilai**: Menggunakan `leres` (True), `lepat` (False), `jeung` (and), `atawa` (or).

Dengan rancangan dasar ini, kita dapat melangkah ke Fase 2 untuk membuat penganalisis leksikal (Lexer) yang bertugas mengenali teks-teks tersebut.
