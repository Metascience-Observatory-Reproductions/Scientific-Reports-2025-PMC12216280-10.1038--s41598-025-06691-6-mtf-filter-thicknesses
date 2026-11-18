# Reproducing data in "Deep learning-based single-shot computational spectrometer using multilayer thin films" with a random number generator

**Summary**

- All 560 non-zero cells of **Table 1** ("MTF filter thickness information", 36 filters × 19 layers, in nm) are reproduced by one 19-value recipe: `floor(50 + 201 * u)` with `u` from NumPy's legacy `RandomState(5489).random_sample()` (MATLAB's `rng('default')` stream), stream positions 3842–3860.
- Row "Filter 1" is that full 19-layer design. Every other row repeats the same 19 numbers at the layers it keeps; a printed 0 marks an omitted layer. The omission pattern itself was not reproduced.
- The paper calls the values "the designed layer thicknesses" and "the exact thickness values of each deposited layer". It does not say they were drawn from a random number generator.
- The same 36 × 19 values appear in the Supplementary Table S1 of an earlier open-access paper by overlapping authors (Sci Rep 12:4053, 2022): 684 of 684 cells identical.
- The Thickness column equals the row sum in 35 of 36 rows; Filter 2 prints 2156 where its layers sum to 2526.

## Paper

Bhatti DS, Lee J, Kim C, Choi Y, Yoon HH, Lee H-N. "Deep learning-based single-shot computational spectrometer using multilayer thin films". *Scientific Reports* 15, article 21232 (2025).
DOI: [10.1038/s41598-025-06691-6](https://doi.org/10.1038/s41598-025-06691-6) · Europe PMC: [PMC12216280](https://europepmc.org/article/PMC/PMC12216280)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Table 1, "MTF filter thickness information", unit nm, with a footnote "Filters thickness: (maximum: 2651), (minimum: 1755), (average: 2143)". The columns are the 19 layers of a TiO2/SiO2 stack ("1st layer", 2, … 19) plus a "Thickness" total; the rows are "Filter 1" to "Filter 36". What the paper says about it:

- Methods, first subsection (on the MTF filter array): the 36 filters with distinct transmission characteristics are made "by selectively omitting specific layers using shadow masks during the deposition process", and "The designed layer thicknesses for the MTF filters are provided in Table 1."
- Results and discussions, *Reproducibility and scalability*: "The exact thickness values of each deposited layer are provided in Table 1, demonstrating the controlled variation in layer configurations while maintaining deposition accuracy."
- Methods, *SEM analysis of the MTF filter*: "According to Table 1, the individual thicknesses are 188 nm (SiO2), 0 nm (TiO2), and 109 nm (SiO2), summing to a theoretical total of 297 nm."
- Related work, about earlier work by Kim et al.: "Kim et al.23,24 designed MTFs with unique transmittance patterns by randomly omitting the intermediate layers from a reference MTF with 19 layers." This describes random omission, not random thicknesses.
- Data availability: "The datasets used and/or analyzed during the current study are available from the corresponding author on reasonable request."

I found no sentence in the article saying the thicknesses were generated, drawn at random or simulated.

## Finding

```python
import numpy as np
u = np.random.RandomState(5489).random_sample(3861)[3842:3861]   # MATLAB: rng('default'); rand(3861,1)
layers = np.floor(50 + 201 * u).astype(int)
# [ 86  83  86 188  92 109 204 150 232  61 137 165 163 215  75 110  50 241 204]  (sum 2651)
```

- **Range:** uniform integers 50–250 nm (`floor` of a uniform draw on [50, 251)). Every printed value is the floor, not the rounding, of the generated one: the generated values include 188.979 (printed 188) and 92.966 (printed 92) (`python checks.py`, check 6).
- **Stream position:** the 19 values are consecutive draws 3842–3860 of the seed-5489 stream (0-based); the 3842 earlier draws are not accounted for (see Not explained).
- **Other rows:** in every other row, each non-zero cell equals Filter 1's value in the same layer (560 of 560 including Filter 1 itself, check 2). The zeros are taken from the published table.
- **Derived column:** Thickness is the sum of the row's layer values (35 of 36 rows; check 3). It uses the integer values, as printed.
- Chance of 19 independent draws on [50, 251) giving these 19 integers: 201<sup>-19</sup> = 2<sup>-145.4</sup> before allowing for the seeds and positions searched.
- The paper does not state that the values were simulated or generated.

Run `python replay.py`. It writes `compare.csv` and ends with:

```
560 of 560 non-zero layer cells reproduced as floor(50 + 201 * u), seed 5489, stream positions 3842-3860
```

`replay.m` (MATLAB or GNU Octave) ends with `560 of 560 non-zero layer cells reproduced as floor(50 + 201 * u) in MATLAB/Octave`.

## Published vs generated values

Filter 1 (the full design) against the generator; the other 35 rows are in `compare.csv`, with the omitted layers left blank.

<table>
<tr><th>Layer (column)</th><th>Material</th><th>published (Filter 1)</th><th>generated 50 + 201&middot;u</th><th>floor</th></tr>
<tr><td>1st layer</td><td>TiO2</td><td>86</td><td>86.0211</td><td>86</td></tr>
<tr><td>2</td><td>SiO2</td><td>83</td><td>83.2438</td><td>83</td></tr>
<tr><td>3</td><td>TiO2</td><td>86</td><td>86.5023</td><td>86</td></tr>
<tr><td>4</td><td>SiO2</td><td>188</td><td>188.9787</td><td>188</td></tr>
<tr><td>5</td><td>TiO2</td><td>92</td><td>92.9665</td><td>92</td></tr>
<tr><td>6</td><td>SiO2</td><td>109</td><td>109.9191</td><td>109</td></tr>
<tr><td>7</td><td>TiO2</td><td>204</td><td>204.4354</td><td>204</td></tr>
<tr><td>8</td><td>SiO2</td><td>150</td><td>150.7312</td><td>150</td></tr>
<tr><td>9</td><td>TiO2</td><td>232</td><td>232.8024</td><td>232</td></tr>
<tr><td>10</td><td>SiO2</td><td>61</td><td>61.6284</td><td>61</td></tr>
<tr><td>11</td><td>TiO2</td><td>137</td><td>137.7871</td><td>137</td></tr>
<tr><td>12</td><td>SiO2</td><td>165</td><td>165.0232</td><td>165</td></tr>
<tr><td>13</td><td>TiO2</td><td>163</td><td>163.5785</td><td>163</td></tr>
<tr><td>14</td><td>SiO2</td><td>215</td><td>215.5871</td><td>215</td></tr>
<tr><td>15</td><td>TiO2</td><td>75</td><td>75.3459</td><td>75</td></tr>
<tr><td>16</td><td>SiO2</td><td>110</td><td>110.3235</td><td>110</td></tr>
<tr><td>17</td><td>TiO2</td><td>50</td><td>50.4265</td><td>50</td></tr>
<tr><td>18</td><td>SiO2</td><td>241</td><td>241.1726</td><td>241</td></tr>
<tr><td>19</td><td>TiO2</td><td>204</td><td>204.0262</td><td>204</td></tr>
</table>

Filter 36, for instance, prints 86, 83, 86, 188, 0, 109, 204, 150, 0, 61, 137, 165, 163, 0, 75, 0, 0, 241, 204 (omitted layers 5, 9, 14, 16, 17); its 14 non-zero cells all equal the table above.

## Supporting observations (`python checks.py`)

1. Filter 1 has no zero and sums to 2651, the footnote's maximum.
2. 560 of 560 non-zero cells equal Filter 1's value in the same layer; 124 cells are 0.
3. The Thickness column equals the row sum in 35 of 36 rows. Filter 2: layers sum to 2526, printed 2156; Filter 19 also prints 2156 and its layers sum to 2156.
4. The footnote's maximum (2651) and minimum (1755) match the printed column; its average 2143 matches the mean of the printed column (2143.17), which includes Filter 2's 2156. The mean of the row sums is 2153.44.
5. Omitted layers per filter: 0 (one filter), 2 (eight), 3 (nine), 4 (nine), 5 (nine); 36 distinct patterns.
6. Generated values lie 0.021–0.979 above their floors; all 19 floors equal Filter 1.
7. The SEM paragraph's 297 nm (188 + 109) against a measured 249 nm is a 48 nm difference, 16.2% of 297; the paper calls it "negligible".
8. Table 1 equals the 2022 paper's Supplementary Table S1 cell for cell (684 of 684).
9. The omitted layers of Filter 36 in Table 1 (5, 9, 14, 16, 17) are the ones the SEM paragraph lists as omitted for the imaged filter (Fig. 1c, "MTF filter 36").

## Earlier version

Kim C, Ni P, Lee KR, Lee H-N. "Mass production-enabled computational spectrometers based on multilayer thin films". *Sci Rep* 12, 4053 (2022), [doi:10.1038/s41598-022-08037-y](https://doi.org/10.1038/s41598-022-08037-y) (PMC8904474, CC BY). It states "The designed thicknesses of layers for MTF filters are shown in Supplementary Information Table S1" and that table holds the same 36 × 19 values (no Thickness column). Authors shared with the 2025 paper: Cheolsun Kim and Heung-No Lee. So the values were in the literature three years before this paper; the replay says nothing about when they were first produced.

## Not explained

- **The omission pattern** (which 124 cells are 0). I screened the 124 omitted layer numbers, listed in filter order, against the detector's main index on CPU, without `--deep` (`screen/omitted_layers/`, no hit). That screen assumed no particular drawing procedure, so it does not rule out a generator. The pattern's regular counts (check 5) fit a designed set of omissions; the paper's Related work says earlier designs omitted layers "randomly".
- **Stream positions 0–3841.** Something consumed 3842 draws of the seed-5489 stream before these 19; I could not identify it. Whether the authors drew a design at random, searched over designs, or the match arises for another reason is not known.
- **Filter 2's Thickness (2156)** does not equal its row sum (2526); it equals Filter 19's total. Possibly a transcription error; not investigated further.
- Tables 2 and 3 (literature comparisons) have no matches.

## Open checks

- Whether the authors' design code used a seeded generator; the paper does not say and I have not seen their code.
- The 2019 paper (Kim et al., Opt. Lasers Eng. 115:53–58, cited as reference 23) was not downloaded (its open-access status was not checked); it may contain an earlier version of the design.
- Whether the deposited filters match these designed thicknesses (the paper's SEM check covers only layers 4–6 of Filter 36 and finds 249 nm against 297 nm).

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 1, row 'Filter 1' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 19 of 19 |
| F1B2 | Table 1, row 'Filter 2' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 17 of 17 |
| F1B3 | Table 1, row 'Filter 3' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 17 of 17 |
| F1B4 | Table 1, row 'Filter 4' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 17 of 17 |
| F1B5 | Table 1, row 'Filter 5' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 17 of 17 |
| F1B6 | Table 1, row 'Filter 6' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 17 of 17 |
| F1B7 | Table 1, row 'Filter 7' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3843–3860 | 17 of 17 |
| F1B8 | Table 1, row 'Filter 8' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 17 of 17 |
| F1B9 | Table 1, row 'Filter 9' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 17 of 17 |
| F1B10 | Table 1, row 'Filter 10' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 16 of 16 |
| F1B11 | Table 1, row 'Filter 11' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3860)` | `rng('default')`, then `50 + 201 * rand(3860, 1)` | 3842–3859 | 16 of 16 |
| F1B12 | Table 1, row 'Filter 12' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3860)` | `rng('default')`, then `50 + 201 * rand(3860, 1)` | 3842–3859 | 16 of 16 |
| F1B13 | Table 1, row 'Filter 13' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 16 of 16 |
| F1B14 | Table 1, row 'Filter 14' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 16 of 16 |
| F1B15 | Table 1, row 'Filter 15' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3860)` | `rng('default')`, then `50 + 201 * rand(3860, 1)` | 3843–3859 | 16 of 16 |
| F1B16 | Table 1, row 'Filter 16' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 16 of 16 |
| F1B17 | Table 1, row 'Filter 17' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 16 of 16 |
| F1B18 | Table 1, row 'Filter 18' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 16 of 16 |
| F1B19 | Table 1, row 'Filter 20' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 15 of 15 |
| F1B20 | Table 1, row 'Filter 21' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 15 of 15 |
| F1B21 | Table 1, row 'Filter 23' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 15 of 15 |
| F1B22 | Table 1, row 'Filter 24' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 15 of 15 |
| F1B23 | Table 1, row 'Filter 25' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 15 of 15 |
| F1B24 | Table 1, row 'Filter 26' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 15 of 15 |
| F1B25 | Table 1, row 'Filter 27' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3860)` | `rng('default')`, then `50 + 201 * rand(3860, 1)` | 3842–3859 | 15 of 15 |
| F1B26 | Table 1, row 'Filter 19' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 15 of 15 |
| F1B27 | Table 1, row 'Filter 22' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 15 of 15 |
| F1B28 | Table 1, row 'Filter 29' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3844–3860 | 14 of 14 |
| F1B29 | Table 1, row 'Filter 30' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 14 of 14 |
| F1B30 | Table 1, row 'Filter 31' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3860)` | `rng('default')`, then `50 + 201 * rand(3860, 1)` | 3842–3859 | 14 of 14 |
| F1B31 | Table 1, row 'Filter 32' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 14 of 14 |
| F1B32 | Table 1, row 'Filter 33' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3860)` | `rng('default')`, then `50 + 201 * rand(3860, 1)` | 3842–3859 | 14 of 14 |
| F1B33 | Table 1, row 'Filter 34' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3860)` | `rng('default')`, then `50 + 201 * rand(3860, 1)` | 3843–3859 | 14 of 14 |
| F1B34 | Table 1, row 'Filter 35' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 14 of 14 |
| F1B35 | Table 1, row 'Filter 36' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 14 of 14 |
| F1B36 | Table 1, row 'Filter 28' | `np.random.seed(5489)`, then `50 + 201 * np.random.random_sample(3861)` | `rng('default')`, then `50 + 201 * rand(3861, 1)` | 3842–3860 | 14 of 14 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `mtf_filter_thickness_table1.csv` | Table 1 transcribed from the article XML, paper's column names |
| `replay.py` | NumPy replay; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave |
| `compare.csv` | published, generated (exact) and diff per layer cell, plus the Thickness column |
| `checks.py` | checks that need no generator, incl. comparison with the 2022 supplementary table |
| `screen/` | input and output of the detector screen of the omission pattern |
| `requirements.txt` | `numpy` |
| `sources/` | downloaded 2022 paper XML and supplementary file (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "This work was supported by the Institute of Information & Communications Technology Planning & Evaluation (IITP)-ITRC (Information Technology Research Center) grant funded by the Korea government (MSIT) (IITP-2025-RS-2021-II211835) (to H.-N.L.); the Post-doc Value up Research Scientist Project grant funded by the GIST in 2025 (to H.-NL); and the National Research Foundation of Korea (NRF) grant funded by the MSIT with grant no. RS-2025-00561110 (to H.H.Y.)."
