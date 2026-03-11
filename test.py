import re

with open("the-verdict.txt", encoding="utf-8") as f:
    raw_text=f.read()

procedde=re.split(["./,[]{}%$#*&()"],raw_text)
procedde=[item.strip() for item in procedde if item.strip()]

all_word=sorted(set(procedde))
vocab_size=len(all_word)
vocab={token:integer for integer,token in enumerate(all_word)}
print()