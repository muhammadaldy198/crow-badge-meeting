import os
from pathlib import Path

# The badge worked; its owner was a bird.


LINE = "Sorry I'm late—a crow stole my badge, tapped in first, and is now attending my meeting."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
