# Caesar Cipher – Cryptography Lab

A beginner-friendly Python and Streamlit application for encrypting and decrypting text using the classical Caesar Cipher.

## Features
- Interactive web dashboard
- Encrypt and decrypt text with a custom shift value
- Uppercase and lowercase support
- Preserves spaces, numbers, and punctuation
- Handles negative and large shift values
- Session-only operation history
- Explanation of the algorithm and its limitations
- Automated unit tests

## Project structure
```text
Caesar-Cipher-Project/
├── app.py
├── caesar_cipher.py
├── test_cases.py
├── requirements.txt
├── README.md
└── sample_output.txt
```

## Requirements
- Python 3.9 or newer
- pip

## Setup on Windows (VS Code terminal)
Open this project folder in VS Code, then run:

```powershell
python -m pip install -r requirements.txt
```

Start the dashboard:

```powershell
python -m streamlit run app.py
```

Streamlit will print a local URL, usually `http://localhost:8501`. Open it in your browser.

## Run automated tests
```powershell
python -m unittest -v test_cases.py
```

## Example
- Input: `HELLO`
- Shift: `3`
- Encrypted output: `KHOOR`
- Decrypting `KHOOR` with shift `3` returns `HELLO`.

## Algorithm
For a letter represented by a number `x` from 0 to 25 and shift `k`:

Encryption: `E(x) = (x + k) mod 26`

Decryption: `D(x) = (x - k) mod 26`

## Security note
Caesar Cipher is a historical educational cipher, not secure modern encryption. It has only 26 possible shifts and should never be used to protect passwords, personal data, or confidential information.
