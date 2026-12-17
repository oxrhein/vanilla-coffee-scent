import os

# Short English room-scent recipe with exact quantities (gate: <=800 chars).
ENTRY = """Velvet Lobby: Vanilla-Coffee Room Scent
You need: 40 g whole roasted coffee beans, lightly cracked; 2 vanilla pods, split; 1 tsp dark brown sugar; 1 cinnamon stick; 2 strips orange peel (no pith); 1/4 tsp ground cardamom; 500 ml water.
1. Toast beans, sugar and cinnamon in a dry pan on low heat 4 minutes, shaking every 30 seconds, until glossy and nutty - never smoking.
2. Add water, vanilla pods and seeds, orange peel and cardamom; heat to 85C, just below a simmer.
3. Hold at 80-85C for 25 minutes, topping up 100 ml hot water at minute 15; lid ajar.
4. Strain into a bowl at the room's centre; reheat once tomorrow for a second hour of scent.
Scent: warm espresso softened by vanilla custard, a whisper of orange oil and spice - a five-star hotel lobby at breakfast, never bitter."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
