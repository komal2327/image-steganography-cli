# Image Steganography CLI Tool

A command-line tool for hiding secret messages in images using the LSB (Least Significant Bit) steganography technique.

## Features
- Hide text messages in images
- Retrieve hidden messages from images
- Supports various image formats (PNG recommended for best results)
- Command-line interface for easy usage

## Requirements
- Python 3.x
- PIL (Pillow)
- NumPy

## Installation
```bash
pip install pillow numpy
```

## Usage

### Hide a message in an image:
```bash
python img_stego.py encode -i input_image.jpg -d "Your secret message" -o output_image.png
```

### Retrieve a hidden message:
```bash
python img_stego.py decode -i output_image.png
```

## Arguments
- `mode`: Either 'encode' or 'decode'
- `-i, --image`: Path to the input image file
- `-d, --data`: The secret message to hide (required for encode mode)
- `-o, --output`: Output image path (required for encode mode)

## Example
```bash
# Hide a message
python img_stego.py encode -i original.jpg -d "Hello, World!" -o secret.png

# Retrieve the message
python img_stego.py decode -i secret.png
```