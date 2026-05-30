from uuid import uuid4

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from psycopg2.extras import RealDictCursor

from database import get_booking_db_conn, get_payment_db_conn

app = FastAPI(title="KeepIn Payment Service")


class PaymentRequest(BaseModel):
    booking_id: int
    payment_method: str
    amount: float


def get_booking(booking_id: int):
    conn = get_booking_db_conn()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM booking WHERE id_booking = %s", (booking_id,))
    booking = cur.fetchone()
    cur.close()
    conn.close()
    return booking


def update_booking_paid(booking_id: int):
    conn = get_booking_db_conn()
    cur = conn.cursor()
    cur.execute(
        "UPDATE booking SET status_booking = 'PAID' WHERE id_booking = %s",
        (booking_id,),
    )
    conn.commit()
    cur.close()
    conn.close()


@app.post("/api/payment/pay", status_code=status.HTTP_201_CREATED)
def pay_booking(data: PaymentRequest):
    booking = get_booking(data.booking_id)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking tidak ditemukan")

    if float(booking["total_biaya"]) != float(data.amount):
        raise HTTPException(status_code=400, detail="Nominal pembayaran tidak sesuai total booking")

    if booking["status_booking"] == "PAID":
        return {
            "status": "success",
            "message": "Booking ini sudah dibayar",
            "booking_status": "PAID",
            "payment": None,
        }

    reference = f"KEEPIN-{data.booking_id}-{uuid4().hex[:8].upper()}"
    insert_query = """
        INSERT INTO payments (booking_id, amount, method, status, reference)
        VALUES (%s, %s, %s, 'SUCCESS', %s)
        RETURNING id_payment, booking_id, amount, method, status, reference, created_at
    """

    try:
        conn = get_payment_db_conn()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute(
            insert_query,
            (data.booking_id, data.amount, data.payment_method, reference),
        )
        payment = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()

        update_booking_paid(data.booking_id)

        return {
            "status": "success",
            "message": "Pembayaran berhasil",
            "booking_status": "PAID",
            "payment": payment,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Gagal memproses pembayaran: {str(e)}")


@app.get("/api/payment/booking/{booking_id}")
def get_payment_by_booking(booking_id: int):
    query = """
        SELECT id_payment, booking_id, amount, method, status, reference, created_at
        FROM payments
        WHERE booking_id = %s
        ORDER BY id_payment DESC
    """
    try:
        conn = get_payment_db_conn()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute(query, (booking_id,))
        payments = cur.fetchall()
        cur.close()
        conn.close()
        return {"status": "success", "data": payments}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database Error: {str(e)}")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8003)
