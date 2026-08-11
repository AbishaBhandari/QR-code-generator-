"""qrgen: a tiny CLI tool to generate QR codes from text or URLs."""
from .core import generate_qr
from .cli import run

__all__ = ["generate_qr", "run"]
__version__ = "0.1.0"
