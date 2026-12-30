# python-hash-cracker
A Python CLI dictionary hash cracker supporting MD5, SHA-1, SHA-256, and SHA-512
# Python Dictionary Hash Cracker

A lightweight command-line hash cracker written in Python using only the standard library (`argparse`, `hashlib`, `pathlib`).

## Supported Algorithms
- `md5`
- `sha1`
- `sha256`
- `sha512`

## Usage
```bash
python3 hash_cracker.py -t <target_hash> -a sha256 -w wordlist.txt
Example
Bash
printf "admin\npassword123\nletmein\n" > wordlist.txt
TARGET=$(printf "password123" | sha256sum | awk '{print $1}')
python3 hash_cracker.py -t "$TARGET" -a sha256 -w wordlist.txt
Disclaimer
This tool is created strictly for educational purposes and authorized security testing labs.


3. **Commit changes** kar ke save kar dein.

### 2. Profile Pin Aur Links Check Karein
* Apni GitHub profile (`[github.com/ayeshashakeel4715-oss](https://github.com/ayeshashakeel4715-oss)`) par jayein aur **Customize your pins** se `wireshark` aur `python-hash-cracker` dono ko pin kar lein.
* Apne LinkedIn (`[https://pk.linkedin.com/in/ayesha-shakeel-206000430](https://pk.linkedin.com/in/ayesha-shakeel-206000430)`) aur CV mein GitHub link add karein.

### 3. Agla Step: Internship Outreach
Ab aap entry-level **Cybersecurity / Application Security / SOC Intern** roles ke liye apply karna shuru kar sakti hain—chahein to main aap ke liye LinkedIn post ya recruiter message ka draft bana doon?
