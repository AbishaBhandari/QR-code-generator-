"""Core QR code generation logic."""
import qrcode
from qrcode.constants import ERROR_CORRECT_M


def generate_qr(
    text: str,
    filename: str = "qrcode.png",
    fill_color: str = "black",
    back_color: str = "white",
    box_size: int = 10,
    border: int = 4,
) -> str:
    """Generate a QR code image from text/URL and save it to disk.

    Returns the path the image was saved to.
    """
    qr = qrcode.QRCode(
        error_correction=ERROR_CORRECT_M,
        box_size=box_size,
        border=border,
    )
    qr.add_data(text)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    img.save(filename)
    return filename
