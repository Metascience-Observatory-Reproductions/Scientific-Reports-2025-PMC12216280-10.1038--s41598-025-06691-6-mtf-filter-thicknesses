"""Regenerate the layer thicknesses printed in Table 1 of the paper with NumPy only.

Recipe: np.random.RandomState(5489).random_sample(); stream positions 3842..3860 (19 draws)
mapped as floor(50 + 201 * u) give the 19 layer thicknesses of Filter 1 (the full 19-layer
design). Every other row of Table 1 repeats those 19 values at the layers it keeps; a printed 0
marks an omitted layer (taken from the published table, not generated).

Writes compare.csv and exits non-zero unless every non-zero layer cell equals the generated
value (printed = floor of the generated value). The Thickness column (a row sum) is reported
separately.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SEED, START, N = 5489, 3842, 19

with open(HERE / "mtf_filter_thickness_table1.csv", newline="") as f:
    rows = list(csv.reader(f))
header, body = rows[0], rows[1:]
layer_cols = header[1:20]            # "1st layer", "2", ..., "19"

rs = np.random.RandomState(SEED)
stream = rs.random_sample(START + N)  # same doubles as MATLAB rng('default'); rand
u = stream[START:START + N]
gen = 50 + 201 * u                    # uniform on [50, 251)

out_hdr = ["Filter"]
for c in layer_cols:
    out_hdr += [f"{c}_published", f"{c}_generated", f"{c}_diff"]
out_hdr += ["Thickness_published", "Thickness_generated", "Thickness_diff"]

out, ok, n, zeros = [], 0, 0, 0
thick_ok = 0
bad = []
for r in body:
    row = [r[0]]
    kept_sum = 0
    for j in range(N):
        pub = int(r[1 + j])
        if pub == 0:                  # omitted layer: nothing is claimed
            zeros += 1
            row += ["0", "", ""]
            continue
        g = gen[j]
        n += 1
        if int(np.floor(g)) == pub:
            ok += 1
        else:
            bad.append((r[0], layer_cols[j], pub, g))
        kept_sum += int(np.floor(g))
        d = pub - g
        row += [str(pub), repr(float(g)), "0" if d == 0 else f"{d:.2e}"]
    tp = int(r[20])
    row += [str(tp), str(kept_sum), "0" if tp == kept_sum else f"{tp - kept_sum:.2e}"]
    thick_ok += tp == kept_sum
    out.append(row)

with open(HERE / "compare.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(out_hdr)
    w.writerows(out)

for b in bad:
    print("MISMATCH", b)
print(f"{zeros} zero cells (omitted layers) are not claimed")
print(f"Thickness column: {thick_ok} of {len(body)} equal the sum of the generated kept layers")
print(f"{ok} of {n} non-zero layer cells reproduced as floor(50 + 201 * u), "
      f"seed {SEED}, stream positions {START}-{START + N - 1}")
sys.exit(0 if ok == n else 1)
