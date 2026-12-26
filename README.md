# PC-12291 — Chromatic zeros near the multiplier-one parameter

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.

[Seven-page proof](submission/proof.pdf) · [Source](submission/proof.md) · [Work log](log.md) · [Selected timestamped actions](trace/actions.jsonl)

For fixed branching $r$ and $m=n-1$, the nearest chromatic root to $1-r$ is at distance asymptotic to $2\pi r/m$. We construct a pair whose radial deficit from $|q-1|=r$ is asymptotic to $2\pi^2 r(r-1)/(3(r+1)m^2)$. In the whole window $m|\log((1-q)/r)|\le4\pi-\eta$ for fixed $0<\eta<2\pi$ every root lies strictly inside the proposed disk for large heights with radial deficit of order $m^{-2}$. For binary trees all these roots have the same limit $-1/18$ in (2). The general disk question remains open.

The proof uses three rational bounds for iterates of the logarithmic mean. Run the standard-library [eight-step interval check](submission/corners.py) to reproduce [the bounds](corner_output.txt). A separate check of finite examples uses python-flint 0.9.0.

```sh
python3 -B submission/corners.py
python3 -B submission/verify.py
```

The [verifier](submission/verify.py) proves there is one simple root in each of twelve disks in the $p=(1-q)/r$ plane of radius $10^{-32}$ using the [listed centers](submission/centers.txt). Each line gives $r,m,\operatorname{Re}p,\operatorname{Im}p$ for a disk center. See the [output](check_output.txt). The three reported numerical columns after $r,m$ enclose $m|p-1|$, $m^2\operatorname{Re}s$ and $\operatorname{Re}s/(\operatorname{Im}s)^2$ where $s=\log p$ at that root.

The [proposal code](submission/propose.py) uses mpmath 1.3.0 to search by matching in the middle, independently of the forward-only verifier. To regenerate proposed centers and the PDF,

```sh
python3 -B submission/propose.py > centers-new.txt
pandoc -V fontfamily=amsfonts submission/proof.md -o submission/proof.pdf
```

Tools included OpenAI Codex (gpt-6.3-astra high), Python, mpmath, python-flint, C++ for an exploratory orbit scan, Pandoc, pdfLaTeX, Poppler and GitHub tools.
