# SundaScript Mini Compiler

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) 
![Lisensi](https://img.shields.io/badge/Lisensi-MIT-green?style=for-the-badge)
![Versi](https://img.shields.io/badge/Versi-1.0.0-blue?style=for-the-badge)

**SundaScript** adalah sebuah dialek bahasa pemrograman eksperimental yang mengadopsi sintaksis Python namun dengan kearifan lokal bahasa Sunda. 

</div>

---

SundaScript Mini Compiler adalah proyek kompilator berukuran kecil yang dibangun sebagai eksperimen dan implementasi praktikum untuk ranah ilmu Teknik Kompilasi (Tugas Akhir/UAS). Proyek ini mendemonstrasikan bagaimana tahapan kompilasi perangkat lunak dilakukan dari hulu ke hilir, mulai dari proses *Lexical Analysis* hingga *Code Generation*.

Perlu dicatat bahwa kompilator ini merupakan **murni sebuah bahasa *mini*** yang menargetkan dan mendukung **subset kata kunci** serta operasi prosedural dasar untuk memvalidasi alur teori kompilasi, bukan untuk menggantikan bahasa pemrograman skala enterprise secara menyeluruh.

## Fitur Utama

- **Sintaks Lokal Sunda Dasar**: Mendukung kata kunci pemrograman esensial yang diubah ke bahasa Sunda (seperti `lamun` untuk kondisi logika, `basa` untuk perulangan, `citak` untuk mencetak output). Rujukan lengkap terdapat pada file [REFERENSI_BAHASA.md](REFERENSI_BAHASA.md).
- **Standalone Binary**: Dilengkapi dengan pengaturan pemaketan sehingga skrip `.sunda` dapat didistribusikan sebagai satu file eksekutabel (Installer/ `.exe`) yang langsung dapat dijalankan di ekosistem Windows.
- **Pipeline Kompilasi Murni**: Alur kerja menerapkan arsitektur kompilator klasik yang terbagi dalam 7 fase dokumentasi:
  - Fase 1: Desain Bahasa & Pemetaan Kata Kunci
  - Fase 2: Penganalisis Leksikal (*Lexer*)
  - Fase 3: Penganalisis Sintaksis (*Parser*)
  - Fase 4: Pembangun Abstract Syntax Tree (*AST Builder*)
  - Fase 5: Penganalisis Semantik (*Semantic Analyzer*)
  - Fase 6: Optimasi AST (*Constant Folding*)
  - Fase 7: Pembangkit Kode (*Code Generator*)

## Panduan Penggunaan `sunda.py`

Skrip utama penggerak kompilator ini adalah `sunda.py`. Semua perintah dijalankan melalui antarmuka baris perintah (CLI) bawaan skrip ini.

### Menjalankan Skrip secara Langsung (Jalan)
Perintah `jalan` digunakan untuk mengeksekusi file kode berekstensi `.sunda` secara langsung ke dalam memori komputer, cocok untuk tahap pengembangan (*testing* rutin).
```bash
python sunda.py jalan (nama_file).sunda
```

### Membangun Aplikasi Baru (Pemaketan Rilis / .exe)
Perintah `rilis` digunakan untuk mengompilasi dan memaketkan skrip `.sunda` menjadi sebuah **aplikasi `.exe` mandiri** yang *portable*. Anda juga dapat menentukan nama aplikasi output sesuka hati.
```bash
# Penggunaan standar
python sunda.py rilis (nama_file).sunda

# Penggunaan dengan kustomisasi nama aplikasi
python sunda.py rilis (nama_file).sunda NamaAplikasiBaru
```

Jika berhasil, hasil akhir aplikasi dapat langsung diambil di dalam folder `dist/`.

## Setup Builder & Kebutuhan Sistem

Mesin kompilator SundaScript membutuhkan Python 3 dan *library* pembungkus `pyinstaller`.

1. Instalasi pustaka pembuat file eksekusi:
   ```bash
   pip install pyinstaller
   ```
2. Pastikan file kode target (*misal: ujian_akhir.sunda*) berada pada satu hierarki direktori yang sama dengan mesin kompilator untuk mempermudah akses terminal.

## Struktur Repositori

```text
SundaScript/
│
├── docs/                     # Dokumentasi mendalam per-fase kompilator
├── src/                      # Modul Inti Kompilator (Leksikal hingga Code Gen)
│   ├── tokens.py             
│   ├── lexer.py              
│   ├── ast_nodes.py          
│   ├── parser.py             
│   ├── semantic.py           
│   ├── optimizer.py          
│   └── codegen.py            
│
├── sunda.py                  # Skrip Utama (Builder / CLI Setup)
├── ujian_akhir.sunda         # File Contoh Skrip Program SundaScript
├── REFERENSI_BAHASA.md       # Daftar Kamus Pemetaan Kosakata SundaScript
├── README.md                 # Dokumentasi Repositori
└── dist/                     # (Terbuat Otomatis) Menyimpan hasil build .exe
```

---

> **Catatan Pengembang**: Bahasa ini merupakan purwarupa untuk kepentingan edukasi ilmu *Computer Science*. Kosakata yang digunakan sebagian besar meminjam ranah gramatikal ragam bahasa Sunda *Loma*. Peningkatan dan modifikasi bebas dilakukan oleh pihak manapun.
