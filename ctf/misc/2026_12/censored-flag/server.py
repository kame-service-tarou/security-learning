from pathlib import Path
import re

def main():
    try:
        file_name = input("file name(e.g. hello.txt)> ").strip()
    except:
        return

    if not file_name:
        print("Error: No file name has been entered.")
        return

    base_dir = Path(__file__).resolve().parent
    path = (base_dir / file_name).resolve()

    if not path.is_relative_to(base_dir):
        print("Error: Do not path traversal attack!")
        return

    if not path.exists():
        print("Error: File dose not exist.")
        return

    with open(path, "r") as f:
        text = f.read()

    print(re.sub(r"Alpaca\{.+?\}", "Alpaca{*** dummy ***}", text))

if __name__ == "__main__":
    main() # Alpaca{REDACTED}
