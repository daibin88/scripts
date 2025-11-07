#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import sys


def modify_config_values(file_path, frame_h=None, frame_v=None, cm_mtd=None):
    """
    Modify configuration values in a TXT file
    
    :param file_path: Path to the TXT file to be modified
    :param frame_h: New value for FRAME_H configuration
    :param frame_v: New value for FRAME_V configuration
    :param cm_mtd: New value for CM_MTD configuration
    :return: None
    """
    try:
        # Read file content
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # Modify configuration values
        modified = False
        for i, line in enumerate(lines):
            stripped_line = line.strip()
            
            # Modify all configuration items containing FRAME_H
            if frame_h is not None and 'FRAME_H' in stripped_line:
                parts = stripped_line.split('=')
                if len(parts) == 2:
                    values = parts[1].strip().split(',')
                    if len(values) >= 3:
                        values[0] = str(frame_h)
                        lines[i] = f"{stripped_line.split('=')[0]}= {','.join(values)}\n"
                        modified = True
            
            # Modify all configuration items containing FRAME_V
            elif frame_v is not None and 'FRAME_V' in stripped_line:
                parts = stripped_line.split('=')
                if len(parts) == 2:
                    values = parts[1].strip().split(',')
                    if len(values) >= 3:
                        values[0] = str(frame_v)
                        lines[i] = f"{stripped_line.split('=')[0]}= {','.join(values)}\n"
                        modified = True
            
            # Modify all configuration items containing CM_MTD
            elif cm_mtd is not None and 'CM_MTD' in stripped_line:
                parts = stripped_line.split('=')
                if len(parts) == 2:
                    values = parts[1].strip().split(',')
                    if len(values) >= 3:
                        # Ensure value is within 0-4 range
                        clamped_value = max(0, min(4, int(cm_mtd)))
                        values[0] = str(clamped_value)
                        lines[i] = f"{stripped_line.split('=')[0]}= {','.join(values)}\n"
                        modified = True
        
        # Write back to file if modifications were made
        if modified:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.writelines(lines)
            print(f"Successfully modified file {file_path}")
        else:
            print(f"No configuration items found to modify or values unchanged")
            
    except FileNotFoundError:
        print(f"Error: File not found {file_path}")
        sys.exit(1)
    except Exception as e:
        print(f"Error processing file: {e}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description='Modify configuration values in a TXT file')
    parser.add_argument('file_path', help='Path to the TXT file to be modified')
    parser.add_argument('--frame-h', type=int, help='New value for FRAME_H configuration')
    parser.add_argument('--frame-v', type=int, help='New value for FRAME_V configuration')
    parser.add_argument('--cm-mtd', type=int, choices=range(0, 5), help='New value for CM_MTD configuration (0-4)')
    
    args = parser.parse_args()
    
    # Check if at least one modification parameter is provided
    if args.frame_h is None and args.frame_v is None and args.cm_mtd is None:
        print("Error: At least one modification parameter is required")
        parser.print_help()
        sys.exit(1)
    
    modify_config_values(args.file_path, args.frame_h, args.frame_v, args.cm_mtd)


if __name__ == '__main__':
    main()