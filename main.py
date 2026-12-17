import os

LINE = "You said audit our supply chain, so I installed a 9-minute-old trust-checker, no avatar, 3 downloads. Two were mine."

def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
