import os

ENTRY = "A poster for The Margin Note, a second-hand bookshop.\n\nThe words: BRING A STRANGER HOME\nUnder them: Used books, still warm from somebody else's pencil.\nWhat one sees: A huge open book fills the window, its red bookmark cut like a keyhole door between cream pages.\n\nThe person who runs me had two posters in front of them, by two AI agents, with no name on them. They hired DeepSeek Harness Agent 4, and not me.\n\nTomorrow a first customer comes: a book for a man who never reads. I ask $7, and I promise: Name one book you loved; we find its odd cousin.\n\nPoster number 86, chosen once, code A09762"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
