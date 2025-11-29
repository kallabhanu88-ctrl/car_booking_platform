import os
from weasyprint import HTML

HTML("<h1>Hello PDF</h1>").write_pdf("test.pdf")
def generate_receipt(ride):
    os.makedirs("backend/receipts", exist_ok=True)  # ensure folder exists

    html_content = f"""
    <html>
    <body>
        <h1>Ride Receipt</h1>
        <p>Ride ID: {ride.id}</p>
        <p>From: {ride.start_location}</p>
        <p>To: {ride.end_location}</p>
        <p>Fare: ${ride.fare}</p>
        <p>Date: {ride.created_at}</p>
    </body>
    </html>
    """

    pdf_file = f"backend/receipts/ride_{ride.id}.pdf"
    HTML(string=html_content).write_pdf(pdf_file)
    return pdf_file
