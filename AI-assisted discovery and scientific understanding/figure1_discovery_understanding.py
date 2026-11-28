#!/usr/bin/env python3
"""Figure 1: Conceptual relationships between discovery and understanding.

Reproducible vector (PDF/SVG) and raster (PNG) figure for a conceptual
article. Panel B is purely hypothetical: no data are simulated or inferred.

Run:
    python figure1_discovery_understanding.py

Requires:
    matplotlib>=3.7
    numpy>=1.24
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'font.size': 10.0,
    'pdf.fonttype': 42,
    'ps.fonttype': 42,
    'svg.fonttype': 'none',
    'savefig.facecolor': 'white',
})
INK = '#253444'
MUTED = '#536575'
BLUE = '#176B82'
BLUE_PALE = '#E6F3F6'
TEAL = '#0C8391'
AMBER = '#C47A21'
AMBER_PALE = '#F9E8CE'
GREY = '#687985'
GREY_PALE = '#EFF2F4'


def node(ax, x, y, label, edge, fill, width=0.205, height=0.155):
    patch = FancyBboxPatch((x-width/2, y-height/2), width, height,
                           boxstyle='round,pad=0.013,rounding_size=0.035',
                           linewidth=1.55, edgecolor=edge, facecolor=fill,
                           transform=ax.transAxes)
    ax.add_patch(patch)
    ax.text(x, y, label, ha='center', va='center', color=INK,
            fontsize=11, fontweight='medium', transform=ax.transAxes)


def arrow(ax, x0, x1, y, color=MUTED):
    a = FancyArrowPatch((x0, y), (x1, y), transform=ax.transAxes,
                        arrowstyle='-|>', mutation_scale=15,
                        linewidth=1.65, color=color, shrinkA=0, shrinkB=0)
    ax.add_patch(a)


def make_figure(output_dir: Path):
    fig = plt.figure(figsize=(12.8, 5.55), facecolor='white')
    gs = fig.add_gridspec(1, 2, width_ratios=[1.13, 1], wspace=0.18,
                          left=0.065, right=0.955, top=0.82, bottom=0.145)
    ax_a = fig.add_subplot(gs[0, 0])
    ax_b = fig.add_subplot(gs[0, 1])

    # A — two possible paths; not a universal historical/AI dichotomy.
    ax_a.set_axis_off()
    ax_a.text(0, 1.065, 'A', fontweight='bold', fontsize=15, color=INK,
              transform=ax_a.transAxes)
    ax_a.text(0.055, 1.065, 'Conceptual pathways', fontsize=12.4,
              fontweight='semibold', color=INK, transform=ax_a.transAxes)

    xloc = (0.137, 0.5, 0.865)
    yl = 0.706
    yr = 0.293
    ax_a.text(0.015, 0.91, 'Pathway 1', fontsize=10.5,
              color=BLUE, fontweight='semibold', transform=ax_a.transAxes)
    ax_a.text(0.015, 0.50, 'Pathway 2', fontsize=10.5,
              color=AMBER, fontweight='semibold', transform=ax_a.transAxes)

    for x, label in zip(xloc, ['Understanding', 'Discovery', 'Verification']):
        node(ax_a, x, yl, label, BLUE, BLUE_PALE)
    arrow(ax_a, 0.255, 0.38, yl)
    arrow(ax_a, 0.62, 0.745, yl)

    for x, label, border, fill in zip(xloc,
                                     ['Discovery', 'Verification', 'Understanding'],
                                     [GREY, GREY, AMBER],
                                     [GREY_PALE, GREY_PALE, AMBER_PALE]):
        node(ax_a, x, yr, label, border, fill)
    arrow(ax_a, 0.255, 0.38, yr)
    arrow(ax_a, 0.62, 0.745, yr, AMBER)
    ax_a.text(0.865, 0.072, 'Distinct task',
              ha='center', fontsize=10.4, color=AMBER,
              transform=ax_a.transAxes)
    ax_a.plot([0.731, 0.998], [0.15, 0.15], color=AMBER,
              lw=1.4, linestyle=(0, (4, 3)), transform=ax_a.transAxes)
    ax_a.plot([0.731, 0.731], [0.131, 0.17], color=AMBER,
              lw=1.25, transform=ax_a.transAxes)
    ax_a.plot([0.998, 0.998], [0.131, 0.17], color=AMBER,
              lw=1.25, transform=ax_a.transAxes)

    # B — illustrative gap; axes have deliberately no values/ticks.
    ax_b.set_xlim(0, 1.05)
    ax_b.set_ylim(0, 1.16)
    ax_b.set_xticks([])
    ax_b.set_yticks([])
    for spine in ax_b.spines.values():
        spine.set_visible(False)
    ax_b.annotate('', xy=(1.045, 0.03), xytext=(0.03, 0.03),
                  arrowprops={'arrowstyle': '-|>', 'color': INK, 'lw': 1.2})
    ax_b.annotate('', xy=(0.045, 1.125), xytext=(0.045, 0.035),
                  arrowprops={'arrowstyle': '-|>', 'color': INK, 'lw': 1.2})
    ax_b.text(0.0, 1.065, 'B', fontweight='bold', fontsize=15, color=INK,
              transform=ax_b.transAxes)
    ax_b.text(0.078, 1.065, 'Potential divergence over time', fontsize=12.4,
              fontweight='semibold', color=INK, transform=ax_b.transAxes)
    ax_b.text(0.52, -0.072, 'Time', ha='center', fontsize=11, color=INK,
              transform=ax_b.transAxes)
    ax_b.text(-0.12, 0.52, 'Cumulative achievements (conceptual)',
              ha='center', va='center', rotation=90, fontsize=10, color=INK,
              transform=ax_b.transAxes)

    t = np.linspace(0.06, 1, 300)
    # Both hypothetical curves start together; their shapes are arbitrary.
    results = 0.10 + 0.91 * ((t - 0.06) / 0.94) ** 0.95
    understanding = 0.10 + 0.52 * ((t - 0.06) / 0.94) ** 1.0
    ax_b.fill_between(t, understanding, results,
                      where=results >= understanding,
                      color=AMBER, alpha=0.19, linewidth=0)
    ax_b.plot(t, results, color=TEAL, lw=2.7, solid_capstyle='round')
    ax_b.plot(t, understanding, color=GREY, lw=2.7, solid_capstyle='round')
    ax_b.text(0.55, 0.99, 'Production of scientific results',
              color=TEAL, fontsize=10, weight='medium', ha='center')
    ax_b.text(0.76, 0.355, 'Human understanding',
              color=GREY, fontsize=10, weight='medium', ha='center')
    tx = 0.66
    idx = int(np.argmin(np.abs(t - tx)))
    ax_b.annotate('', xy=(tx, results[idx]-0.015),
                  xytext=(tx, understanding[idx]+0.012),
                  arrowprops={'arrowstyle': '<->', 'color': AMBER, 'lw': 1.7})
    ax_b.text(0.695, 0.66, 'Potential\\nunderstanding gap',
              color=AMBER, fontsize=9.8, va='center', ha='left')

    fig.text(0.5, 0.055,
             'Illustrative conceptual models — not empirical observations or predictions',
             fontsize=9.7, ha='center', color=MUTED)
    output_dir.mkdir(parents=True, exist_ok=True)
    for suffix in ('png', 'svg', 'pdf'):
        out = output_dir / f'figure1_discovery_understanding.{suffix}'
        options = {'dpi': 320} if suffix == 'png' else {}
        fig.savefig(out, bbox_inches='tight', pad_inches=0.16, **options)
        print(f'Generated: {out}')
    plt.close(fig)


if __name__ == '__main__':
    make_figure(Path(__file__).resolve().parent)
