# Password-generator

A simple Python command-line tool that generates random passwords using uppercase letters, lowercase letters, and digits.

## Features

- Generates cryptographically random-looking passwords using Python's `random` module
- User-defined password length
- Input validation (rejects non-numeric input and lengths ≤ 0)
- Clean, minimal command-line interface

## Requirements

- Python 3.x (no external dependencies — uses only the standard library)

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/random-password-generator.git
cd random-password-generator
```

## Usage

Run the script:

```bash
python password_generator.py
```

You'll be prompted to enter the desired password length:

```
========================================
      RANDOM PASSWORD GENERATOR
========================================
Enter password length: 12

Generated Password:
aB3dE9fGhJ2k
```

## How It Works

1. The `generate_password(length)` function builds a character pool from uppercase letters, lowercase letters, and digits (`string.ascii_letters + string.digits`).
2. It randomly selects characters from this pool, one at a time, to build a password of the requested length.
3. The `main()` function handles user input, validates it, and displays the generated password.

## Example

| Input Length | Example Output      |
|---------------|---------------------|
| 8             | `X7pQz2Lm`           |
| 16            | `aT9kR3wPz1QeY6vN`   |

## Notes

- This generator uses Python's `random` module, which is **not cryptographically secure**. For security-sensitive applications (e.g., generating passwords for real accounts), consider using the [`secrets`](https://docs.python.org/3/library/secrets.html) module instead.

## Possible Improvements

- Add support for special characters/symbols
- Use the `secrets` module for cryptographic security
- Add command-line arguments (e.g., `--length`, `--symbols`) instead of interactive prompts
- Add an option to exclude ambiguous characters (like `0`, `O`, `l`, `1`)

## License

This project is open source and available under the [MIT License](LICENSE).
