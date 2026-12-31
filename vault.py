# 🔐 `password-vault-cli`

A lightweight Python CLI utility for generating cryptographically secure passwords and evaluating password strength using Python's `secrets` module.

---

### `{ features }`

* **Cryptographic randomness:** Uses `secrets.choice()` instead of standard `random` for unpredictable password generation.
* **Custom length & character sets:** Supports configurable password lengths and optional special symbols.
* **Strength analyzer:** Evaluates existing passwords based on length, casing, digits, and symbol diversity.

---

### `{ how_to_run }`

1. Clone this repository:
   ```bash
   git clone https://github.com
   ```
2. Navigate to the project folder:
   ```bash
   cd password-vault-cli
   ```
3. Run the script in your terminal or VS Code:
   ```bash
   python vault.py
   ```
