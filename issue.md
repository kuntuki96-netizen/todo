# Product Requirements Document (PRD): Aplikasi To-Do List Sederhana

## 1. Tujuan Produk
Membangun aplikasi To-Do List berbasis CLI (Command Line Interface) menggunakan Python yang memungkinkan pengguna untuk mencatat, melihat, dan menghapus tugas-tugas harian mereka dengan mudah dan cepat.

## 2. Target Pengguna
Pengguna individu yang membutuhkan alat pencatatan tugas yang sangat sederhana, cepat, dan beroperasi di terminal atau command prompt tanpa antarmuka grafis yang kompleks.

## 3. Fitur Utama (Core Features)

### 3.1. Tambah Tugas (Add Task)
*   **Deskripsi**: Pengguna dapat menambahkan tugas baru ke dalam daftar.
*   **Alur Pengguna**:
    1. Pengguna memilih opsi "Tambah Tugas" dari menu utama.
    2. Sistem meminta pengguna memasukkan nama/deskripsi tugas.
    3. Pengguna memasukkan deskripsi dan menekan Enter.
    4. Sistem menyimpan tugas ke dalam daftar dan memberikan pesan konfirmasi (contoh: "Tugas berhasil ditambahkan!").

### 3.2. Lihat Tugas (View Tasks)
*   **Deskripsi**: Pengguna dapat melihat daftar semua tugas yang ada.
*   **Alur Pengguna**:
    1. Pengguna memilih opsi "Lihat Tugas".
    2. Sistem menampilkan semua tugas dalam format daftar bernomor (contoh: `1. Belanja bulanan`, `2. Mengerjakan tugas Python`).
    3. Jika daftar kosong, sistem menampilkan pesan informatif (contoh: "Belum ada tugas di dalam daftar.").

### 3.3. Hapus Tugas (Delete Task)
*   **Deskripsi**: Pengguna dapat menghapus tugas yang sudah diselesaikan atau tidak lagi relevan berdasarkan nomor urutnya.
*   **Alur Pengguna**:
    1. Pengguna memilih opsi "Hapus Tugas".
    2. Sistem secara otomatis menampilkan daftar tugas saat ini beserta nomor urutnya (sama seperti fitur Lihat Tugas).
    3. Sistem meminta pengguna memasukkan nomor tugas yang ingin dihapus.
    4. Pengguna memasukkan nomor dan menekan Enter.
    5. Sistem menghapus tugas dari daftar dan memberikan pesan konfirmasi (contoh: "Tugas berhasil dihapus!").
    6. *Penanganan Error*: Jika nomor yang dimasukkan tidak valid (bukan angka atau di luar rentang daftar), sistem menampilkan pesan error dan meminta input kembali atau kembali ke menu.

## 4. Asumsi & Persyaratan Teknis Minimum
*   **Bahasa Pemrograman**: Python 3.x
*   **Antarmuka**: Berbasis teks di terminal/konsol (CLI).
*   **Penyimpanan**: Sebagai versi awal yang sangat sederhana, data bisa disimpan di memori sementara (menggunakan *list* Python), atau secara opsional dapat disimpan ke dalam file teks/JSON sederhana agar data menetap (persistent).
