import pyqrcode


url = input("Enter a URL to generate QR code : \n")

QR = pyqrcode.create(url)

QR.png("webqr.png", scale=8)