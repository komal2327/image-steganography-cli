#!/usr/bin/env python3
import argparse
from PIL import Image
import numpy as np

def encode_data(image_path, data, output_path):
    """Encode secret data into the image."""
    # Open the image
    img = Image.open(image_path)
    # Convert to RGB if image is in a different mode
    if img.mode != 'RGB':
        img = img.convert('RGB')
    # Convert image to numpy array
    img_array = np.array(img)
    
    # Convert data to binary
    binary_data = ''.join(format(ord(i), '08b') for i in data)
    binary_data += '0' * 8  # Add delimiter for end of data
    
    data_index = 0
    # Flatten the array to make it easier to iterate
    flat_img = img_array.reshape(-1)
    
    # Check if image can hold the data
    if len(binary_data) > len(flat_img):
        raise ValueError("Data too large to hide in image")
    
    # Encode the data
    for i in range(len(binary_data)):
        # Get the pixel value
        pixel = int(flat_img[i])
        # Clear the least significant bit
        pixel = pixel & ~1
        # Set the least significant bit to the data bit
        pixel = pixel | int(binary_data[i])
        flat_img[i] = np.uint8(pixel)
    
    # Reshape the array back to original dimensions
    encoded_img_array = flat_img.reshape(img_array.shape)
    
    # Create new image from numpy array
    encoded_img = Image.fromarray(encoded_img_array)
    # Save the image
    encoded_img.save(output_path)
    print(f"Data successfully hidden in {output_path}")

def decode_data(image_path):
    """Decode hidden data from the image."""
    # Open the image
    img = Image.open(image_path)
    # Convert to RGB if image is in a different mode
    if img.mode != 'RGB':
        img = img.convert('RGB')
    # Convert image to numpy array
    img_array = np.array(img)
    
    # Flatten the array
    flat_img = img_array.reshape(-1)
    
    # Extract the LSB of each pixel
    binary_data = ''
    for pixel in flat_img:
        binary_data += str(pixel & 1)
    
    # Convert binary to string
    decoded_data = ''
    for i in range(0, len(binary_data), 8):
        byte = binary_data[i:i+8]
        if byte == '00000000':  # Check for delimiter
            break
        decoded_data += chr(int(byte, 2))
    
    return decoded_data

def main():
    parser = argparse.ArgumentParser(description='Image Steganography Tool')
    parser.add_argument('mode', choices=['encode', 'decode'], help='Mode of operation')
    parser.add_argument('-i', '--image', required=True, help='Path to the image file')
    parser.add_argument('-d', '--data', help='Data to hide (required for encode mode)')
    parser.add_argument('-o', '--output', help='Output image path (required for encode mode)')
    
    args = parser.parse_args()
    
    if args.mode == 'encode':
        if not args.data or not args.output:
            parser.error('encode mode requires --data and --output arguments')
        try:
            encode_data(args.image, args.data, args.output)
        except Exception as e:
            print(f"Error encoding data: {str(e)}")
    
    elif args.mode == 'decode':
        try:
            decoded_data = decode_data(args.image)
            print(f"Decoded data: {decoded_data}")
        except Exception as e:
            print(f"Error decoding data: {str(e)}")

if __name__ == '__main__':
    main()