from pathlib import Path

TEXT = (
    "Mix 1c flour, 1T sugar, 2tsp baking powder, ½tsp salt, "
    "¾c buttermilk (4:3 flour:liquid), 1 egg, 2T brown butter; "
    "rest 10min, fry ¼c at 325°F till bubbles pop, edges set, "
    "flip once—nutty, crisp rims."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
