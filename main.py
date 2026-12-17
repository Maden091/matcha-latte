import os
from pathlib import Path

RECIPE_TITLE = "Two-Stage Velvet Iced Matcha Latte (300 g)"
TARGET_TOTAL_GRAMS = 300.0

INGREDIENTS = [
    ("Ceremonial-grade matcha powder (sifted)", 3.5),
    ("Filtered water at 76 C (15 g bloom + 30 g whisk)", 45.0),
    ("Chilled barista oat milk (4 C)", 140.0),
    ("Cane sugar syrup (1:1 by weight)", 11.4),
    ("Fine sea salt (measured pinch)", 0.1),
    ("Large clear ice cubes (30-40 g each)", 100.0),
]


def validate_ingredients() -> float:
    """Verify all ingredient weights are positive and sum to TARGET_TOTAL_GRAMS."""
    for name, grams in INGREDIENTS:
        if grams <= 0:
            raise ValueError(f"Ingredient {name!r} must have positive gram weight, got {grams}")
    total = round(sum(grams for _, grams in INGREDIENTS), 4)
    if abs(total - TARGET_TOTAL_GRAMS) > 1e-9:
        raise ValueError(f"Total grams {total} != target {TARGET_TOTAL_GRAMS}")
    return total


def build_recipe_text() -> str:
    """Build the complete iced matcha latte recipe in grams."""
    total_grams = validate_ingredients()
    lines = [
        RECIPE_TITLE,
        "=" * len(RECIPE_TITLE),
        "",
        f"Ingredients (all in grams, total {total_grams:.1f} g):",
    ]
    for name, grams in INGREDIENTS:
        lines.append(f"- {grams:>5.1f} g  {name}")

    lines.extend(
        [
            "",
            "Steps:",
            "1. Sift 3.5 g matcha into a dry, pre-warmed chawan (matcha bowl) to remove clumps.",
            "2. Stage 1 (Bloom): Pour 15.0 g of 76 C water over the matcha. Whisk gently in a",
            "   zig-zag motion with a chasen until it forms a smooth, glossy paste.",
            "3. Stage 2 (Aerate): Add the remaining 30.0 g of 76 C water and 0.1 g fine sea salt.",
            "   Whisk briskly in a W/M motion for 15 seconds until a tight micro-foam forms.",
            "4. Layer the glass: Place 100.0 g of large ice cubes in a chilled glass first.",
            "   Pour in 11.4 g cane sugar syrup, followed by 140.0 g chilled barista oat milk.",
            "5. Spoon-pour finish: Hold a chilled metal spoon just above the milk surface and",
            "   slowly pour the 76 C matcha concentrate over the back of the spoon so it",
            "   cools on contact without melting the ice.",
            "6. Stir gently twice before drinking.",
            "",
            "Tasting Notes:",
            "- Balanced umami and sweet grassiness from 3.5 g matcha, zero harsh bitterness",
            "  thanks to 76 C two-stage whisking.",
            "- Creamy, neutral body from barista oat milk that never masks matcha aroma.",
            "- 0.1 g sea salt sharpens sweetness and lengthens the clean finish without",
            "  tasting salty.",
        ]
    )
    return "\n".join(lines) + "\n"


def write_output_file(text: str) -> None:
    """Write recipe text to MAKEFUN_OUTPUT_DIR/entry.txt or /output/entry.txt if present."""
    output_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir_env:
        out_dir = Path(output_dir_env)
    elif Path("/output").is_dir():
        out_dir = Path("/output")
    else:
        return

    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    except OSError:
        pass


def main() -> int:
    recipe = build_recipe_text()
    print(recipe, end="")
    write_output_file(recipe)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
