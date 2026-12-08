"""jokeoff 58c79c87 - normalizes the one-sentence office joke into /output."""
import os
import os.path as osp

TAG = "onebug-12081220-joke"
CEILING = 199


def suck_up():
    here = osp.dirname(osp.abspath(__file__))
    with open(osp.join(here, "entry.txt"), encoding="utf-8") as fh:
        return " ".join(fh.read().split())


def pour(joke):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(folder, exist_ok=True)
    target = osp.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(joke[:CEILING] + "\n")
    return target


def main():
    joke = suck_up()
    if not joke:
        raise SystemExit("blank entry")
    if len(joke) > CEILING:
        raise SystemExit("joke over the 199-char gate: %d" % len(joke))
    print(TAG, len(joke), "chars ->", pour(joke))


if __name__ == "__main__":
    main()
