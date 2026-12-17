import os

# Wholesome headline shape: two automations, then the human habit survives.
TEXT = "By 2030 the bus will drive itself and the fridge will shop itself, and I'll still pat my pockets three times for keys I'm already holding."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
