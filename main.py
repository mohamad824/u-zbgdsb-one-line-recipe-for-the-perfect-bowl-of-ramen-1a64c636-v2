from pathlib import Path

ENTRY = "Simmer 800ml chicken-pork broth with 2cm ginger for 20min; tare 2tbsp soy, 1tbsp miso, 1tsp sesame; boil thin noodles 90s; top with chashu, egg, scallion; trick: pour 1tsp hot chili oil over egg."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8", newline="")
