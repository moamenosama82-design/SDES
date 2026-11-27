# Simplified DES (S-DES) — Python & Java

An educational implementation of the **Simplified Data Encryption Standard (S-DES)** symmetric-key block cipher in both **Python** and **Java**.

## Overview
This repository provides two implementations of S-DES (8-bit plaintext/ciphertext blocks with a 10-bit key) to demonstrate key schedule generation, Feistel rounds, S-box substitutions, and permutation steps across two programming languages.

## Key Features
- **10-Bit Key Schedule:** Permutations `P10` and `P8` with circular left shifts (`LS-1` / `LS-2`) to generate subkeys `K1` and `K2`.
- **Initial & Inverse Permutations (`IP` / `IP⁻¹`):** Bit-level reordering of 8-bit blocks.
- **Feistel Round Function (`f_k`):** Expansion/permutation (`E/P`), XOR operations, `S0` and `S1` substitution boxes, and `P4` permutation, followed by the `SW` switch.
- **Dual Implementations:** Separate **Python** and **Java** versions inside the same repository.

## Technologies Used
- **Languages:** Python 3.x & Java (JDK 8+)
- **Concepts:** Symmetric Cryptography, Simplified DES (S-DES), Feistel Cipher, Bitwise Operations

## How to Run

### Python Version
```bash
git clone [https://github.com/moamenosama82-design/SDES.git](https://github.com/moamenosama82-design/SDES.git)
cd SDES
python sdes.py

Java Version
git clone [https://github.com/moamenosama82-design/SDES.git](https://github.com/moamenosama82-design/SDES.git)
cd SDES
javac *.java
java SDES

Security Note
S-DES is designed strictly for learning and academic demonstration purposes and is not intended for real-world cryptographic security.
