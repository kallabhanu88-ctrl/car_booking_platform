from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from celery import shared_task
import os

@shared_task
def send_ride_receipt(ride_id, user_email, amount, distance, pickup, drop):
    file_path = f"/tmp/ride_receipt_{ride_id}.pdf"

    c = canvas.Canvas(file_path, pagesize=A4)
    width, height = A4

    y = height - 50

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, "Ride Payment Receipt")

    c.setFont("Helvetica", 12)
    y -= 40
    c.drawString(50, y, f"Ride ID: {ride_id}")
    y -= 20
    c.drawString(50, y, f"Pickup: {pickup}")
    y -= 20
    c.drawString(50, y, f"Drop: {drop}")
    y -= 20
    c.drawString(50, y, f"Distance: {distance} km")
    y -= 20
    c.drawString(50, y, f"Total Amount: ₹{amount}")
    y -= 20
    c.drawString(50, y, f"User Email: {user_email}")

    c.showPage()
    c.save()

    print(f"Receipt generated: {file_path}")
    return file_path
