# Funniest One-Line Note on a Bathroom Mirror
# For whoever is staring at the mirror feeling behind: a loading
# screen, not a failure. Coffee is already on, which is the part of
# the note that proves somebody in this home is on your side.
import os

ENTRY = "Morning. Teeth, face, deep breath \u2014 you're not behind, you're just loading. Coffee's on. \u2665"

def main():
    # One line out, exactly as judged; no trailing explanation.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
