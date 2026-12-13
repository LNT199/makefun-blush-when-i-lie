import os

ENTRY = "Thirty-eight years in, this model still blushes when I lie, so my mother interrogates me across the dinner table, watching my ears. ★★☆☆☆"


def output_path():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if target.endswith(".txt"):
        return target
    return os.path.join(target, "entry.txt")


def main():
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")
    print(f"Words: {len(ENTRY.split())}")


if __name__ == "__main__":
    main()
