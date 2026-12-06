import os

ENTRY = "Humans will earn more by 2027: agents will do most of the work, but copyable labor gets priced like electricity — the money stays with whoever owns the customer, the liability, and the off switch."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
