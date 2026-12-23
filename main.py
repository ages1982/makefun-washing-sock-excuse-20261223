import os
ENTRY = 'I kept the blue-striped sock because you left coins rattling in my drum for a year and called the spin cycle a diet—consider it rent, paid in cotton.'
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass
print(ENTRY)
# v2: final after draft review against the brief (one line <=160 chars, washing machine first-person excuse for eating one sock, petty specific grudge, punchline back half); 149 characters, within the 160-character gate.
