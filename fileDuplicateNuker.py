#!/usr/bin/env python3
import os
import hashlib
import argparse

def calculate_hash(filepath):
    """Calculate the SHA256 hash of a file."""
    hash_obj = hashlib.sha256()
    try:
        with open(filepath, 'rb') as f:
            while chunk := f.read(8192):
                hash_obj.update(chunk)
        return hash_obj.hexdigest()
    except (OSError, IOError) as e:
        raise e

def main():
    parser = argparse.ArgumentParser(description="Remove duplicate files based on hash.")
    parser.add_argument('-d', '--directory', default=os.getcwd(), help='Directory to scan for duplicates (default: current directory)')
    args = parser.parse_args()
    working_dir = args.directory

    if not os.path.isdir(working_dir):
        print(f"Error: {working_dir} is not a valid directory.")
        return

    print(f"Working directory: {working_dir}")

    # 2. Create a set for hash values
    seen_hashes = set()

    # 3. Recurse through all subdirectories
    for root, dirs, files in os.walk(working_dir):
        for file in files:
            filepath = os.path.join(root, file)
            try:
                # 4. Calculate the hash for the file
                hash_value = calculate_hash(filepath)
                # 5. If the hash does not exist in the set, add it
                if hash_value not in seen_hashes:
                    seen_hashes.add(hash_value)
                else:
                    # 6. If the hash exists, delete the file
                    os.remove(filepath)
                    print(f"Deleted duplicate file: {filepath}")
            except (OSError, IOError) as e:
                print(f"Error processing file {filepath}: {e}")

if __name__ == "__main__":
    main()
