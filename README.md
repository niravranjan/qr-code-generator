# QR Code Generator

A simple command-line Python tool to generate QR codes from any text or URL. Supports custom filenames and lets you generate multiple QR codes in a single session.

## Features

- Generate QR codes from any text or URL
- Custom filename for each QR code
- Interactive loop — generate multiple QR codes without restarting the script
- Input validation (handles empty input gracefully)

## Demo

![Sample QR Code](Open-Linkedin.png)

## Requirements

- Python 3.x
- qrcode library
- Pillow (PIL)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/niravranjan/qr-code-generator.git
cd qr-code-generator
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the script:
```bash
python qr_basic.py
```

You'll be prompted to:
1. Enter the text or URL you want to encode
2. Enter a filename for the QR code (without extension)
3. Choose whether to generate another QR code

The generated QR code will be saved as a `.png` file in the same directory.

## Example
Enter the text or URL for QR code: https://github.com/niravranjan
Enter a name for this QR code (without .png): my_github
QR code generated successfully! Saved as my_github.png
Do you want to generate another QR code? (yes/no): no
Alright, exiting the program. Thanks for using QR Generator!
## Tech Stack

- Python
- [qrcode](https://pypi.org/project/qrcode/) library
- Pillow (image processing)

## Author

Nirav Ranjan
- GitHub: [@niravranjan](https://github.com/niravranjan)

## License

This project is open source and available under the MIT License.
