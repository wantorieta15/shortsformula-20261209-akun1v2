import os


ENTRY = (
    "HOOK 0-2s alarm 06:00, bal+$12.40; VO 'AI farmed overnight-"
    "one move lost $120.' LOOP which move? CAPS 1-word Anton,yellow "
    "$/time,lower-3rd. 2-8s 02:00/03:30/05:00; 8-14s 'Blackout' -$120; "
    "14-22s 'Retry' +$80; 22-30s bal+tomorrow? TOOLS GPT/EL 1.1x/"
    "CapCut 9:16. SERIES same alarm."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
