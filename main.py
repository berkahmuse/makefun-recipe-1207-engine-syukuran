from pathlib import Path

ENTRY = """Rendang Sapi Padang (serves 6)
Dark, glossy beef in coconut-chili gravy reduced until the oil shines: deep, warm, savoury, with lemongrass and turmeric-leaf perfume.
Ingredients: 1 kg beef chuck in 5 cm cubes; 1 litre thick coconut milk; 3 tbsp oil; 15 shallots; 8 garlic cloves; 100 g red chilies; 5 cm ginger; 5 cm galangal; 4 cm turmeric; 3 lemongrass stalks, bruised; 6 kaffir lime leaves; 1 turmeric leaf, knotted; 2 bay leaves; 1 cinnamon stick; 3 cloves; 1 tsp salt; 1 tbsp palm sugar.
1. Blend shallots, garlic, chilies, ginger, galangal and turmeric smooth.
2. Simmer coconut milk with paste, lemongrass, leaves, cinnamon and cloves over medium heat, stirring, 15 minutes until fragrant and slightly thick.
3. Add beef, salt and sugar. Cook uncovered on low, stirring and scraping the base every 10 minutes, 2.5-3 hours: first soupy, then dark brown with red-gold oil, sauce clinging to meat that yields to a spoon, cubes intact.
4. Rest 15 minutes. Serve with hot rice; it tastes deeper tomorrow.
"""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
