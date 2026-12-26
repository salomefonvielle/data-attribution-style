"""Figures of the report, drawn from the tables in results/tables/.

Run from the repository root:  python results/figures/make_figures.py
Writes results/figures/fig_levels.pdf, fig_crossed.pdf and fig_all_methods.pdf.
"""
import os
import re

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
TABLES = os.path.join(HERE, '..', 'tables', '2_understanding')
TABLES3 = os.path.join(HERE, '..', 'tables', '3_beyond_similarity')

BLUE, ORANGE = '#257de0', '#f47230'          # categorical slots 1 and 2 of the reference palette
TEXT, TEXT2, GRID = '#191919', '#666666', '#e5e5e5'
plt.rcParams.update({'font.family': 'sans-serif', 'font.size': 7, 'axes.edgecolor': TEXT2, 'axes.labelcolor': TEXT,
                     'xtick.color': TEXT2, 'ytick.color': TEXT, 'axes.spines.top': False, 'axes.spines.right': False,
                     'pdf.fonttype': 42})

DESCRIPTORS = [('clip_b32', 'CLIP'), ('dino', 'DINO'), ('vit', 'ViT'), ('sscd', 'SSCD'), ('csd', 'CSD')]


def interval(cell):
    """'6.34 [6.20, 6.47]' -> (6.34, 6.20, 6.47)."""
    return tuple(float(x) for x in re.findall(r'[\d.]+', cell)[:3])


# ---- Figure 1: what the metrics react to (crossed experiment, notebook 2d)
crossed = pd.read_csv(os.path.join(TABLES, 'crossed_use_style_subject.csv'))
GROUPS = [('use, same subject (U+ vs N+)', 'Use\nused vs unused, same painter and subject'),
          ('style, same subject (N+ vs O+)', 'Style\nsame painter vs other painters, same subject'),
          ('subject, other painters (O+ vs O-)', 'Subject\nprompt subject vs other subject, other painters'),
          ('subject trap (N+ vs U-)', 'Subject trap\nunused with the subject vs used without it')]
fig, ax = plt.subplots(figsize=(3.33, 4.0))
y, ticks, labels = 0, [], []
for g, (key, title) in enumerate(GROUPS):
    ax.text(0.385, y - 0.1, title.split('\n')[0], fontsize=7, fontweight='bold', color=TEXT, ha='left', va='top',
            bbox=dict(facecolor='white', edgecolor='none', pad=0.3))
    ax.text(0.385, y - 1.1, title.split('\n')[1], fontsize=6, color=TEXT2, ha='left', va='top',
            bbox=dict(facecolor='white', edgecolor='none', pad=0.3))
    y -= 2.4
    for d, name in DESCRIPTORS:
        r = crossed[(crossed.comparison == key) & (crossed.descriptor == d)].iloc[0]
        ax.plot([r.ci_low, r.ci_high], [y, y], color=BLUE, lw=1.5, solid_capstyle='round')
        ax.plot(r.prob_first_ranked_higher, y, 'o', ms=4, color=BLUE, mec='white', mew=0.8)
        ticks.append(y); labels.append(name); y -= 1
    y -= 0.6
ax.axvline(0.5, color=TEXT2, lw=0.8, ls='--')
ax.text(0.5, y + 0.5, 'no effect', fontsize=6, color=TEXT2, ha='center', va='bottom')
ax.set_yticks(ticks); ax.set_yticklabels(labels); ax.tick_params(axis='y', length=0)
ax.set_xlim(0.38, 0.86); ax.set_ylim(y - 0.2, 0.2)
ax.set_xlabel('Probability that a painting of the first group\nis ranked above one of the second (0.5: no effect)')
ax.grid(axis='x', color=GRID, lw=0.6); ax.set_axisbelow(True); ax.spines['left'].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(HERE, 'fig_crossed.pdf'))
plt.close(fig)

# ---- Figure 2: error rate of every method among the painter's 24 paintings (chance 50 %)
top12 = pd.read_csv(os.path.join(TABLES, 'top12_used_lot.csv')).set_index('descriptor')
nosub = pd.read_csv(os.path.join(TABLES3, 'no_subject_summary.csv')).set_index('descriptor')
def first_interval(name):
    # these two tables were copied from printed logs, without quotes: '<label>,<painters>,6.34 [6.20, 6.47],...'
    rows = {}
    for line in open(os.path.join(TABLES3, name)).read().splitlines()[1:]:
        label, _, rest = line.split(',', 2)
        rows[label] = re.search(r'[\d.]+ \[[\d.]+, [\d.]+\]', rest).group(0)
    return rows
dtrak, member = first_interval('dtrak_pilot_summary.csv'), first_interval('membership_summary.csv')
err = lambda v, lo, hi: (100 * (1 - v / 12), 100 * (1 - hi / 12), 100 * (1 - lo / 12))   # used among 12 -> error rate
share = lambda v, lo, hi: err(12 * v, 12 * lo, 12 * hi)                                    # share of the used lot -> error rate
ROWS = [('Features, our prompts (CSD)', share(*interval(top12.loc['csd', 'used_lot_in_top12'])), BLUE),
        ('Features, no subject (SSCD)', err(*interval(nosub.loc['sscd', 'main_used_among_12_per_image'])), BLUE),
        ('D-TRAK, 5 painters', err(*interval(dtrak['D-TRAK (lambda 0.1)'])), BLUE),
        ("Model's loss alone", err(*interval(member["main: this model's loss"])), ORANGE),
        ('Base model minus model', err(*interval(member['third: base model minus this model'])), ORANGE),
        ("Other model minus model", err(*interval(member['second: other model minus this model'])), ORANGE)]
fig, ax = plt.subplots(figsize=(3.33, 2.4))
for i, (name, (v, lo, hi), c) in enumerate(ROWS):
    ax.barh(i, v, height=0.55, color=c)
    if hi > lo:
        ax.plot([lo, hi], [i, i], color=TEXT, lw=0.8)
    ax.text(max(v, hi) + 2, i, f'{v:.0f}%', va='center', fontsize=7, color=TEXT)
ax.axvline(50, color=TEXT2, lw=0.8, ls='--')
ax.text(50.8, len(ROWS) - 0.55, 'chance', fontsize=6, color=TEXT2, ha='left', va='bottom')
ax.set_yticks(range(len(ROWS))); ax.set_yticklabels([r[0] for r in ROWS]); ax.tick_params(axis='y', length=0)
ax.set_ylim(len(ROWS) - 0.4, -0.6); ax.set_xlim(0, 60)
ax.set_xlabel("Error rate (%)")
ax.grid(axis='x', color=GRID, lw=0.6); ax.set_axisbelow(True); ax.spines['left'].set_visible(False)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=BLUE, label='from generated images'), Patch(color=ORANGE, label='from the model')],
          loc='lower center', bbox_to_anchor=(0.35, 1.0), ncol=2, fontsize=6, frameon=False)
fig.tight_layout()
fig.savefig(os.path.join(HERE, 'fig_all_methods.pdf'))
plt.close(fig)
# ---- Figure 0: the paper's method at three levels of difficulty (notebook 1g, section 5)
lv = pd.read_csv(os.path.join(HERE, '..', 'tables', '1_evaluation_on_our_data', 'paper_method_levels.csv'))
lv = lv[(lv.method == 'raw') & (lv.prompts == 'gpt')]
N = {1: 252, 2: 228, 3: 24}
fig, ax = plt.subplots(figsize=(3.33, 1.6))
ratios = {}
# one colour per feature (Okabe-Ito palette, readable with colour-vision deficiencies), in a fixed order
COLOURS = {'CLIP': '#0072B2', 'DINO': '#E69F00', 'ViT': '#009E73', 'SSCD': '#D55E00', 'CSD': '#CC79A7'}
for d, name in DESCRIPTORS:
    r = [interval(lv[(lv.descriptor == d) & (lv.level == k)].recall10.iloc[0])[0] / (10 / N[k]) for k in (1, 2, 3)]
    ratios[name] = r
    ax.plot([1, 2, 3], r, color=COLOURS[name], lw=1.2, zorder=2, label=name, marker='o', ms=4, mec='white', mew=0.8)
for k in (1, 2, 3):
    vals = [ratios[n][k - 1] for n in ratios]
    lo, hi = min(vals), max(vals)
    txt = f'{lo:.1f} to {hi:.1f}' if k < 3 else f'{lo:.2f} to {hi:.2f}'
    ax.text(k + 0.08, hi * 1.08, txt + ' \u00d7', fontsize=6.5, color=TEXT, ha='left', va='bottom')
ax.axhline(1, color=TEXT2, lw=0.8, ls='--', zorder=1)
ax.text(0.8, 0.93, 'chance', fontsize=6, color=TEXT2, ha='left', va='top')
ax.set_xticks([1, 2, 3])
ax.set_xticklabels(['1: other styles\n252 candidates', '2: same style\n228 candidates', '3: same painter\n24 candidates'])
ax.tick_params(axis='x', length=0)
ax.set_xlim(0.75, 3.5); ax.set_yscale('log'); ax.set_ylim(0.75, 12)
ax.set_yticks([1, 2, 4, 8]); ax.set_yticklabels(['1\u00d7', '2\u00d7', '4\u00d7', '8\u00d7']); ax.minorticks_off()
ax.set_ylabel('Recall@10 / chance')
ax.legend(loc='upper right', fontsize=6, frameon=False, handlelength=2.2, numpoints=1, markerscale=0.8, borderaxespad=0.2, labelspacing=0.3)
ax.grid(axis='y', color=GRID, lw=0.6); ax.set_axisbelow(True)
fig.tight_layout()
fig.savefig(os.path.join(HERE, 'fig_levels.pdf'))
plt.close(fig)
print('ratios to chance:', {n: [round(x, 2) for x in r] for n, r in ratios.items()})
print('written: fig_levels.pdf, fig_crossed.pdf, fig_all_methods.pdf')
