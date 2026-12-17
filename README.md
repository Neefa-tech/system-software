# URL lexer (Flex) and fallback

Files added:

- `url.l` — Flex lexer that prints recognized URLs.
- `test.txt` — sample input containing URLs.
- `url_fallback.py` — Python fallback that finds URLs if `flex` is unavailable.

Build & run (PowerShell):

1. If you have `flex` and a C compiler (gcc/MinGW):

```powershell
cd C:\miniprojects\sscd
flex url.l
gcc lex.yy.c -o url_scanner -lfl
.\url_scanner < test.txt
```

2. If `flex` is not installed (fallback):

```powershell
cd C:\miniprojects\sscd
type test.txt | python url_fallback.py
```
