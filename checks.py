"""Consistency checks on Table 1 that need no generator (except check 6, which uses NumPy only
to show how close the generated values lie to integer boundaries).

Check 8 compares with the open-access 2022 paper's Supplementary Table S1 if
sources/kim2022_MOESM1.docx is present (PMC8904474 file 41598_2022_8037_MOESM1_ESM.docx).
"""
import csv
import math
import re
import zipfile
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.reader(open(HERE / "mtf_filter_thickness_table1.csv", newline="")))
names = [r[0] for r in rows[1:]]
M = np.array([[int(v) for v in r[1:20]] for r in rows[1:]])
tot = np.array([int(r[20]) for r in rows[1:]])
ref = M[0]

print("1. Filter 1 is the full 19-layer design (no zero); sum =", ref.sum(), "; layers:", ref.tolist())

# 2. every non-zero cell repeats Filter 1's value in the same layer
nz = M != 0
same = (M[nz] == np.broadcast_to(ref, M.shape)[nz]).sum()
print(f"2. {int(same)} of {int(nz.sum())} non-zero cells equal Filter 1's value in the same layer;"
      f" {int((~nz).sum())} cells are 0 (omitted layer)")

# 3. Thickness column vs row sums
sums = M.sum(1)
diff = [(names[i], int(sums[i]), int(tot[i])) for i in range(36) if sums[i] != tot[i]]
print(f"3. Thickness column equals the row sum in {36 - len(diff)} of 36 rows; differences "
      f"(filter, row sum, printed): {diff}")
twins = [names[i] for i in range(36) if tot[i] == 2156]
print("   rows printing 2156:", twins)

# 4. footnote: maximum 2651, minimum 1755, average 2143
print(f"4. footnote 'maximum: 2651, minimum: 1755, average: 2143'; printed column max {tot.max()}, "
      f"min {tot.min()}, mean {tot.mean():.2f}; row-sum max {sums.max()}, min {sums.min()}, "
      f"mean {sums.mean():.2f}")

# 5. omission pattern
om = ~nz
cnt = Counter(om.sum(1).tolist())
masks = {tuple(r) for r in om.tolist()}
print(f"5. omitted layers per filter (number of filters): {dict(sorted(cnt.items()))}; "
      f"{len(masks)} distinct omission patterns for 36 filters; omitted per layer: "
      f"{om.sum(0).tolist()}")
same_parity = sum(len({j % 2 for j in np.where(r)[0]}) <= 1 for r in om)
print(f"   filters whose omitted layers are all of one material (all odd or all even index): "
      f"{same_parity} of 36")

# 6. how the generated values sit relative to the printed integers
u = np.random.RandomState(5489).random_sample(3861)[3842:3861]
g = 50 + 201 * u
frac = g - np.floor(g)
print(f"6. generated 50 + 201*u = {np.round(g, 3).tolist()}")
print(f"   fractional parts: min {frac.min():.3f}, max {frac.max():.3f}; all 19 floors equal Filter 1:"
      f" {bool((np.floor(g).astype(int) == ref).all())}")
bits = 19 * math.log2(201)
print(f"   chance that 19 independent draws on [50, 251) give these 19 integers: 201^-19 = 2^-{bits:.1f}"
      f" (before allowing for the number of seeds and positions searched)")

# 7. the SEM sentence in the Results
print("7. paper: layers 4+6 'summing to a theoretical total of 297 nm' vs SEM 249 nm: "
      f"{ref[3]} + {ref[5]} = {ref[3] + ref[5]}; difference {ref[3] + ref[5] - 249} nm "
      f"({100 * (ref[3] + ref[5] - 249) / (ref[3] + ref[5]):.1f}% of the theoretical value)")

# 8. earlier version
docx = HERE / "sources" / "kim2022_MOESM1.docx"
if docx.exists():
    x = zipfile.ZipFile(docx).read("word/document.xml").decode()
    trs = re.findall(r"<w:tr[ >].*?</w:tr>", x, flags=re.S)
    old = []
    for tr in trs[2:]:
        cells = re.findall(r"<w:tc>.*?</w:tc>", tr, flags=re.S)
        old.append([int("".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", c)).strip()) for c in cells[1:20]])
    O = np.array(old)
    print(f"8. 2022 paper (Sci Rep 12:4053) Supplementary Table S1: shape {O.shape}; identical cells to "
          f"Table 1 here: {int((O == M).sum())} of {M.size}")
else:
    print("8. sources/kim2022_MOESM1.docx not present: comparison with the 2022 supplementary table skipped")

# 9. the SEM sentence about Filter 36 (Fig. 1c)
f36 = [int(j) + 1 for j in np.where(om[35])[0]]
print(f"9. Filter 36 omitted layers in Table 1: {f36}; the SEM paragraph lists omitted layers 5, 9, 14, 16 "
      f"and 17: {f36 == [5, 9, 14, 16, 17]}")
