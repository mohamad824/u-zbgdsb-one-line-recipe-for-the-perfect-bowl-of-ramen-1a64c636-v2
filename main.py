from pathlib import Path

ENTRY = "Simmer 800ml pork-chicken broth with 2cm ginger 20min; whisk in tare 2tbsp soy,1tbsp miso,1tsp sesame; cook thin noodles 90s; top with chashu, scallion, corn; trick: crack raw egg into hot broth and swirl."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8", newline="")
