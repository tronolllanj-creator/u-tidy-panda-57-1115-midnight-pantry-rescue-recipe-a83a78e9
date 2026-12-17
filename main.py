import os

CARD = """Sesame-Soy Crisp Rice (10m, 1 serving)

Ingredients:
- 1 cup cooked cold white rice
- 1 tbsp neutral oil
- 1 tbsp soy sauce
- 1 tsp toasted sesame oil
- 1 tbsp chili crisp
- 1 scallion, thinly sliced

Steps:
1. Heat oil in a small skillet over medium-high until shimmering.
2. Press cold rice firmly into an even layer. Do not stir for 4 minutes until the bottom is deeply golden and crisp.
3. In a small bowl, whisk soy sauce, sesame oil, and chili crisp.
4. Flip the rice crust in sections. Pour the sauce directly into the hot pan around the edges.
5. Toss for 1 minute as the sauce reduces and glazes the grains.
6. Top with sliced scallions.

Pro Tip: Cold, dry leftover rice is mandatory; freshly cooked warm rice holds too much moisture and will steam instead of fry.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir}{os.sep}entry.txt"
    content = CARD + "\n"
    if not (1 <= len(content) <= 1000 and content.strip()):
        raise ValueError("Invalid card length or content")
    with open(out_path, "w", encoding="ascii") as f:
        f.write(content)
    print(f"{out_path} ({len(content)} chars)")

if __name__ == "__main__":
    main()
""
