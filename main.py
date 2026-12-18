import os

ENTRY = (
    "Meet Late, But Documented, the app that writes your late-to-work excuse "
    "before your boss finishes typing 'where are you?' Slide the boss-tone "
    "dial from apologetic to unshakeable, sync live traffic and weather so "
    "your alibi matches the map your boss can check, then send in one tap: 'Sorry — the 7:42 "
    "from Maplewood is stuck behind 40 unicyclists rehearsing for Founder's "
    "Day; ETA 9:15.' Every excuse is logged by boss, so you never repeat one. "
    "Download tonight; tomorrow arrives pre-explained."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
