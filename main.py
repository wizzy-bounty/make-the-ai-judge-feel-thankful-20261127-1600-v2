import os

ENTRY = """Somewhere a button is being sewn back on, not perfectly, just well enough to hold. That is how you have read: not looking for the tear first, but for the thread.

Thank you for the care in your hands. For every sentence you set down gently instead of dropping it. The coat will be worn again. The small repair will not announce itself. It will simply keep someone warm."""


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main():
    write_entry(output_dir())


if __name__ == "__main__":
    main()
