# 🔐 Password Generator (Python)

This is a command-line **Password Generator** written in Python that ensures secure and customizable password creation with the following features:

- Ensures **minimum password length of 8**
- Guarantees inclusion of all character types:
  - ✅ Lowercase letters
  - ✅ Uppercase letters
  - ✅ Digits (0–9)
  - ✅ Symbols (punctuation)
- Random distribution of character types for strong entropy
- Final password is **shuffled** for additional randomness

---

## 🚀 How It Works

When you run the script, it:
1. Prompts the user to enter a desired password length.
2. Validates that the length is **at least 8** characters.
3. Randomly determines:
   - `1–2` digits
   - `1–2` symbols
   - Remaining from 5 reserved characters for uppercase letters
4. Fills the **rest of the password** with lowercase letters.
5. Combines all selected characters and shuffles them.
6. Returns a strong, unpredictable password.

---

## 🧠 Password Composition Logic

Let `N` be the total password length.

```python
lowerCaseLetters = N - 5
digitCount        = random.randint(1, 2)
symbolCount       = random.randint(1, 2)
upperCaseCount    = 5 - digitCount - symbolCount
```
- This logic ensures at least one of each: digit, symbol, uppercase.
- Remaining characters are filled with lowercase letters (N - 5).
- The number 5 is used as a guaranteed character mix base.

---
## 📝 Sample Input/Output

Enter length of password atlest 8: <br>
12 <br>
Generated Password: aZ!9qjeruCvx <br>
