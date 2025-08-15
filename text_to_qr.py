import sys
import qrcode
import argparse
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers.pil import (
    RoundedModuleDrawer,
    CircleModuleDrawer
)




# Parse command line arguments
parser = argparse.ArgumentParser(description='Convert text or URL to a QR code image.')
parser.add_argument('input', help='Text or URL to encode as QR code')
parser.add_argument('-o', '--output', default='qrcode.png', help='Output image file name (default: qrcode.png)')
args = parser.parse_args()

# Generate QR code
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10, #pixels each “box” of the QR code is
    border=4, #how many boxes thick the border should be
)
qr.add_data(args.input)
qr.make(fit=True)

img = qr.make_image(
    fill_color="black",
    back_color="white",
    image_factory=StyledPilImage,
    module_drawer=CircleModuleDrawer(),
    eye_drawer=RoundedModuleDrawer(),
    embedded_image_path='wedding-ring.png'
)
img.save(args.output)

print(f"QR code saved to {args.output}")
