import requests

PAYMENT_URL = "http://127.0.0.1:8003"

def process_payment(payload):
    response = requests.post(
        f"{PAYMENT_URL}/api/payment/pay",
        json=payload
    )
    response.raise_for_status()
    return response.json()


def get_booking_payments(booking_id):
    response = requests.get(f"{PAYMENT_URL}/api/payment/booking/{booking_id}")
    response.raise_for_status()
    return response.json()
