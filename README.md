# 🔐 Caesar Cipher Tool

**DecodeLabs Cyber Security Industrial Training — Batch 2026 | Project 2: Basic Encryption & Decryption**

A Python implementation of the classic Caesar (shift) cipher, built to demonstrate the fundamental mechanics of symmetric encryption: transforming plaintext into ciphertext and reliably reversing the process using the same key.

---

## 📌 Overview

This project implements confidentiality through a **mono-alphabetic substitution cipher**. Each letter in the input is shifted by a fixed number of positions (the key) using modular arithmetic, so the alphabet "wraps around" after `Z`.

**Encryption:** `E(x) = (x + n) mod 26`
**Decryption:** `D(x) = (x - n) mod 26`

Where `x` is a letter's position in the alphabet (A=0 … Z=25) and `n` is the shift key. Because the same key both locks and unlocks the message, this is a **symmetric cipher**.

---

## ✨ Features

- **Encrypt** any text with a user-chosen shift key (1–25)
- **Decrypt** ciphertext back to the original plaintext
- **Case preservation** — uppercase stays uppercase, lowercase stays lowercase
- **Non-alphabetic characters untouched** — spaces, numbers, and punctuation pass through unchanged
- **Round-trip verification** — confirms that `decrypt(encrypt(text)) == text`
- **One file, two interfaces** — `caesar_cipher.py` merges the CLI and GUI, selectable with an `argparse` flag

---

## 🗂️ Project Structure

```
caesar-cipher-tool/
├── caesar_cipher.py        # Merged CLI + GUI application (argparse mode selection)
├── README.md                # This file
└── project_report.docx      # Detailed project report
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.7 or higher (Tkinter ships with standard Python on Windows/macOS; on Linux install via `sudo apt install python3-tk` if needed)

### Run the GUI (default)
```bash
python3 caesar_cipher.py
```

### Run the interactive CLI menu
```bash
python3 caesar_cipher.py --cli
```

### Run the GUI explicitly
```bash
python3 caesar_cipher.py --gui
```

### One-shot CLI usage (no interactive prompts)
```bash
python3 caesar_cipher.py --cli -e -t "Attack at Dawn!" -s 5   # encrypt
python3 caesar_cipher.py --cli -d -t "Fyyfhp fy Ifbs!" -s 5   # decrypt
```

### See all options
```bash
python3 caesar_cipher.py --help
```

---

## 🧠 How It Works

1. **Input** — Take the plaintext (or ciphertext) and the shift key `n`.
2. **Convert** — Each alphabetic character is converted to its ASCII value with `ord()`.
3. **Normalize** — Subtract the ASCII base (`65` for `A`, `97` for `a`) so the letter maps to `0–25`.
4. **Shift** — Add (encrypt) or subtract (decrypt) the key.
5. **Wrap** — Apply `% 26` so the result stays within the alphabet.
6. **Convert back** — Add the base back and convert to a character with `chr()`.
7. **Passthrough** — Anything that isn't a letter (spaces, digits, punctuation) is copied unchanged.

```python
def caesar_encrypt(text, shift):
    result = []
    for char in text:
        if char.isupper():
            result.append(chr((ord(char) - ord('A') + shift) % 26 + ord('A')))
        elif char.islower():
            result.append(chr((ord(char) - ord('a') + shift) % 26 + ord('a')))
        else:
            result.append(char)
    return ''.join(result)
```

---

## 🧪 Example

| Input | Shift | Output |
|---|---|---|
| `Hello, World! 123` | 3 | `Khoor, Zruog! 123` |
| `Attack at Dawn!` | 5 | `Fyyfhp fy Ifbs!` |

Decrypting either output with the same shift returns the original text exactly.

---

## ⚠️ Security Note

The Caesar cipher is a **teaching tool, not production-grade security**. It's vulnerable to:

- **Brute-force attacks** — only 25 possible keys, so every combination can be tried instantly
- **Frequency analysis** — the shift preserves the statistical shape of the English alphabet, so ciphertext letter frequencies still mirror common letters like E and T

Modern systems use algorithms like **AES-256**, which rely on confusion, diffusion, and much larger key spaces to resist these attacks. This project is the conceptual first step toward understanding that evolution.

---

## 🎯 Skills Demonstrated

- Encryption/decryption fundamentals
- Modular arithmetic in programming
- ASCII/character manipulation (`ord()`, `chr()`)
- Input validation and edge-case handling
- GUI development with Tkinter
- Clean, documented, testable Python code

---

## 👤 Author

**Abdirauf**
DecodeLabs Cyber Security Industrial Training, Batch 2026
GitHub: [abdulrauf-8](https://github.com/abdulrauf-8)

---

## 📄 License

This project was built for educational purposes as part of the DecodeLabs Cyber Security Industrial Training program.
