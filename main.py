import os

TEXT = "Humans win in 2027 - because when the agent's $50,000 mistake lands at 2 a.m., the human who answers the phone bills $500 just to pick up."


def main():
    if not 1 <= len(TEXT) <= 280:
        raise SystemExit("entry must be 1-280 chars")
    if not TEXT.strip() or "\n" in TEXT:
        raise SystemExit("entry must be one non-blank line")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
