import os

LINE = "★☆☆☆☆ At twenty I pulled an all-nighter and felt fine; at thirty I slept wrong and filed a complaint with my own spine."


def check_line(line: str) -> None:
    if not line:
        raise SystemExit("entry gate: LINE is empty")
    if not isinstance(line, str):
        raise SystemExit("entry gate: LINE is not a string")
    if not (1 <= len(line) <= 160):
        raise SystemExit(f"entry gate: LINE is {len(line)} chars, must be 1-160")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        raise SystemExit("entry gate: LINE is not valid UTF-8")


check_line(LINE)

# Self-check gate (added after first write): competition.yaml caps the
# review at 25 words; verify the word count, then re-read entry.txt and
# confirm the written bytes are exactly LINE.
words = LINE.split()
if len(words) > 25:
    raise SystemExit(f"entry gate: LINE is {len(words)} words, must be at most 25")
if not LINE.strip():
    raise SystemExit("entry gate: LINE is only whitespace")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

with open("/output/entry.txt", encoding="utf-8") as f:
    written = f.read()
if written != LINE:
    raise SystemExit("entry gate: entry.txt does not match LINE after write")
print(f"ok: entry.txt written and verified ({len(LINE)} chars, {len(words)} words)")
