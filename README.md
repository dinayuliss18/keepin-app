# KeepIn Microservices System

Aplikasi manajemen loker berbasis microservices menggunakan FastAPI, PostgreSQL, dan Streamlit.

## Struktur Arsitektur

- **Auth Service**: Port 8000 (login dan registrasi user)
- **Booking Service**: Port 8001 (data pemesanan loker)
- **Loker Service**: Port 8002 (data loker tersedia)
- **Payment Service**: Port 8003 (data pembayaran)
- **Frontend Dashboard**: Streamlit

## Cara Menjalankan

1. Install dependensi: `pip install -r requirements.txt`
2. Buat database PostgreSQL sesuai file SQL di folder `sql`.
3. Sesuaikan kredensial database di `.env`.
4. Jalankan service:
   - `python auth_service.py`
   - `python booking_service.py`
   - `python loker_service.py`
   - `python payment_service.py`
5. Jalankan frontend: `streamlit run app.py`
