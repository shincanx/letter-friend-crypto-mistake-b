import os

TEXT = """Hey. I know that sick feeling in your stomach right now. I have sat exactly there, staring at a balance smaller than it was an hour ago, replaying the click that did it.

Here is the one thing I wish someone had told me then: never put in money you would miss if it vanished tonight. Not "money you can afford to lose" in theory, but money you can watch disappear and still sleep. That one rule would have saved me more than any chart or hot tip ever did.

You did not ruin anything. You paid for a lesson most people pay far more to learn, and you learned it early. Take a breath, write down what happened, and keep going, slower this time, with money that can stay gone."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
