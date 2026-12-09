# Friday 5 PM Hotfix — the sharpest one-line commit message.
# Writes one git commit subject to /output/entry.txt: what broke (Friday's
# 5 PM deploy took production down) and that it is fixed (reverted, prod is
# back), with the weekend saved as the payoff for the hour itself.
import os
import shutil

MESSAGE = "hotfix: revert Friday's 5 PM deploy; prod is back, weekend saved."

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def main():
    # Create the output directory if it is missing, but never remove it:
    # the grader mounts it as a volume, so only its contents are cleared,
    # one entry at a time, before the new line is written.
    os.makedirs(OUT_DIR, exist_ok=True)
    for name in os.listdir(OUT_DIR):
        path = os.path.join(OUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(OUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(MESSAGE)
    print(MESSAGE)


if __name__ == "__main__":
    main()
