#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import os
from PIL import Image

def crop_images(input_folder, output_folder, x, y, width, height):
    """
    Crop all BMP images in the input folder and save them to the output folder.
    
    :param input_folder: Path to the folder containing BMP images
    :param output_folder: Path to the folder where cropped images will be saved
    :param x: X coordinate of the top-left corner of the crop area
    :param y: Y coordinate of the top-left corner of the crop area
    :param width: Width of the crop area
    :param height: Height of the crop area
    """
    # Create output folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)
    
    # Get all BMP files from input folder
    bmp_files = [f for f in os.listdir(input_folder) if f.lower().endswith('.bmp')]
    
    if not bmp_files:
        print(f"No BMP files found in {input_folder}")
        return
    
    print(f"Found {len(bmp_files)} BMP files in {input_folder}")
    
    # Process each BMP file
    for bmp_file in bmp_files:
        try:
            # Open image
            input_path = os.path.join(input_folder, bmp_file)
            img = Image.open(input_path)
            
            # Define crop box
            crop_box = (x, y, x + width, y + height)
            
            # Crop image
            cropped_img = img.crop(crop_box)
            
            # Save cropped image
            output_path = os.path.join(output_folder, bmp_file)
            cropped_img.save(output_path, 'BMP')
            
            print(f"Cropped {bmp_file} -> {output_path}")
        except Exception as e:
            print(f"Error processing {bmp_file}: {e}")
    
    print(f"\nProcessed {len(bmp_files)} images. Results saved to {output_folder}")

def main():
    parser = argparse.ArgumentParser(description='Crop BMP images from a folder')
    parser.add_argument('input_folder', help='Input folder containing BMP images')
    parser.add_argument('output_folder', help='Output folder for cropped images')
    parser.add_argument('x', type=int, help='X coordinate of crop area')
    parser.add_argument('y', type=int, help='Y coordinate of crop area')
    parser.add_argument('width', type=int, help='Width of crop area')
    parser.add_argument('height', type=int, help='Height of crop area')
    
    args = parser.parse_args()
    
    # Check if input folder exists
    if not os.path.exists(args.input_folder):
        print(f"Error: Input folder '{args.input_folder}' does not exist")
        return
    
    # Crop images
    crop_images(args.input_folder, args.output_folder, args.x, args.y, args.width, args.height)

if __name__ == '__main__':
    main()