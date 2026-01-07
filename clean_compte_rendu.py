import os
import re

script_dir = os.path.dirname(__file__)
in_path = os.path.join(script_dir, "compte_rendu_final.txt")
out_path = os.path.join(script_dir, "compte_rendu_final_clean.txt")

if not os.path.exists(in_path):
    print(f"Fichier source introuvable: {in_path}")
    raise SystemExit(1)

with open(in_path, "r", encoding="utf-8") as f:
    raw = f.read()

# Normalize line endings
raw = raw.replace('\r\n', '\n').replace('\r', '\n')

# Split into lines and process wrapping
lines = [ln.rstrip() for ln in raw.split('\n')]

clean_lines = []
prev = ""

for ln in lines:
    if not ln:
        # empty line -> keep single blank line
        if prev != "":
            clean_lines.append("")
            prev = ""
        continue

    # remove multiple spaces
    ln = re.sub(r"\s+", " ", ln).strip()

    if not clean_lines:
        clean_lines.append(ln)
        prev = ln
        continue

    # if previous ends with hyphen -> join removing hyphen (word break)
    if prev.endswith('-'):
        clean_lines[-1] = clean_lines[-1][:-1] + ln
        prev = clean_lines[-1]
        continue

    # if previous ends with sentence punctuation -> new line (paragraph/sentence end)
    if re.search(r"[\.\!\?:]$", prev):
        clean_lines.append(ln)
        prev = ln
        continue

    # if current line starts with lowercase -> likely continuation -> join
    if re.match(r"^[a-zàâçéèêëîïôûùüÿñæœ]", ln):
        clean_lines[-1] = clean_lines[-1] + ' ' + ln
        prev = clean_lines[-1]
        continue

    # if previous short and current starts lowercase or not capitalized -> join
    if len(prev) < 60 and re.match(r"^[a-z0-9(\[\-]", ln, re.IGNORECASE):
        clean_lines[-1] = clean_lines[-1] + ' ' + ln
        prev = clean_lines[-1]
        continue

    # default: keep as new line
    clean_lines.append(ln)
    prev = ln

# Join paragraphs with single blank line between them
out_text = []
for i, ln in enumerate(clean_lines):
    out_text.append(ln)

out = "\n\n".join(out_text)

with open(out_path, "w", encoding="utf-8") as f:
    f.write(out)

print(f"Nettoyage terminé -> {out_path}")
