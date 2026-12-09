import qrcode
from pathlib import Path


file = Path("urls1.txt")

with file.open("r") as f:
    for line in f:
        line = line.strip()
        prefix = line.replace("https://","")
        if prefix.endswith(".com"):
            suffix = prefix.replace(".com", "")
            qr_image = qrcode.make(suffix)

            qr_image.save(f"{suffix}_qrcode.png")
        elif prefix.endswith(".org"):
            suffix = prefix.replace(".org", "")
            qr_image = qrcode.make(suffix)
            qr_image.save(f"{suffix}_qrcode.png")


