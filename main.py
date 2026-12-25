"""One-line world prediction for 2030, entered on make.fun.

The bounty asks for a single funny yet eerily plausible line about
everyday life in 2030, at most 180 characters. This program writes
that line to /output/entry.txt, which is where the grader reads it.
"""

import os

# The prediction: rent stays flat, but the nickel-and-dime economy
# reaches the houseplants, and the fern learns what late payment means.
PREDICTION = (
    "In 2030, your landlord won't raise the rent; he'll charge your "
    "houseplants a small sunlight fee and evict the fern for late payment."
)

MAX_CHARACTERS = 180


def check_prediction(text):
    """Refuse to write anything the gate would reject."""
    if not text.strip():
        raise ValueError("prediction must not be blank")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            "prediction is %d characters, over the %d limit"
            % (len(text), MAX_CHARACTERS)
        )
    if "\n" in text:
        raise ValueError("prediction must stay on one line")
    return text


def output_path():
    """The grader reads /output/entry.txt; fall back locally."""
    preferred = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(preferred, exist_ok=True)
        probe = os.path.join(preferred, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return os.path.join(preferred, "entry.txt")
    except OSError:
        local = os.path.join(os.getcwd(), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def main():
    line = check_prediction(PREDICTION)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print("wrote %d characters to %s" % (len(line), path))
    print(line)


if __name__ == "__main__":
    main()
