import argparse
import hashlib
import sys
from pathlib import Path

SUPPORTED_ALGORITHMS = ("md5", "sha1", "sha256", "sha512")


def hash_candidate(candidate: str, algorithm: str) -> str:
    hasher = hashlib.new(algorithm)
    hasher.update(candidate.encode("utf-8"))
    return hasher.hexdigest().lower()


def crack_hash(target_hash: str, algorithm: str, wordlist_path: Path) -> str | None:
    normalized_target = target_hash.strip().lower()
    with wordlist_path.open("r", encoding="utf-8", errors="ignore") as handle:
        for line_num, raw_line in enumerate(handle, start=1):
            candidate = raw_line.rstrip("\r\n")
            if not candidate:
                continue
            if hash_candidate(candidate, algorithm) == normalized_target:
                print(f"[+] Match found on line {line_num}")
                return candidate
    return None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Basic dictionary hash cracker")
    parser.add_argument("-t", "--target", required=True, help="Target hex digest")
    parser.add_argument(
        "-a",
        "--algorithm",
        required=True,
        choices=SUPPORTED_ALGORITHMS,
        help="Hash algorithm (md5, sha1, sha256, sha512)",
    )
    parser.add_argument("-w", "--wordlist", required=True, type=Path, help="Path to wordlist file")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not args.wordlist.is_file():
        print(f"[!] Wordlist not found: {args.wordlist}", file=sys.stderr)
        return 1

    match = crack_hash(args.target, args.algorithm, args.wordlist)
    if match is not None:
        print(f"[+] Password: {match}")
        return 0

    print("[-] Hash not found in wordlist.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
