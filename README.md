# 🔐 Password Strength Checker & Generator

A professional command-line tool to evaluate password strength and generate secure passwords. Built with Python, it features a beautiful, color-coded interface with detailed feedback and analysis.

## ✨ Features

- **Password Analysis**: Evaluates strength based on length, complexity, and character variety.
- **Detailed Feedback**: Provides actionable recommendations to improve password security.
- **Secure Generator**: Creates strong, random passwords with customizable criteria.
- **Visual Interface**: Color-coded output, progress bars, and emojis for a modern CLI experience.
- **Customizable Rules**: Define your own security standards (minimum length, special chars, etc.).

## 🚀 Installation

No external dependencies required! Just ensure you have Python 3.6+ installed.

```bash
git clone https://github.com/JoaquinCar/password_strength_checker.git
cd password_strength_checker
```

## 📖 Usage

The tool has two main commands: `check` and `generate`.

### 1. Check Password Strength

Analyze a password against security criteria.

**Basic Usage:**
```bash
python main.py check "YourPassword123"
```

**Output Example:**
```text
  🔐 ANÁLISIS DE CONTRASEÑA
════════════════════════════════════════════════════════════

Password: Yo*************23 (15 caracteres)
Fortaleza: 🟡 MEDIA
Puntaje:   [███████████████░░░░░░░░░░░░░░░] 5.5/10

📊 Composición:
  ✓ Mayúsculas: 2
  ✓ Minúsculas: 10
  ✓ Números:    3
  ✗ Símbolos:   0

💡 Recomendaciones:
  • Faltan caracteres especiales. Se recomiendan al menos 2.
  • La contraseña es un poco corta. Se recomiendan 16+.
```

**Custom Rules:**
You can define the "standard" for a strong password using flags:
- `-l`, `--min-length`: Minimum length (default: 16)
- `-U`, `--min-upper`: Minimum uppercase letters (default: 2)
- `-L`, `--min-lower`: Minimum lowercase letters (default: 2)
- `-d`, `--min-digits`: Minimum digits (default: 2)
- `-s`, `--min-special`: Minimum special characters (default: 2)

```bash
# Check against stricter rules
python main.py check "MyPass" -l 20 -s 4
```

### 2. Generate Secure Passwords

Create a random, secure password.

**Basic Usage:**
```bash
python main.py generate
```

**Options:**
- `-l`, `--length`: Length of the password (default: 16)
- `--no-symbols`: Generate alphanumeric password only (no special chars)
- `--show-strength`: Analyze the generated password immediately

**Examples:**

Generate a 20-character password:
```bash
python main.py generate -l 20
```

Generate an alphanumeric password and check its strength:
```bash
python main.py generate --no-symbols --show-strength
```

## 🛠️ Project Structure

- `main.py`: Entry point and CLI argument parsing.
- `checker.py`: Logic for scoring and evaluating passwords.
- `generator.py`: Logic for creating random secure passwords.
- `utils.py`: Helper functions for UI, colors, and formatting.

## 📝 License

This project is open source and available under the MIT License.
