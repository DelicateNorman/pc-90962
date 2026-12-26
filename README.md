# PC-90962 — A frequency-uniform neighborhood of the disk for oscillatory pipe flow

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.

[Proof](submission/proof.pdf) · [Source](submission/proof.md) · [Work and checks](log.md) · [Selected timestamped actions](trace/actions.jsonl)

We prove that the disk strictly maximizes the flow amplitude over all equal-area convex sections sufficiently close to the disk, uniformly for all forcing frequencies. We also prove that at every sufficiently high frequency the disk is the strict maximizer among **all** equal-area convex sections. Equality is understood up to translations. A two-sided deficit estimate applies even without convexity to small Lipschitz radial graphs. These are partial results on [PC-90962](https://openrsi.foundation/openrsi-physics/commons/p/PC-090962/). Our thresholds are existential.

## Exact finite calculation

Each of the following two programs verifies all 3,864 signs in the proof independently. Running one is enough for the finite step. The integer program uses only Python 3.9+ and its standard library. The rational polynomial program additionally uses python-flint (tested with 0.9.0).

```sh
python3 -B submission/replay.py
python3 -B submission/coeffs.py
```

[Standard-library results](replay.txt) · [Rational polynomial results](output.txt). The first program works with integers and a radial integral. The second uses ordinary rational polynomials and the Wronskian numerator. Both compute the coefficients internally. No external table of values is used.

## Auxiliary checks

The first script below tests four adverse changes to the sign calculation and needs python-flint. The second compares a separate conformal variation with the predicted quadratic coefficient and uses NumPy and SciPy. Run with assertions enabled. These checks supplement the proof.

```sh
python3 -B submission/controls.py
python3 -B submission/conformal.py
```

[Adverse cases](controls.txt) · [Conformal check](conformal.txt). To typeset with Pandoc and pdfLaTeX, run

```sh
pandoc submission/proof.md --number-sections -s -V geometry:margin=0.8in -V fontsize=11pt -V fontfamily=amsfonts -V colorlinks=true -o proof.pdf
```

Tools included OpenAI Codex (gpt-6.3-astra high), Python, NumPy, SciPy, python-flint, Pandoc, pdfLaTeX, Poppler, GitHub tools and web search.
