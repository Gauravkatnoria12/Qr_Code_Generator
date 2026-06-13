import os
import qrcode

data = "Gaurav Katnoria"
file_path = "E:\\qr"

# Ensure the output directory exists
os.makedirs(os.path.dirname(file_path), exist_ok=True)

# High density usually implies high error correction (H)
qr = qrcode.QRCode(
    version=None, # auto-fit
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)

qr.add_data(data)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save("img.png")

print(f"Generated high-density QR code for: {data}")
print(f"Saved to: {file_path}")
