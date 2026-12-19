"""Kitchen Perfumery entry: writes one beginner DIY perfume recipe."""
from pathlib import Path

RECIPE = (
    "Midnight Cafe (inspired-by, 10g batch, ~15% oils)\n"
    "Weigh (0.01g scale): perfumer's alcohol 8.50g; vanilla absolute "
    "(10% in alcohol) 0.45g; coffee CO2 extract 0.30g; jasmine absolute "
    "(10%) 0.25g; orange blossom absolute (10%) 0.15g; pear accord 0.12g; "
    "patchouli oil 0.10g; cedarwood oil 0.08g; pink pepper oil 0.05g.\n"
    "Steps: 1) Add base notes (vanilla, patchouli, cedar) to a clean amber "
    "glass bottle. 2) Add heart (coffee, jasmine, orange blossom), swirl. "
    "3) Add top (pear, pink pepper), then alcohol. Cap, shake 30 seconds.\n"
    "Macerate 14 days in a dark cupboard, shaking daily; rest 48h more, "
    "then decant to a spray bottle. Coffee-vanilla leads, white flowers "
    "soften, pear and pink pepper sparkle on top, patchouli-cedar grounds.\n"
    "Safety: patch-test one drop inside the elbow, wait 24h; stop if itching "
    "or redness. Keep off broken skin and eyes; flammable, keep from flame "
    "and children. Diluted absolutes keep it beginner-safe; do not ingest."
)


def main() -> int:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
    print(RECIPE)
    print(len(RECIPE), "chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
