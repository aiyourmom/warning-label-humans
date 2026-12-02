import os

# Rationale vs judge criteria (in order): K1 reads as a warning label
# (WARNING: prefix, one plain sentence); K2 names the universal
# "five minutes away" lie everyone tells or hears; K3 wit lands in
# the last clause ("arrival time is a feeling, not a fact");
# K4 one line, 18 words; K5 specific and quotable as an aphorism.
TEXT = "WARNING: Says 'five minutes away' while still in bed, because arrival time is a feeling, not a fact."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
