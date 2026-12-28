# Write a concise grilled cheese recipe entry to /output/entry.txt.
from pathlib import Path


def main():
    fragments = [
        "Butter outsides of 2 sourdough slices (or mayo); ",
        "fill to edges with 60g grated cheddar + 30g mozzarella; ",
        "low heat 3 min a side, press, rest 1 min; ",
        "trick: grated cheese melts before crust burns.",
    ]
    entry = "".join(fragments)
    assert 1 <= len(entry) <= 200, len(entry)

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
