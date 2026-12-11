# hash-type-detector

Python CLI tool to detect common hash types and generate MD5 hashes.

## Features

- Detects common hash formats by length, character set, and prefix: MD5/NTLM, SHA-1, SHA-256, SHA-512, bcrypt
- Generates MD5 hashes from text
- Input validation with clear error messages
- Unit tests with pytest

## Requirements

- Python 3.9+
- No external dependencies (pytest only for running tests)

## Usage

Detect a hash type:

~~~bash
python3 hashtool.py --detect 5d41402abc4b2a76b9719d911017c592
# Possible types: MD5, NTLM
~~~

Generate an MD5 hash:

~~~bash
python3 hashtool.py --md5 hello
# 5d41402abc4b2a76b9719d911017c592
~~~

Error handling:

~~~bash
python3 hashtool.py --detect ""
# Error: Empty input
~~~

## How it works

Detection is based on regular expressions that match the length, character set, and prefix of the input (for example `$2b$` for bcrypt).

MD5 and NTLM hashes share the same format (32 hex characters), so the tool reports both as possible types instead of guessing. Detection gives candidates, not a guarantee.

## Running tests

~~~bash
python3 -m pytest -v
~~~

## Project structure

~~~
hash-type-detector/
├── hashtool.py
├── tests/
│   └── test_hashtool.py
├── .gitignore
└── README.md
~~~

## Disclaimer

This tool is for educational purposes and authorized security work only.

## Author

fsis21
