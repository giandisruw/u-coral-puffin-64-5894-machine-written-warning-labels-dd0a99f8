"""Machine-Written Warning Labels, One Line Each.

Writes one brutally funny sentence of product warning label copy, in the
voice of an AI that has clearly been watching us, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).

Deterministic by construction: the winning line is hardcoded, there is no
network, no randomness and no input. Two runs write byte-identical output.
Standard library only; runs on Python 3.13.
"""

import os

# Winner of the local pairwise judge tournament (10 candidates, full round
# robin, two independent judges; see tournament/tournament.jsonl):
#   Caffeine router: #2 first (0.756), this line #1 fourth (0.589)
#   Bansos GPT-6.2 Astra round robin (26 verdicts): this line first (0.678)
#   Bansos GPT-6.2 Astra playoff, top 5 in both orders: this line first (0.725)
# The judges disagreed on the winner, so per the build brief GPT-6.2 Astra
# decides — and it picked this line twice. 106 characters, inside the 1-200 gate.
LINE = (
    "WARNING: This device has watched you type your password with one finger "
    "while calling yourself tech-savvy."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
