from pathlib import Path
import re

RECIPE = """Jade Mist Iced Matcha Latte

Ingredients (all weighed in grams):
- 3 g ceremonial matcha powder (sifted)
- 45 g warm water (76 C)
- 140 g cold milk (4 C)
- 12 g maple syrup
- 100 g ice cubes
Total: 300 g

Steps:
1. Sift 3 g matcha into a dry bowl to remove any clumps.
2. Pour 45 g warm water (76 C) over the matcha and whisk briskly in a W-motion for 15 seconds until a fine jade foam forms.
3. Add 12 g maple syrup to a tall glass, then drop in 100 g ice cubes.
4. Pour 140 g cold milk over the ice and syrup.
5. Slowly pour the whisked matcha over the back of a spoon onto the milk so a deep emerald layer floats cleanly above the pale ivory base.

Tip: Whisk in a tight W-motion with 76 C water, never boiling, so the matcha stays bright green and velvety instead of turning dull and bitter."""


def validate_recipe(text: str) -> None:
    if len(text) >= 1400:
        raise ValueError(f"Recipe too long: {len(text)} chars (must be < 1400)")

    lowered = text.lower()
    for unit in ("ml", "mls", "cup", "cups", "tbsp", "tbsps", "tsp", "tsps", "oz"):
        if re.search(rf"\b{re.escape(unit)}\b", lowered):
            raise ValueError(f"Forbidden non-gram unit found: {unit}")
    for url_token in ("http://", "https://", "www."):
        if url_token in lowered:
            raise ValueError(f"Forbidden URL token found: {url_token}")

    ingredient_grams = [
        int(m.group(1))
        for m in re.finditer(r"^- (\d+) g\b", text, flags=re.MULTILINE)
    ]
    total_match = re.search(r"^Total: (\d+) g$", text, flags=re.MULTILINE)
    if not ingredient_grams or not total_match:
        raise ValueError("Missing ingredient gram lines or Total line")

    stated_total = int(total_match.group(1))
    if sum(ingredient_grams) != stated_total:
        raise ValueError(
            f"Ingredient sum {sum(ingredient_grams)} g != stated total {stated_total} g"
        )


def main() -> None:
    validate_recipe(RECIPE)
    print(RECIPE)

    output_dir = Path("/output")
    if output_dir.is_dir():
        try:
            (output_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    main()
