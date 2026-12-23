import qrcode
import barcode
from barcode.writer import ImageWriter

qr = qrcode.make("Sajida Tasnim")
qr.save("sajida_qr.png")

code = barcode.get(
    "code128",
    "1234567890",
    writer=ImageWriter()
)

code.save("sajida_barcode")

print("QR Code and Barcode Created")