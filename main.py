import os

LINE = "My code doesn't have bugs; it has undocumented plot twists that only appear in production, in front of the client, on a Friday."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

# Entry for the make.fun bounty: The One-Liner Room: Funniest Programmer Joke (final)
