# Formula Parsing Rules
1. Check `braces_balanced` on every extracted LaTeX expression.
2. Use safe `ast` whitelist for arithmetic verification (never `eval()`).
