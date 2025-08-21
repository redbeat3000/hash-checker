import hashlib
import argparse
import os

def hash_file(filename, algorithm="sha256", chunk_size=8192):
    """Generate hash for a file."""
    if not os.path.isfile(filename):
        raise FileNotFoundError(f"File not found: {filename}")

    if algorithm not in hashlib.algorithms_available:
        raise ValueError(f"Unsupported algorithm: {algorithm}")

    hasher = hashlib.new(algorithm)
    with open(filename, "rb") as f:
        while chunk := f.read(chunk_size):
            hasher.update(chunk)
    return hasher.hexdigest()

def main():
    parser = argparse.ArgumentParser(description="🔐 File Hash Checker")
    parser.add_argument("file", help="Path to the file")
    parser.add_argument("-a", "--algorithm", default="sha256",
                        choices=["md5", "sha1", "sha256"],
                        help="Hash algorithm")
    parser.add_argument("-c", "--compare", help="Compare to known hash")

    args = parser.parse_args()

    try:
        file_hash = hash_file(args.file, args.algorithm)
        print(f"[+] {args.algorithm.upper()} hash: {file_hash}")

        if args.compare:
            if file_hash.lower() == args.compare.lower():
                print("✅ Hash matches!")
            else:
                print("❌ Hash does not match.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
