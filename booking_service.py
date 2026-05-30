# booking_service.py
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from psycopg2.extras import RealDictCursor

from database import get_booking_db_conn

app = FastAPI(title="KeepIn Booking Service")

# --- SCHEMA REQUEST VALIDATION ---
class CreateBookingRequest(BaseModel):
    id_user: int
    id_loker: str
    nama_tempat: str
    durasi_sewa: int
    total_biaya: float

# --- API ENDPOINTS ---

@app.post("/api/booking/create", status_code=status.HTTP_201_CREATED)
def create_booking(data: CreateBookingRequest):
    insert_query = """
        INSERT INTO booking (id_user, id_loker, nama_tempat, durasi_sewa, total_biaya, status_booking)
        VALUES (%s, %s, %s, %s, %s, 'PENDING')
        RETURNING id_booking, status_booking;
    """
    try:
        conn = get_booking_db_conn()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute(insert_query, (data.id_user, data.id_loker, data.nama_tempat, data.durasi_sewa, data.total_biaya))
        result = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        
        # [NEXT DEVELOPMENT COMMENT]:
        # Setelah booking sukses tersimpan dengan status 'PENDING', service ini idealnya 
        # memicu hit ke `payment_service` untuk men-generate kode QRIS / Payment Link (Midtrans/Xendit)
        
        return {
            "status": "success",
            "message": "Pemesanan loker berhasil dibuat!",
            "booking_id": result["id_booking"],
            "status_booking": result["status_booking"]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Gagal memproses booking: {str(e)}")


@app.get("/api/booking/user/{id_user}")
def get_user_bookings(id_user: int):
    """Endpoint untuk mengambil semua riwayat booking milik penyewa tertentu"""
    query = """
        SELECT
            id_booking,
            id_user,
            id_loker,
            nama_tempat,
            durasi_sewa,
            total_biaya,
            status_booking,
            created_at
        FROM booking
        WHERE id_user = %s
        ORDER BY id_booking DESC
    """
    try:
        conn = get_booking_db_conn()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute(query, (id_user,))
        bookings = cur.fetchall()
        cur.close()
        conn.close()
        return {"status": "success", "data": bookings}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database Error: {str(e)}")


@app.get("/api/booking/{id_booking}")
def get_booking_detail(id_booking: int):
    """Endpoint untuk validasi data booking dari service lain seperti payment."""
    query = "SELECT * FROM booking WHERE id_booking = %s"
    try:
        conn = get_booking_db_conn()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute(query, (id_booking,))
        booking = cur.fetchone()
        cur.close()
        conn.close()

        if not booking:
            raise HTTPException(status_code=404, detail="Booking tidak ditemukan")

        return {"status": "success", "data": booking}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database Error: {str(e)}")


@app.patch("/api/booking/{id_booking}/status")
def update_booking_status(id_booking: int, status_booking: str):
    """Endpoint sederhana untuk update status booking dari payment service."""
    allowed_statuses = {"PENDING", "PAID", "CANCELLED"}
    if status_booking.upper() not in allowed_statuses:
        raise HTTPException(status_code=400, detail="Status booking tidak valid")

    query = """
        UPDATE booking
        SET status_booking = %s
        WHERE id_booking = %s
        RETURNING id_booking, status_booking
    """
    try:
        conn = get_booking_db_conn()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute(query, (status_booking.upper(), id_booking))
        result = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()

        if not result:
            raise HTTPException(status_code=404, detail="Booking tidak ditemukan")

        return {"status": "success", "data": result}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database Error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    # Dijalankan di port 8001 agar tidak bentrok dengan Auth Service
    uvicorn.run(app, host="127.0.0.1", port=8001)
