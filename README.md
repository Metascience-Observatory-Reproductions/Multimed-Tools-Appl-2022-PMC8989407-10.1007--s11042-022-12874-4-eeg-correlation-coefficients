# Reproducing data in "Optimized deformable convolution network for detection and mitigation of ocular artifacts from EEG signal" with a random number generator

## Summary

- **980 of the 990 correlation coefficients in Table 2** (9 subjects × 22 electrodes × 5 methods) equal, to all five printed digits, the output of MATLAB's default random-number stream (Mersenne Twister, seed 5489).
- The recipe is one program: skip 2,395 draws, then for each subject in turn draw a 22 × 5 matrix with `rand(22,5)` and map each column to its own fixed interval, for example 0.96–0.989 for the proposed DS-EFO-DCN and 0.60–0.74 for GWO-DCN.
- The paper presents the table as the "results regards to correlation coefficient for all the 9 subjects", from EEG data of the BCI Competition IV, and says the model "was implemented using MATLAB 2020a". It does not say that any value in Table 2 was drawn at random.
- The 10 cells that do not reproduce are Subject 6, electrodes 21–22. They are identical, in all five columns, to Subject 5, electrodes 21–22.
- Because the five intervals do not overlap, the proposed method ranks first, and the five methods rank in the same order, in all 198 rows.

## Paper

Devulapalli Shyam Prasad, Srinivasa Rao Chanamallu, Kodati Satya Prasad. "Optimized deformable convolution network for detection and mitigation of ocular artifacts from EEG signal." *Multimedia Tools and Applications* 81(21), 30841–30879 (2022). [doi:10.1007/s11042-022-12874-4](https://doi.org/10.1007/s11042-022-12874-4) · [Europe PMC](https://europepmc.org/article/PMC/PMC8989407)

## Table

Table 2, "Performance Analysis after removing ocular artifacts without semi-simulated data generation in terms of the correlation coefficient for all 9 subjects". For each of 9 subjects it lists 22 electrodes and the correlation coefficient of five methods: PSO-DCN [28], GWO-DCN [6], DPE-EWA-DCN [21], EFO-DCN [44] and the proposed DS-EFO-DCN.

What the paper says about these values:

- **Section "Performance analysis on the correlation coefficient".** "The proposed DS-EFO-DCN is compared with other conventional algorithms with 22 numbers electrodes for each subject and the results regards to correlation coefficient for all the 9 subjects are represented in Table 2." The section ends: "Therefore, the proposed approach has attained a high correlation coefficient, which improves the prevention strategy when compared to other algorithms."
- **Section "Semi-simulation data generation".** The semi-simulated data are EEG signals with ocular artifacts added: "The signals are added with some ocular artifacts are combined along with the signals with no artifacts." The signals come from "The 22 EEG and 3 EOG signals of 25 channel signals from BCI competition IV Dataset." Nothing in this section describes drawing correlation coefficients at random, and the Table 2 caption says "without semi-simulated data generation".
- **Section "Experimental setup".** "The proposed model for the detection and mitigation of ocular artifacts from EEG signals was implemented using MATLAB 2020a". The dataset "was collected from (URL: http://www.bbci.de/competition/iv/#datasets, Access date: 2021-06-22)" and "The experimental analysis was conducted by considering 9 subjects".
- The article has no data availability statement and no supplementary material.

## Finding

Every value in Table 2 except Subject 6, electrodes 21–22, is reproduced to the five printed digits by these lines in a fresh MATLAB session:

```matlab
rng('default')                        % MATLAB's startup state: Mersenne Twister, seed 5489
rand(2395,1);                         % 2,395 earlier draws
lo    = [0.78 0.60 0.92  0.85 0.96];  % PSO-DCN, GWO-DCN, DPE-EWA-DCN, EFO-DCN, DS-EFO-DCN
width = [0.06 0.14 0.038 0.06 0.029];
for s = 1:9                           % subjects 1-9
    T = lo + rand(22,5) .* width;     % 22 electrodes x 5 methods
end                                   % each value printed with 5 significant digits
```

- **Ranges.** Each column is uniform on its own interval: PSO-DCN 0.78–0.84, GWO-DCN 0.60–0.74, DPE-EWA-DCN 0.92–0.958, EFO-DCN 0.85–0.91 and DS-EFO-DCN 0.96–0.989. The published values lie inside these intervals (observation 1).
- **Stream positions.** The subjects follow each other in the stream with no gap: Subject 1 takes stream positions 2395–2504, Subject 9 takes 3275–3384. Within a subject, MATLAB fills `rand(22,5)` column by column, so the 22 PSO-DCN values come first and the 22 DS-EFO-DCN values last.
- **Subject 6.** The screen matched the other 8 subjects (880 cells; see *Generator details*), leaving a 110-draw gap between Subjects 5 and 7. Electrodes 1–20 of Subject 6 (100 cells) reproduce in that gap, at the positions the recipe gives them (2945–3054). Electrodes 21–22 do not: the printed rows repeat Subject 5's electrodes 21–22, and the generated values at their positions differ (shown in the table below).
- **No derived columns.** Table 2 has no sums, ratios or other derived columns. The text's percentages for electrode 5 of subject 2 are computed from these values (observation 3).
- The paper does not say that any of these values were simulated or drawn at random.

Run `python replay.py` (NumPy only) or `octave --no-gui --quiet replay.m` (MATLAB or GNU Octave) to regenerate the table and compare it cell by cell. `replay.py` writes `compare.csv` and prints, as its last line:

```
980 of 980 claimed cells of Table 2 reproduced exactly at 5 decimals.
```

## Published vs generated values

Selected rows of Table 2, with the paper's column names. "Published" is the value as printed; "generated" is the script's output printed the same way (5 significant digits). `compare.csv` has all 198 rows, the unrounded generated values and the differences. Subject 6, electrodes 21–22 are the two rows that do not reproduce; compare them with Subject 5, electrodes 21–22.

<table>
<tr><th rowspan="2">Row</th><th colspan="2">Group 1</th><th colspan="2">Group 2</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>14.75</td><td>14.75</td><td>16.60</td><td>16.60</td></tr>
<tr><td>2</td><td>13.52</td><td>13.52</td><td>14.55</td><td>14.55</td></tr>
<tr><td>3</td><td>14.04</td><td>14.04</td><td>12.98</td><td>12.98</td></tr>
<tr><td>4</td><td>15.18</td><td>15.18</td><td>33.09</td><td>33.09</td></tr>
<tr><td>5</td><td>14.84</td><td>14.84</td><td>19.56</td><td>19.56</td></tr>
<tr><td>6</td><td>12.28</td><td>12.28</td><td>19.95</td><td>19.95</td></tr>
<tr><td>7</td><td>14.02</td><td>14.02</td><td>15.47</td><td>15.47</td></tr>
<tr><td>8</td><td>13.03</td><td>13.03</td><td>26.64</td><td>26.64</td></tr>
<tr><td>9</td><td>13.07</td><td>13.07</td><td>13.49</td><td>13.49</td></tr>
<tr><td>10</td><td>13.53</td><td>13.53</td><td>21.19</td><td>21.19</td></tr>
<tr><td>11</td><td>13.29</td><td>13.29</td><td>17.44</td><td>17.44</td></tr>
<tr><td>12</td><td>14.47</td><td>14.47</td><td>24.49</td><td>24.49</td></tr>
<tr><td>13</td><td>13.85</td><td>13.85</td><td>19.55</td><td>19.55</td></tr>
<tr><td>14</td><td>13.27</td><td>13.27</td><td>15.87</td><td>15.87</td></tr>
<tr><td>15</td><td>13.56</td><td>13.56</td><td>22.21</td><td>22.21</td></tr>
<tr><td>16</td><td>13.46</td><td>13.46</td><td>24.72</td><td>24.72</td></tr>
<tr><td>17</td><td>14.51</td><td>14.51</td><td>22.73</td><td>22.73</td></tr>
<tr><td>18</td><td>12.98</td><td>12.98</td><td>24.03</td><td>24.03</td></tr>
<tr><td>19</td><td>13.44</td><td>13.44</td><td>18.87</td><td>18.87</td></tr>
<tr><td>20</td><td>12.39</td><td>12.39</td><td>20.37</td><td>20.37</td></tr>
<tr><td>21</td><td>10.86</td><td>10.86</td><td>18.66</td><td>18.66</td></tr>
<tr><td>22</td><td>13.75</td><td>13.75</td><td>20.38</td><td>20.38</td></tr>
<tr><td>23</td><td>13.94</td><td>13.94</td><td>17.89</td><td>17.89</td></tr>
<tr><td>24</td><td>12.49</td><td>12.49</td><td>12.87</td><td>12.87</td></tr>
<tr><td>25</td><td>15.21</td><td>15.21</td><td>23.34</td><td>23.34</td></tr>
<tr><td>26</td><td>11.85</td><td>11.85</td><td>20.15</td><td>20.15</td></tr>
<tr><td>27</td><td>13.20</td><td>13.20</td><td>13.40</td><td>13.40</td></tr>
<tr><td>28</td><td>12.99</td><td>12.99</td><td>24.91</td><td>24.91</td></tr>
<tr><td>29</td><td>14.54</td><td>14.54</td><td>17.37</td><td>17.37</td></tr>
<tr><td>30</td><td>14.48</td><td>14.48</td><td>22.65</td><td>22.65</td></tr>
<tr><td>31</td><td>13.30</td><td>13.30</td><td>26.37</td><td>26.37</td></tr>
<tr><td>32</td><td>13.50</td><td>13.50</td><td>23.07</td><td>23.07</td></tr>
<tr><td>33</td><td>12.36</td><td>12.36</td><td>28.63</td><td>28.63</td></tr>
<tr><td>34</td><td>11.38</td><td>11.38</td><td>15.57</td><td>15.57</td></tr>
<tr><td>35</td><td>12.85</td><td>12.85</td><td>24.58</td><td>24.58</td></tr>
<tr><td>36</td><td>13.30</td><td>13.30</td><td>18.60</td><td>18.60</td></tr>
<tr><td>37</td><td>14.27</td><td>14.27</td><td>17.57</td><td>17.57</td></tr>
<tr><td>38</td><td>14.24</td><td>14.24</td><td>19.18</td><td>19.18</td></tr>
<tr><td>39</td><td>12.81</td><td>12.81</td><td>20.65</td><td>20.65</td></tr>
<tr><td>40</td><td>12.89</td><td>12.89</td><td>22.67</td><td>22.67</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Non-overlapping ranges.** Over all 198 rows the published columns span PSO-DCN 0.78008–0.83960, GWO-DCN 0.60014–0.73856, DPE-EWA-DCN 0.92009–0.95791, EFO-DCN 0.85011–0.90947 and DS-EFO-DCN 0.96018–0.98899. The intervals do not overlap, so in 198 of 198 rows the order is DS-EFO-DCN > DPE-EWA-DCN > EFO-DCN > PSO-DCN > GWO-DCN.
2. **Repeated rows.** Table 2 has 196 distinct rows among 198. The two repeats are Subject 6, electrodes 21 and 22, identical in all five columns to Subject 5, electrodes 21 and 22.
3. **The text's percentages.** The text says that for "electrode 5 of subject 2" DS-EFO-DCN is "15.22% better than PSO-DCN, 44.92% better than GWO-DCN, 1.46% better than DPE-EWA-DCN, and 12.29% better than EFO-DCN". From the published (and generated) values these are 15.2267%, 44.9227%, 1.4635% and 12.2913%, so the text truncates them to two decimals.
4. **Tables 3 and 4 follow from whole-number confusion matrices.** All 10 columns reproduce 9 of 9 printed measures from integer counts with 76 positives and 573 negatives. For DS-EFO-DCN these are Table 6's counts (TP 70, TN 543, FP 30, FN 6). In all 10 columns the printed NPV equals the printed specificity; TN/(TN+FN), the paper's own definition of NPV, gives 0.98907 for DS-EFO-DCN rather than the printed 0.94764. These tables are not part of the generator finding.
5. **Table 5.** Its DS-EFO-DCN column fits 76 positives and 573 negatives. No pair of 1–400 positives and 1–3,000 negatives reproduces accuracy, sensitivity, specificity and precision of its three comparator columns (BSS-SVM, FLM, ICA-ANC).
6. **The PDF.** The publisher's PDF has the same 198 rows of Table 2 as the XML, including the repeated rows (checked when `sources/paper.pdf` is present).

## Not explained

- **Subject 6, electrodes 21–22 (10 cells).** They equal Subject 5, electrodes 21–22, not the generator's values at their stream positions. One possibility is that two rows were copied between subject blocks when the table was assembled; the paper does not say.
- **The 2,395 earlier draws.** What they were used for is unknown. They may belong to other analyses run in the same MATLAB session. Figures 5–9 (MAE, RMSE, CSED, PSNR, SDR for 9 subjects) are images and were not checked.
- **Table 5's comparator columns** are not consistent with whole-number confusion matrices (observation 5), and their source is not explained. The screen's finding does not include them.

## Open checks

- The same three authors' earlier article, cited as [21] ("Mitigation of ocular artifacts for EEG signal using improved earth worm optimization-based neural network and lifting wavelet transform", *Computer Methods in Biomechanics and Biomedical Engineering*), is the source of the DPE-EWA-DCN comparison. No open-access copy was fetched, so it was not checked for a similar table. No thesis or preprint version was found.
- Figures 5–9 could be digitised and compared with later stream positions.
- Ask the authors for the per-electrode correlation coefficients computed from the BCI Competition IV recordings.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents as data or results exactly from a standard random-number generator with a well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used that language), so you do not need to trust any detection tool: run them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every cell it reports as reproduced equals the published value, and any published cell that does not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's output. It does not show how they got there. There can be innocent explanations, such as a placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The sections above state what the paper says about the values and what is still unexplained.

## Technical notes

- MATLAB's `rand` doubles after `rng('default')` are bit-identical to `np.random.RandomState(5489).random_sample()`; `replay.py` uses the latter. Each double consumes two 32-bit Mersenne Twister outputs.
- Stream positions are 0-based counts of doubles drawn after seeding. Subject *s* takes positions 2395 + 110(*s* − 1) to 2394 + 110*s*, filled column by column (MATLAB order).
- Octave cannot call `rng('default')`, so `replay.m` loads the equivalent state from `mt19937_seed5489_state.txt` (624 state words and a final `1`); its first two draws are MATLAB's well-known 0.8147 and 0.9058.
- The lower bounds and widths are the roundest values that reproduce every printed digit (the screen's `replay_params`); the authors may have written the same intervals differently, for example as `a + (b - a)*rand`.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 2, column 'PSO-DCN [28]' | `np.random.seed(5489)`, then `0.78 + 0.06 * np.random.random_sample(2417)` | `rng('default')`, then `0.78 + 0.06 * rand(2417, 1)` | 2395–2416 | 22 of 22 |
| F1B2 | Table 2, column 'PSO-DCN [28]' | `np.random.seed(5489)`, then `0.78 + 0.06 * np.random.random_sample(2527)` | `rng('default')`, then `0.78 + 0.06 * rand(2527, 1)` | 2505–2526 | 22 of 22 |
| F1B3 | Table 2, column 'PSO-DCN [28]' | `np.random.seed(5489)`, then `0.78 + 0.06 * np.random.random_sample(2637)` | `rng('default')`, then `0.78 + 0.06 * rand(2637, 1)` | 2615–2636 | 22 of 22 |
| F1B4 | Table 2, column 'PSO-DCN [28]' | `np.random.seed(5489)`, then `0.78 + 0.06 * np.random.random_sample(2747)` | `rng('default')`, then `0.78 + 0.06 * rand(2747, 1)` | 2725–2746 | 22 of 22 |
| F1B5 | Table 2, column 'PSO-DCN [28]' | `np.random.seed(5489)`, then `0.78 + 0.06 * np.random.random_sample(2857)` | `rng('default')`, then `0.78 + 0.06 * rand(2857, 1)` | 2835–2856 | 22 of 22 |
| F1B6 | Table 2, column 'PSO-DCN [28]' | `np.random.seed(5489)`, then `0.78 + 0.06 * np.random.random_sample(3077)` | `rng('default')`, then `0.78 + 0.06 * rand(3077, 1)` | 3055–3076 | 22 of 22 |
| F1B7 | Table 2, column 'PSO-DCN [28]' | `np.random.seed(5489)`, then `0.78 + 0.06 * np.random.random_sample(3187)` | `rng('default')`, then `0.78 + 0.06 * rand(3187, 1)` | 3165–3186 | 22 of 22 |
| F1B8 | Table 2, column 'PSO-DCN [28]' | `np.random.seed(5489)`, then `0.78 + 0.06 * np.random.random_sample(3297)` | `rng('default')`, then `0.78 + 0.06 * rand(3297, 1)` | 3275–3296 | 22 of 22 |
| F1B9 | Table 2, column 'GWO-DCN [6]' | `np.random.seed(5489)`, then `0.6 + 0.14 * np.random.random_sample(2439)` | `rng('default')`, then `0.6 + 0.14 * rand(2439, 1)` | 2417–2438 | 22 of 22 |
| F1B10 | Table 2, column 'GWO-DCN [6]' | `np.random.seed(5489)`, then `0.6 + 0.14 * np.random.random_sample(2549)` | `rng('default')`, then `0.6 + 0.14 * rand(2549, 1)` | 2527–2548 | 22 of 22 |
| F1B11 | Table 2, column 'GWO-DCN [6]' | `np.random.seed(5489)`, then `0.6 + 0.14 * np.random.random_sample(2659)` | `rng('default')`, then `0.6 + 0.14 * rand(2659, 1)` | 2637–2658 | 22 of 22 |
| F1B12 | Table 2, column 'GWO-DCN [6]' | `np.random.seed(5489)`, then `0.6 + 0.14 * np.random.random_sample(2769)` | `rng('default')`, then `0.6 + 0.14 * rand(2769, 1)` | 2747–2768 | 22 of 22 |
| F1B13 | Table 2, column 'GWO-DCN [6]' | `np.random.seed(5489)`, then `0.6 + 0.14 * np.random.random_sample(2879)` | `rng('default')`, then `0.6 + 0.14 * rand(2879, 1)` | 2857–2878 | 22 of 22 |
| F1B14 | Table 2, column 'GWO-DCN [6]' | `np.random.seed(5489)`, then `0.6 + 0.14 * np.random.random_sample(3099)` | `rng('default')`, then `0.6 + 0.14 * rand(3099, 1)` | 3077–3098 | 22 of 22 |
| F1B15 | Table 2, column 'GWO-DCN [6]' | `np.random.seed(5489)`, then `0.6 + 0.14 * np.random.random_sample(3209)` | `rng('default')`, then `0.6 + 0.14 * rand(3209, 1)` | 3187–3208 | 22 of 22 |
| F1B16 | Table 2, column 'GWO-DCN [6]' | `np.random.seed(5489)`, then `0.6 + 0.14 * np.random.random_sample(3319)` | `rng('default')`, then `0.6 + 0.14 * rand(3319, 1)` | 3297–3318 | 22 of 22 |
| F1B17 | Table 2, column 'DPE-EWA-DCN [21]' | `np.random.seed(5489)`, then `0.92 + 0.038 * np.random.random_sample(2461)` | `rng('default')`, then `0.92 + 0.038 * rand(2461, 1)` | 2439–2460 | 22 of 22 |
| F1B18 | Table 2, column 'DPE-EWA-DCN [21]' | `np.random.seed(5489)`, then `0.92 + 0.038 * np.random.random_sample(2571)` | `rng('default')`, then `0.92 + 0.038 * rand(2571, 1)` | 2549–2570 | 22 of 22 |
| F1B19 | Table 2, column 'DPE-EWA-DCN [21]' | `np.random.seed(5489)`, then `0.92 + 0.038 * np.random.random_sample(2681)` | `rng('default')`, then `0.92 + 0.038 * rand(2681, 1)` | 2659–2680 | 22 of 22 |
| F1B20 | Table 2, column 'DPE-EWA-DCN [21]' | `np.random.seed(5489)`, then `0.92 + 0.038 * np.random.random_sample(2791)` | `rng('default')`, then `0.92 + 0.038 * rand(2791, 1)` | 2769–2790 | 22 of 22 |
| F1B21 | Table 2, column 'DPE-EWA-DCN [21]' | `np.random.seed(5489)`, then `0.92 + 0.038 * np.random.random_sample(2901)` | `rng('default')`, then `0.92 + 0.038 * rand(2901, 1)` | 2879–2900 | 22 of 22 |
| F1B22 | Table 2, column 'DPE-EWA-DCN [21]' | `np.random.seed(5489)`, then `0.92 + 0.038 * np.random.random_sample(3121)` | `rng('default')`, then `0.92 + 0.038 * rand(3121, 1)` | 3099–3120 | 22 of 22 |
| F1B23 | Table 2, column 'DPE-EWA-DCN [21]' | `np.random.seed(5489)`, then `0.92 + 0.038 * np.random.random_sample(3231)` | `rng('default')`, then `0.92 + 0.038 * rand(3231, 1)` | 3209–3230 | 22 of 22 |
| F1B24 | Table 2, column 'DPE-EWA-DCN [21]' | `np.random.seed(5489)`, then `0.92 + 0.038 * np.random.random_sample(3341)` | `rng('default')`, then `0.92 + 0.038 * rand(3341, 1)` | 3319–3340 | 22 of 22 |
| F1B25 | Table 2, column 'EFO-DCN [44]' | `np.random.seed(5489)`, then `0.85 + 0.06 * np.random.random_sample(2483)` | `rng('default')`, then `0.85 + 0.06 * rand(2483, 1)` | 2461–2482 | 22 of 22 |
| F1B26 | Table 2, column 'EFO-DCN [44]' | `np.random.seed(5489)`, then `0.85 + 0.06 * np.random.random_sample(2593)` | `rng('default')`, then `0.85 + 0.06 * rand(2593, 1)` | 2571–2592 | 22 of 22 |
| F1B27 | Table 2, column 'EFO-DCN [44]' | `np.random.seed(5489)`, then `0.85 + 0.06 * np.random.random_sample(2703)` | `rng('default')`, then `0.85 + 0.06 * rand(2703, 1)` | 2681–2702 | 22 of 22 |
| F1B28 | Table 2, column 'EFO-DCN [44]' | `np.random.seed(5489)`, then `0.85 + 0.06 * np.random.random_sample(2813)` | `rng('default')`, then `0.85 + 0.06 * rand(2813, 1)` | 2791–2812 | 22 of 22 |
| F1B29 | Table 2, column 'EFO-DCN [44]' | `np.random.seed(5489)`, then `0.85 + 0.06 * np.random.random_sample(2923)` | `rng('default')`, then `0.85 + 0.06 * rand(2923, 1)` | 2901–2922 | 22 of 22 |
| F1B30 | Table 2, column 'EFO-DCN [44]' | `np.random.seed(5489)`, then `0.85 + 0.06 * np.random.random_sample(3143)` | `rng('default')`, then `0.85 + 0.06 * rand(3143, 1)` | 3121–3142 | 22 of 22 |
| F1B31 | Table 2, column 'EFO-DCN [44]' | `np.random.seed(5489)`, then `0.85 + 0.06 * np.random.random_sample(3253)` | `rng('default')`, then `0.85 + 0.06 * rand(3253, 1)` | 3231–3252 | 22 of 22 |
| F1B32 | Table 2, column 'EFO-DCN [44]' | `np.random.seed(5489)`, then `0.85 + 0.06 * np.random.random_sample(3363)` | `rng('default')`, then `0.85 + 0.06 * rand(3363, 1)` | 3341–3362 | 22 of 22 |
| F1B33 | Table 2, column 'DS-EFO-DCN' | `np.random.seed(5489)`, then `0.96 + 0.029 * np.random.random_sample(2505)` | `rng('default')`, then `0.96 + 0.029 * rand(2505, 1)` | 2483–2504 | 22 of 22 |
| F1B34 | Table 2, column 'DS-EFO-DCN' | `np.random.seed(5489)`, then `0.96 + 0.029 * np.random.random_sample(2615)` | `rng('default')`, then `0.96 + 0.029 * rand(2615, 1)` | 2593–2614 | 22 of 22 |
| F1B35 | Table 2, column 'DS-EFO-DCN' | `np.random.seed(5489)`, then `0.96 + 0.029 * np.random.random_sample(2725)` | `rng('default')`, then `0.96 + 0.029 * rand(2725, 1)` | 2703–2724 | 22 of 22 |
| F1B36 | Table 2, column 'DS-EFO-DCN' | `np.random.seed(5489)`, then `0.96 + 0.029 * np.random.random_sample(2835)` | `rng('default')`, then `0.96 + 0.029 * rand(2835, 1)` | 2813–2834 | 22 of 22 |
| F1B37 | Table 2, column 'DS-EFO-DCN' | `np.random.seed(5489)`, then `0.96 + 0.029 * np.random.random_sample(2945)` | `rng('default')`, then `0.96 + 0.029 * rand(2945, 1)` | 2923–2944 | 22 of 22 |
| F1B38 | Table 2, column 'DS-EFO-DCN' | `np.random.seed(5489)`, then `0.96 + 0.029 * np.random.random_sample(3165)` | `rng('default')`, then `0.96 + 0.029 * rand(3165, 1)` | 3143–3164 | 22 of 22 |
| F1B39 | Table 2, column 'DS-EFO-DCN' | `np.random.seed(5489)`, then `0.96 + 0.029 * np.random.random_sample(3275)` | `rng('default')`, then `0.96 + 0.029 * rand(3275, 1)` | 3253–3274 | 22 of 22 |
| F1B40 | Table 2, column 'DS-EFO-DCN' | `np.random.seed(5489)`, then `0.96 + 0.029 * np.random.random_sample(3385)` | `rng('default')`, then `0.96 + 0.029 * rand(3385, 1)` | 3363–3384 | 22 of 22 |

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
| `README.md` | this description |
| `table2.csv` | Table 2 as published (Subject, Electrodes, five method columns), transcribed from the Europe PMC XML |
| `table3.csv` … `table6.csv` | Tables 3–6 as published, used by `checks.py` |
| `replay.py` | regenerates Table 2 with NumPy, compares every cell, writes `compare.csv`; exits non-zero if a claimed cell fails |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave |
| `checks.py` | consistency checks that need no generator |
| `compare.csv` | for every cell: published value, generated value (exact) and diff (published − generated) |
| `requirements.txt` | `numpy` |
| `sources/` | the article PDF, kept locally for `checks.py`; not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated.** None in the article.

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
