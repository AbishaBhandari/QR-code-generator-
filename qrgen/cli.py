"""Command-line entry point for the QR code generator."""
import argparse
import sys

from .core import generate_qr


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        prog="qr-gen",
        description="Generate a QR code image from any text or URL.",
    )
    parser.add_argument("text", help="Text or URL to encode")
    parser.add_argument(
        "-o", "--output", default="qrcode.png",
        help="Output filename (default: qrcode.png)",
    )
    parser.add_argument(
        "--fill-color", default="black",
        help="Foreground color of the QR code (default: black)",
    )
    parser.add_argument(
        "--back-color", default="white",
        help="Background color of the QR code (default: white)",
    )
    parser.add_argument(
        "--box-size", type=int, default=10,
        help="Size of each QR code box in pixels (default: 10)",
    )
    parser.add_argument(
        "--border", type=int, default=4,
        help="Border thickness in boxes (default: 4)",
    )
    return parser.parse_args(argv)


def run():
    args = parse_args()
    try:
        path = generate_qr(
            text=args.text,
            filename=args.output,
            fill_color=args.fill_color,
            back_color=args.back_color,
            box_size=args.box_size,
            border=args.border,
        )
    except Exception as exc:  # noqa: BLE001 - surface any encoding/IO error clearly
        print(f"Error generating QR code: {exc}", file=sys.stderr)
        sys.exit(1)

    print(f"✅ QR code saved to {path}")


if __name__ == "__main__":
    run()
