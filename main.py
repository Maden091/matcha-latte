import os
import re
from pathlib import Path

RECIPE = """Crisp Spoon-Pour Iced Matcha (300g)

Ingredients:
- 3g ceremonial matcha, sifted
- 40g warm water (75C)
- 145g cold milk
- 12g simple syrup
- 100g ice cubes

Steps:
1. Whisk 3g matcha with 40g warm water (75C) until smooth and foamy.
2. In a tall glass, stir 145g cold milk and 12g simple syrup, then add 100g ice.
3. Hold a cold spoon upside down over the ice and pour the matcha slowly over its back so a bright green layer floats cleanly on top."""


def write_output(text: str) -> None:
    """Write entry.txt to MAKEFUN_OUTPUT_DIR or /output if the directory exists."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target_dir = Path(output_dir) if output_dir else Path("/output")
    if not target_dir.is_dir():
        return
    try:
        (target_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass


def validate_recipe(text: str) -> None:
    """Verify gram-only measurements, no forbidden units, and <= 600 chars."""
    if len(text) > 600:
        raise ValueError(f"Recipe exceeds 600 chars: {len(text)}")
    if not re.search(r"\d+g\b", text):
        raise ValueError("Recipe must include gram measurements")
    forbidden = re.search(r"\b(ml|cups?|tbsp|tsp)\b", text, re.IGNORECASE)
    if forbidden:
        raise ValueError(f"Forbidden non-gram unit found: {forbidden.group(0)}")


def main() -> None:
    validate_recipe(RECIPE)
    print(RECIPE)
    write_output(RECIPE)


if __name__ == "__main__":
    main()
