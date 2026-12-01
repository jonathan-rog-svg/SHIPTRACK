# SHIPTRACK

## Deskripsi Project
SHIPTRACK adalah website pelacakan pengiriman barang berbasis web yang dikembangkan menggunakan Python dan framework Django.

Website ini membantu administrator mengelola data pengiriman serta memudahkan pengunjung melakukan pelacakan paket menggunakan nomor resi tanpa harus login.

## Fitur Utama
1. Login dan Logout Administrator.
2. Dashboard untuk melihat data dan statistik pengiriman.
3. Tambah data pengiriman.
4. Melihat dan mengelola data pengiriman.
5. Edit data pengiriman.
6. Hapus data pengiriman.
7. Pelacakan paket menggunakan nomor resi tanpa login.

## Teknologi
- Python
- Django
- SQLite
- HTML
- CSS

## Database
Project menggunakan SQLite sebagai database untuk menyimpan data pengiriman.

## Cara Menjalankan Project

1. Clone repository:
   ```bash
   git clone URL_REPOSITORY
   ```

2. Masuk ke folder project:
   ```bash
   cd SHIPTRACK
   ```

3. Buat virtual environment:
   ```bash
   python -m venv venv
   ```

4. Aktifkan virtual environment di Windows:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

5. Install kebutuhan library:
   ```bash
   pip install -r requirements.txt
   ```

6. Jalankan migrasi database:
   ```bash
   python manage.py migrate
   ```

7. Buat akun administrator:
   ```bash
   python manage.py createsuperuser
   ```

8. Jalankan server:
   ```bash
   python manage.py runserver
   ```

9. Buka browser:
   http://127.0.0.1:8000/

## Akses Website
- Halaman Login Admin: /login/
- Dashboard Admin: /
- Pelacakan Resi: /lacak/

## Screenshot
Screenshot website tersedia di folder DOKUMENTASI.

## Pengembang
Nama: [Nama Mahasiswa]
NIM: [NIM]
Kelas: [Kelas]
