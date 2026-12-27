# Python and Qt Designer exercises

Small programs with a graphical interface. I wrote them in 2025, in my final year of secondary school in Tunisia, to practise Python and Qt Designer. A few small mistakes were corrected in December 2026. The windows are in French.

![The sentence encryption program](screenshots/sentence-encryption.png)

| Program | What it does |
|---|---|
| [sentence-encryption](sentence-encryption) | Encrypts a sentence. Each letter of the first word moves 1 place in the alphabet, each letter of the second word moves 2 places, and so on. |
| [rotation-mirror](rotation-mirror) | Encrypts a short word. Each letter moves 13 places, then the word is written backwards. |
| [semiprime-checker](semiprime-checker) | Checks if a number is the product of two prime numbers. |
| [smooth-number-checker](smooth-number-checker) | Checks if the largest prime factor of a number is not bigger than its square root. |
| [distinct-digits-checker](distinct-digits-checker) | Checks if all the digits of a number are different. |

## How to run

1. Install Python 3, then PyQt5: `pip install PyQt5`
2. Open the folder of a program and run its Python file, for example:

```
cd sentence-encryption
python cryptage.py
```

## Next steps

- Put the two encryption programs in one window
- Add a Decrypt button
- Translate the windows into English
