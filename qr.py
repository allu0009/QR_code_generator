import qrcode
from pyzbar.pyzbar import decode
from PIL import Image

# Create first QR code
myqr = qrcode.make("https://www.apple.com/in/store?afid=p240%7Cgo~cmp-11116556120~adg-179254536873~ad-758844117495_kwd-10778630~dev-c~ext-~prd-~mca-~nt-search&cid=aos-in-kwgo-brand--")
myqr.save("myqr.png") 

# Create second QR code
myqr1 = qrcode.make("https://livetechindia.com/about-us/")
myqr1.save("myqr1.png") 

# Decode the QR code
decoded_data = decode(Image.open("myqr.png"))
if decoded_data:
    print("Decoded content:", decoded_data[0].data.decode("utf-8"))
    
else:
    print("No QR code found.")