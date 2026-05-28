# Decimal Base Converter

A lightweight, dependency-free Python module that converts non-negative decimal integers into Binary (Base 2), Octal (Base 8), and Hexadecimal (Base 16) representations using core mathematical algorithms.

## Features

- **Binary Conversion (`dec_to_binary`):** Converts base-10 numbers to base-2 strings.
- **Octal Conversion (`dec_to_oct`):** Converts base-10 numbers to base-8 strings.
- **Hexadecimal Conversion (`dec_to_hex`):** Converts base-10 numbers to base-16 strings (uppercase).
- **Edge-Case Ready:** Properly handles `0` without returning empty strings or getting stuck in loops.
- **Pure Python:** Implemented using basic arithmetic operators (`%` and `//`) without relying on built-in conversion functions like `bin()`, `oct()`, or `hex()`.
