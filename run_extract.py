from extractor.text_extract import extract_text
import sys

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python run_extract.py path/to/file.pdf")
        sys.exit(1)

    path = sys.argv[1]
    text = extract_text(path)

    print("------ FIRST 1000 CHARACTERS ------")
    print(text[:1000])
    print("------ FULL LENGTH:", len(text), "characters ------")
