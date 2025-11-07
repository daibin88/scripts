#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import csv
import os

def hex_to_rgb(hex_color):
    """
    Convert a hex color string to RGB components.
    The hex string is in the format 'RRGGBB' where:
    - R component is in the lowest bits (bits 0-7)
    - G component is in the middle bits (bits 8-15)
    - B component is in the highest bits (bits 16-23)
    
    :param hex_color: Hex color string (e.g., 'f0c607')
    :return: Tuple of (R, G, B) values
    """
    # Convert hex to integer
    hex_value = int(hex_color, 16)
    
    # Extract components
    # R is in the lowest 8 bits
    r = hex_value & 0xFF
    # G is in the middle 8 bits
    g = (hex_value >> 8) & 0xFF
    # B is in the highest 8 bits
    b = (hex_value >> 16) & 0xFF
    
    return r, g, b

def process_hex_file(input_file, output_file):
    """
    Process a file containing hex color values and convert them to RGB components.
    
    :param input_file: Path to the input file containing hex color values
    :param output_file: Path to the output CSV file
    """
    # Read hex values from input file
    with open(input_file, 'r') as f:
        hex_values = [line.strip() for line in f if line.strip()]
    
    # Convert hex values to RGB and save to CSV
    with open(output_file, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        # Write header
        writer.writerow(['R', 'G', 'B'])
        
        # Process each hex value
        for hex_value in hex_values:
            try:
                r, g, b = hex_to_rgb(hex_value)
                writer.writerow([r, g, b])
                print(f"{hex_value} -> R:{r:3d} G:{g:3d} B:{b:3d}")
            except ValueError as e:
                print(f"Error processing {hex_value}: {e}")
                writer.writerow(['Error', 'Error', 'Error'])
    
    print(f"\nConverted {len(hex_values)} colors and saved to {output_file}")

def main():
    # Ensure we're in the correct directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    input_file = 'data/enc_data/5_in_test.txt'
    output_file = 'data/enc_data/rgb_output_1.csv'
    
    process_hex_file(input_file, output_file)

if __name__ == '__main__':
    main()