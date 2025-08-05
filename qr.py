import qrcode

url = "https://early-detection-of-diabetes-j99szcujmugwlbgcocvrzz.streamlit.app/"

# Generate QR code
qr = qrcode.make(url)

# Save as an image file
qr.save("diabetes_repo_qr.png")
