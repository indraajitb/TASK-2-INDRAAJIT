# Project 2 - Basic Encryption & Decryption 🔒

**DecodeLabs Cyber Security | Industrial Training Kit | Batch 2026**

---

## Overview

This project is part of my Cyber Security internship at DecodeLabs.  
The goal was to understand how data confidentiality works by implementing a classic Caesar Cipher — one of the oldest and most fundamental encryption algorithms.

---

## What It Does

- Encrypts any text using a user-defined shift key
- Decrypts previously encrypted text back to the original
- Includes a full demo mode — shows original, encrypted, and decrypted output side by side
- Handles uppercase, lowercase, spaces, numbers, and symbols correctly

---

## How the Caesar Cipher Works

Each letter in the message is shifted by a fixed number (the key) in the alphabet.

**Encryption Formula:**
```
E(x) = (x + n) % 26
```

**Decryption Formula:**
```
D(x) = (x - n) % 26
```

Where `x` = character position, `n` = shift key

**Example with shift = 3:**
```
A → D
B → E
Hello → Khoor
```

---

## How to Run

```bash
python caesar_cipher.py
```

**Menu Options:**
```
1. Encrypt a message
2. Decrypt a message
3. Show full demo (encrypt + decrypt)
4. Quit
```

**Sample Output (Demo Mode):**
```
=======================================================
  Original Text  : Hello World
  Encrypted Text : Khoor Zruog
  Decrypted Text : Hello World
=======================================================
```

---

## Key Skills Learned

- Encryption concepts and cryptographic thinking
- ASCII values and character manipulation in Python (`ord()`, `chr()`)
- Modular arithmetic for alphabet wrapping
- Logic building — implementing math as working code
- Data protection basics

---

## Limitations of Caesar Cipher

| Weakness | Reason |
|----------|--------|
| Only 25 possible keys | Easy to brute force |
| Pattern preservation | Frequency analysis can crack it |

This is why modern systems use AES-256 — but understanding Caesar Cipher is the foundation of learning how encryption works.

---

## Python Functions Used

| Function | Purpose |
|----------|---------|
| `ord(char)` | Converts character to ASCII integer |
| `chr(num)` | Converts integer back to character |
| `% 26` | Wraps around the alphabet (modular arithmetic) |

---

*This project is part of the DecodeLabs Industrial Training Program — Batch 2026.*
