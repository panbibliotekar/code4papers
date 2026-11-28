# Figure 1 — Discovery and scientific understanding

Reproducible Python figure for the conceptual manuscript *Can scientists claim authorship of discoveries they do not fully understand?*

**Figure title:** Conceptual models of the relationship between scientific discovery and human understanding in the era of generative AI.

**A. Conceptual pathways.** Two illustrative possibilities: understanding → discovery → verification; and discovery → verification → understanding. These are *not* exclusive to research with or without AI.

**B. Potential divergence over time.** Two arbitrary conceptual trajectories illustrate a possible gap between the production of scientific results and advances in human understanding. No observations, units, estimates, or predictions are represented. Generative AI may also help narrow this gap by supporting understanding.

## Reproduce

Install Python 3.10+ and dependencies:

```bash
python -m pip install "matplotlib>=3.7" "numpy>=1.24"
python figure1_discovery_understanding.py
```

The script saves three files alongside itself:

- `figure1_discovery_understanding.pdf` — vector publication version;
- `figure1_discovery_understanding.svg` — editable vector version;
- `figure1_discovery_understanding.png` — high-resolution (320 dpi) raster preview.

## Suggested caption

**Figure 1. Conceptual models of the relationship between scientific discovery and human understanding in the era of generative AI.** (A) Idealised pathways illustrating the possible temporal separation of discovery, verification and understanding. (B) Hypothetical divergence between the accumulation of scientific results and advances in human understanding. *Note:* Both pathways may occur with or without AI assistance. The curves are illustrative and do not represent empirical data or quantitative predictions. Generative AI may also facilitate scientific understanding.

The scripts and visualisation are conceptual illustrations, not analysis of empirical data.
