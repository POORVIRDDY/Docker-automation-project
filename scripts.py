import os
import re
import socket
import subprocess
from collections import Counter

DATA_DIR = "/home/data"
OUT_PATH = "/home/data/output/result.txt"

IF_FILE = os.path.join(DATA_DIR, "IF.txt")
ARU_FILE = os.path.join(DATA_DIR, "AlwaysRememberUsThisWay.txt")

def read_text(path: str) -> str:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

def tokens_normal(text: str) -> list[str]:
    text = text.lower()
    text = re.sub(r"[^a-z']+", " ", text)
    raw = text.split()
    return [t.strip("'") for t in raw if t.strip("'")]

def tokens_split_contractions(text: str) -> list[str]:
    text = text.lower()
    text = re.sub(r"[^a-z']+", " ", text)
    text = text.replace("'", " ")
    return [t for t in text.split() if t]

def top_n(counter: Counter, n: int = 3) -> list[tuple[str, int]]:
    return sorted(counter.items(), key=lambda x: (-x[1], x[0]))[:n]

def get_container_ip() -> str:
    try:
        ip = subprocess.check_output(["hostname", "-i"], text=True).strip()
        if ip:
            return ip.split()[0]
    except Exception:
        pass
    try:
        return socket.gethostbyname(socket.gethostname())
    except Exception:
        return "UNKNOWN"

def main():
    if_text = read_text(IF_FILE)
    aru_text = read_text(ARU_FILE)

    if_tokens = tokens_normal(if_text)
    aru_tokens_normal = tokens_normal(aru_text)

    if_total = len(if_tokens)
    aru_total = len(aru_tokens_normal)
    grand_total = if_total + aru_total

    if_top3 = top_n(Counter(if_tokens), 3)

    aru_tokens_split = tokens_split_contractions(aru_text)
    aru_top3_split = top_n(Counter(aru_tokens_split), 3)

    ip_addr = get_container_ip()

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)

    lines = []
    lines.append("Word Count Results\n")
    lines.append(f"IF.txt total words: {if_total}")
    lines.append(f"AlwaysRememberUsThisWay.txt total words: {aru_total}")
    lines.append(f"Grand total words (both files): {grand_total}\n")

    lines.append("Top 3 most frequent words in IF.txt (normal tokenization):")
    for w, c in if_top3:
        lines.append(f"  {w}: {c}")
    lines.append("")

    lines.append("Top 3 most frequent words in AlwaysRememberUsThisWay.txt (contractions split):")
    for w, c in aru_top3_split:
        lines.append(f"  {w}: {c}")
    lines.append("")

    lines.append(f"IP address (container runtime): {ip_addr}")

    output_text = "\n".join(lines) + "\n"

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(output_text)

    print(output_text, end="")

if __name__ == "__main__":
    main()
