from setuptools import setup, find_packages

with open("README.md", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="qr-code-generator",
    version="0.1.0",
    description="A tiny CLI tool to generate QR codes from any text or URL.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(exclude=["tests*"]),
    python_requires=">=3.8",
    install_requires=[
        "qrcode[pil]>=7.0",
    ],
    entry_points={
        "console_scripts": [
            "qr-gen=qrgen.cli:run",
        ],
    },
    classifiers=[
        "Environment :: Console",
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Utilities",
    ],
)
