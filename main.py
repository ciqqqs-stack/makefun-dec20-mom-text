import os

ENTRY = 'HELLO THIS IS MOM I AM INSIDE THE PHONE NOW. DO NOT PANIC. YOUR FATHER IS HERE TOO (he is standing next to me)'

assert ENTRY.strip() and "\n" not in ENTRY, "entry must be a single line"
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as fh:
    fh.write(ENTRY)
print(f"mom's text ready: {len(ENTRY)} chars written to {path}")
