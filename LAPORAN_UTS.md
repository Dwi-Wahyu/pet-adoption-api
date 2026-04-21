# Laporan Ujian Tengah Semester (UTS) - Pemrograman Web Lanjutan

**Data Mahasiswa:**
- **NIM:** [Isi NIM Anda di sini]
- **Nama Lengkap:** [Isi Nama Lengkap Anda di sini]
- **Tema Proyek:** Pet Adoption API (Manajemen Adopsi Hewan)

---

## 1. Deskripsi Proyek
Proyek ini adalah sebuah RESTful API yang dibangun menggunakan **FastAPI** untuk mengelola sistem adopsi hewan peliharaan dari berbagai shelter. Sistem ini memungkinkan pengguna untuk melihat daftar shelter, melihat hewan yang tersedia di setiap shelter, serta melakukan manajemen data (CRUD) bagi pengguna yang terautentikasi.

Fitur utama meliputi:
- Registrasi dan Login Pengguna (JWT Authentication).
- Manajemen data Shelter (Create, Read, Update, Delete).
- Manajemen data Hewan/Pet yang terelasi dengan Shelter (Create, Read, Update, Delete).

## 2. Desain Database (ERD Sederhana)
Database menggunakan **SQLite** dengan 3 tabel utama yang dikelola melalui **SQLAlchemy ORM**:

1. **Tabel `users`**:
   - `id` (Primary Key)
   - `username` (Unique)
   - `hashed_password`

2. **Tabel `shelters`**:
   - `id` (Primary Key)
   - `name`
   - `location`
   - **Relasi**: *One-to-Many* ke tabel `pets`.

3. **Tabel `pets`**:
   - `id` (Primary Key)
   - `name`
   - `species` (Kucing/Anjing/dll)
   - `age`
   - `shelter_id` (Foreign Key ke `shelters.id`)

**Logika Relasi**: Satu Shelter dapat memiliki banyak Pet (One-to-Many). Jika sebuah Shelter dihapus, maka data Pet di dalamnya juga akan terhapus secara otomatis (*Cascade Delete*).

## 3. Daftar Endpoint API

### Authentication (Public)
- `POST /auth/register`: Mendaftarkan pengguna baru.
- `POST /auth/login`: Login untuk mendapatkan Token JWT.

### Shelters
- `GET /shelters/`: Melihat semua shelter (Public).
- `GET /shelters/{id}`: Detail shelter beserta daftar hewan di dalamnya (Public).
- `POST /shelters/`: Menambah shelter baru (**Protected - JWT Required**).
- `PUT /shelters/{id}`: Mengupdate data shelter (**Protected - JWT Required**).
- `DELETE /shelters/{id}`: Menghapus shelter (**Protected - JWT Required**).

### Pets
- `GET /pets/`: Melihat semua daftar hewan (Public).
- `GET /pets/{id}`: Detail hewan tertentu (Public).
- `POST /pets/`: Menambah hewan ke shelter (**Protected - JWT Required**).
- `PUT /pets/{id}`: Mengupdate data hewan (**Protected - JWT Required**).
- `DELETE /pets/{id}`: Menghapus data hewan (**Protected - JWT Required**).

## 4. Refleksi Singkat

### Implementasi Konsep Microservices (SUB-CPMK-1)
Proyek telah mengikuti struktur modular sesuai standar microservice sederhana. Kode dipisahkan berdasarkan domain bisnis: `models/`, `schemas/`, `routers/`, dan `auth/`. Hal ini memudahkan skalabilitas dan maintenance di masa depan jika ingin dikembangkan menjadi microservices yang lebih kompleks.

### Implementasi RESTful API & ORM (SUB-CPMK-2)
API ini menggunakan metode HTTP yang tepat (`GET`, `POST`, `PUT`, `DELETE`) dan mengembalikan status code yang sesuai (misalnya `201 Created` untuk pembuatan data dan `404 Not Found` untuk data yang tidak ada). Integrasi ORM SQLAlchemy memudahkan manipulasi database menggunakan objek Python tanpa menulis query SQL manual.

### Autentikasi & Keamanan
Keamanan diimplementasikan menggunakan **JWT (JSON Web Token)**. Endpoint yang bersifat "Write" atau "Delete" diproteksi melalui dependency `get_current_user`, sehingga hanya pengguna yang memiliki token valid yang dapat melakukan perubahan data. Password disimpan dalam bentuk hash menggunakan algoritma `bcrypt`.

---
*Laporan ini disusun sebagai bagian dari pemenuhan tugas UTS mata kuliah Pemrograman Web Lanjutan.*
