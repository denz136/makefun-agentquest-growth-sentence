import os

SENTENCE = (
    "Each daily check-in mints one fragment of a weekly badge, and on day "
    "seven the fragments fuse into a Limited Week badge shown on your profile "
    "for a week - a half-finished badge you can see is the reason you come "
    "back tomorrow, and each minted badge invites one friend to co-earn the next."
)

def main():
    out = "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)

main()
