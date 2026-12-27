# Password Checker

Tells whether a password is **weak**, **medium** or **strong**, and gives tips.

## Run the program

Python 3.8 or newer, nothing to install.

```bash
python3 password_checker.py
```

On Windows: `python password_checker.py`.

The input is hidden: nothing appears while you type, which is normal. Preferably use a real terminal, because some editors handle hidden input badly.

## How the code works

The `evaluate()` function checks four criteria:

| Criterion | How it is tested |
|---|---|
| Length | `len(password)` |
| Digit | `c.isdigit()` |
| Uppercase letter | `c.isupper()` |
| Symbol | not a letter, not a digit, not a space |

`any(...)` returns `True` as soon as **one** character meets the condition.

Each criterion met gives 1 point (length counts from 8 characters).

| Level | Condition |
|---|---|
| Weak | fewer than 8 characters, or 2 points at most |
| Medium | 3 points, or 4 points with fewer than 12 characters |
| Strong | 4 points and at least 12 characters |

`main()` reads the password with `getpass`, then shows the level and the tips. The password is neither saved nor sent anywhere.

## Known limitation

The program only looks at the form. `Password123!` is rated "Strong" although it is very easy to guess. Possible improvement: reject passwords found in a list of common passwords.
