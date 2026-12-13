# Enigma Simulator - Phase 1

## About the Project

This project is a simple Enigma simulator written in Python.
It can encrypt and decrypt messages using three rotors,
a plugboard and a reflector.

## Requirements

- Python 3.10 or newer
- No extra libraries are needed.

## Files

- enigma.py - Main Enigma simulator
- classical_ciphers.py - Caesar, Substitution and Vigenere ciphers
- enigma_starter_simplified.py - Copy of the completed simulator for public tests
- test_enigma_public_simplified.py - Public tests
- test_enigma_student.py - Additional tests

## How to Run

Open the terminal in the Phase1 folder and run:

```bash
python3 enigma.py
```

Enter the starting positions, plugboard pairs and message.

## Example

```text
Starting windows: AAA
Plugboard pairs: (leave empty)
Message: HELLOWORLD
Output: ILBDAAMTAZ
Final windows: AAK
```

## How to Decrypt

Restart the program and use the same starting positions
and plugboard pairs. Enter the encrypted message to get
the original letters back.

## How to Run Tests

```bash
python3 -m doctest -v enigma.py
python3 -m unittest -v test_enigma_public_simplified.py
python3 -m unittest -v test_enigma_student.py
```

## Limitations

- All ring settings are fixed at A.
- The program only processes English letters A-Z.
- Spaces, numbers and punctuation are removed.
- The plugboard supports up to 10 pairs.
- The program runs in the terminal.