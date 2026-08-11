# 🔲 QR Code Generator

A tiny command-line tool that turns any text or URL into a QR code image — instantly, from your terminal.

## Contents

- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Options](#options)
- [Project structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)

## Features

🔲 **Instant generation**
Turn any text or URL into a scannable QR code with one command.

🎨 **Customizable colors**
Set your own foreground and background colors.

📏 **Adjustable size**
Control box size and border thickness to fit your use case.

📦 **Tiny footprint**
One small dependency (`qrcode`), everything else is stdlib.

## Installation

```bash
git clone https://github.com/yourusername/qr-code-generator.git
cd qr-code-generator
pip install .
```

This installs a `qr-gen` command on your PATH.

## Usage

Generate a QR code from a URL:

```bash
qr-gen "https://github.com"
```

This saves `qrcode.png` in your current folder.

Choose a custom filename:

```bash
qr-gen "https://github.com" -o my_link.png
```

Encode plain text instead of a URL:

```bash
qr-gen "Happy Birthday!" -o birthday.png
```

Customize the colors:

```bash
qr-gen "https://github.com" --fill-color purple --back-color white -o colorful.png
```
