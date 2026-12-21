"""Figures from the tables written by notebooks 07 (evaluation) and 08 (mapper).

    python src/make_figures.py results/tables results/figures

Every figure is drawn from one csv table and nothing else. A figure whose table is missing is skipped and reported.
Values written `estimate [low, high]` are an estimate with its 95 % bootstrap interval (see docs/protocol.md).
"""
import os
import re
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BLUE, ORANGE, AQUA, YELLOW = '#257de0', '#f47230', '#00b894', '#f2a600'
INK, INK2, GRID = '#191919', '#666666', '#e6e6e6'
plt.rcParams.update({'font.size': 9, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.labelcolor': INK2,
                     'axes.edgecolor': GRID, 'xtick.color': INK2, 'ytick.color': INK, 'axes.titlesize': 10,
                     'axes.titleweight': 'bold', 'axes.titlelocation': 'left', 'figure.dpi': 100, 'savefig.dpi': 200,
                     'savefig.bbox': 'tight', 'legend.frameon': False, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.spines.left': False})

NAME = {'clip_b32': 'CLIP ViT-B/32', 'clip_b16': 'CLIP ViT-B/16', 'dino': 'DINO', 'vit': 'ViT', 'csd': 'CSD', 'sscd': 'SSCD',
        'texture_meanstd': 'Texture (mean, std)', 'texture_gram': 'Texture (Gram)'}
GROUPS = {'impressionist': ['monet', 'renoir', 'pissarro', 'degas', 'sisley', 'morisot', 'cassatt', 'caillebotte', 'loiseau', 'maufra']}


def nice(s):
    for k in sorted(NAME, key=len, reverse=True): s = s.replace(k, NAME[k])
    return s


def ci(x):
    """'0.106 [0.084, 0.130]' -> (0.106, 0.084, 0.130); a bare number -> (x, nan, nan)."""
    m = re.match(r'\s*(-?[\d.]+)\s*\[\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*\]', str(x))
    if m: return tuple(float(g) for g in m.groups())
    try: return float(x), np.nan, np.nan
    except ValueError: return np.nan, np.nan, np.nan


def dots(ax, labels, series, ref=None, xlabel=None, offsets=True):
    """Horizontal dot plot with intervals. series: list of (name, color, list of 'estimate [low, high]')."""
    n, k = len(labels), len(series)
    for j, (name, color, values) in enumerate(series):
        dy = (j - (k - 1) / 2) * 0.24 if offsets else 0
        v = np.array([ci(x) for x in values])
        y = np.arange(n) + dy
        ok = np.isfinite(v[:, 1])
        ax.hlines(y[ok], v[ok, 1], v[ok, 2], color=color, lw=2, zorder=2)
        ax.scatter(v[:, 0], y, s=34, color=color, edgecolor='white', linewidth=1, zorder=3, label=name)
    if ref is not None: ax.axvline(ref, color=INK2, lw=1, ls=(0, (3, 3)), zorder=1)
    ax.set_yticks(range(n)); ax.set_yticklabels(labels); ax.invert_yaxis(); ax.set_ylim(n - 0.5, -0.6)
    ax.grid(axis='x', color=GRID, lw=0.8); ax.set_axisbelow(True); ax.tick_params(length=0)
    if xlabel: ax.set_xlabel(xlabel)


def legend(ax, **kw): ax.legend(loc='lower right', handletextpad=0.2, borderaxespad=0.2, **kw)


def fig_effect_of_training(T, out):
    df = pd.read_csv(f'{T}/step2c_effect_of_training.csv')
    df = df.iloc[np.argsort([-ci(x)[0] for x in df.effect])]
    fig, ax = plt.subplots(figsize=(6.2, 0.36 * len(df) + 1.1))
    dots(ax, [NAME.get(d, d) for d in df.descriptor], [('all prompts', BLUE, df.effect)], ref=0,
         xlabel='lot A ranked before lot B: images of model A minus images of model B')
    ax.set_title('Trace of the paintings used for training (0 = no trace)')
    fig.savefig(out); plt.close(fig)


def fig_represented_vs_manner(T, out):
    df = pd.read_csv(f'{T}/step2a_represented_and_manner.csv')
    df = df.iloc[np.argsort([-ci(x)[0] for x in df.effect_represented])]
    fig, ax = plt.subplots(figsize=(6.6, 0.42 * len(df) + 1.2))
    dots(ax, [NAME.get(d, d) for d in df.descriptor],
         [('what is represented (subject the painter paints, minus one he does not)', BLUE, df.effect_represented),
          ("the painter's manner (his model, minus no style)", ORANGE, df.effect_manner_subjects)], ref=0,
         xlabel="change in the share of the painter's paintings among the 10 most similar")
    ax.set_title('What makes a descriptor find the painter')
    ax.legend(loc='upper center', bbox_to_anchor=(0.4, -0.2), ncol=1, handletextpad=0.2)
    fig.savefig(out); plt.close(fig)


def fig_fame(T, out, keep=('csd', 'dino', 'sscd', 'clip_b32')):
    df = pd.read_csv(f'{T}/step2b_name_and_fame.csv')
    df = df[df.descriptor.isin(keep)].set_index('descriptor').loc[[d for d in keep if d in set(df.descriptor)]]
    fig, axes = plt.subplots(1, 2, figsize=(9, 0.5 * len(df) + 1.3), sharey=True)
    for ax, col, title in [(axes[0], 'name_minus_nostyle', "Painter's name in the prompt, minus no style"),
                           (axes[1], 'model_minus_name', "Our model, minus the painter's name")]:
        dots(ax, [NAME.get(d, d) for d in df.index],
             [('famous painters', BLUE, df[f'{col}_famous']), ('lesser-known painters', ORANGE, df[f'{col}_lesser'])], ref=0)
        ax.set_title(title, fontsize=9.5)
    fig.subplots_adjust(wspace=0.08)
    fig.supxlabel("difference in the share of the painter's paintings among the 10 most similar", fontsize=9, color=INK2, y=-0.04)
    axes[0].legend(loc='upper center', bbox_to_anchor=(1.05, -0.3), ncol=2, handletextpad=0.2)
    fig.savefig(out); plt.close(fig)


def fig_recall(T, out):
    df = pd.read_csv(f'{T}/step3_recall_and_pairs.csv')
    order = [('single', 'One descriptor'), ('control', 'Two stages, one descriptor (control)'),
             ('two stages', 'Two stages, two descriptors (fixed in advance)'), ('weighted sum', 'Weighted sum (fixed in advance)'),
             ('exploratory', 'Exploratory (added after the first results)')]
    labels, values, heads = [], [], []
    for kind, title in order:
        d = df[df.kind == kind]
        if not len(d): continue
        d = d.iloc[np.argsort([-ci(x)[0] for x in d.recall10])]
        heads.append((len(labels), title)); labels.append(''); values.append('nan')
        labels += [nice(m) for m in d.method]; values += list(d.recall10)
    fig, ax = plt.subplots(figsize=(6.8, 0.25 * len(labels) + 1.0))
    dots(ax, labels, [('Recall@10', BLUE, values)], xlabel='Recall@10 (chance 0.02; right painter and random paintings 0.42)')
    for i, title in heads: ax.text(0, i, title, transform=ax.get_yaxis_transform(), fontweight='bold', va='center', ha='left', fontsize=8.5)
    ctrl = df[df.method == 'csd then csd']
    if len(ctrl):
        ax.axvline(ci(ctrl.recall10.iloc[0])[0], color=INK2, lw=1, ls=(0, (3, 3)), zorder=1)
        ax.text(ci(ctrl.recall10.iloc[0])[0], -0.75, 'control: CSD then CSD', color=INK2, fontsize=7.5, ha='center', va='bottom')
    ax.set_xlim(left=0); ax.tick_params(axis='y', labelsize=8)
    ax.set_title('Finding the 12 training paintings among 480', pad=16)
    fig.savefig(out); plt.close(fig)


def fig_confusion(T, out, d='csd'):
    C = pd.read_csv(f'{T}/confusion_{d}.csv', index_col=0)
    first = [p for p in GROUPS['impressionist'] if p in C.index]
    names = first + [p for p in C.index if p not in first]
    M = C.loc[names, names].to_numpy()
    fig, ax = plt.subplots(figsize=(7.4, 6.6))
    im = ax.imshow(M, cmap='Blues', vmin=0, vmax=max(0.5, float(M.max())))
    ax.set_xticks(range(len(names))); ax.set_xticklabels([n.replace('_', ' ') for n in names], rotation=90)
    ax.set_yticks(range(len(names))); ax.set_yticklabels([n.replace('_', ' ') for n in names])
    ax.set_xticks(np.arange(-.5, len(names)), minor=True); ax.set_yticks(np.arange(-.5, len(names)), minor=True)
    ax.grid(which='minor', color='white', lw=2); ax.tick_params(which='both', length=0)
    for s in ax.spines.values(): s.set_visible(False)
    k = len(first)
    if 0 < k < len(names):
        ax.axhline(k - .5, color=INK, lw=1); ax.axvline(k - .5, color=INK, lw=1)
    for i in range(len(names)):
        ax.text(i, i, f'{M[i, i]:.2f}'.lstrip('0'), ha='center', va='center', fontsize=6.5, color='white' if M[i, i] > 0.3 else INK)
    ax.set_xlabel('painter of the paintings found (first 10: impressionists)'); ax.set_ylabel("images of this painter's models", color=INK2)
    ax.set_title(f'Where the 10 most similar paintings come from ({NAME.get(d, d)})')
    cb = fig.colorbar(im, ax=ax, shrink=0.6, pad=0.02); cb.outline.set_visible(False); cb.ax.tick_params(length=0)
    cb.set_label('share of the 10 most similar paintings')
    fig.savefig(out); plt.close(fig)


def fig_training_length(T, out, keep=('csd', 'sscd', 'dino', 'clip_b32')):
    df = pd.read_csv(f'{T}/side_training_length.csv').set_index('descriptor')
    cols = sorted([c for c in df.columns if c.startswith('effect_')], key=lambda c: int(c.split('_')[1]))
    steps = [int(c.split('_')[1]) for c in cols]
    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    x = np.arange(len(steps))
    for j, (d, color) in enumerate(zip([d for d in keep if d in df.index], [BLUE, ORANGE, AQUA, YELLOW])):
        v = np.array([ci(df.loc[d, c]) for c in cols]); dx = (j - 1.5) * 0.05
        ax.vlines(x + dx, v[:, 1], v[:, 2], color=color, lw=1.5, zorder=2)
        ax.plot(x + dx, v[:, 0], color=color, lw=2, marker='o', ms=6, mec='white', mew=1, zorder=3, label=NAME.get(d, d))
    ax.axhline(0, color=INK2, lw=1, ls=(0, (3, 3)))
    ax.set_xticks(x); ax.set_xticklabels([f'{s} steps' for s in steps]); ax.tick_params(length=0); ax.set_xlim(-0.3, len(steps) - 0.7)
    ax.grid(axis='y', color=GRID, lw=0.8); ax.set_axisbelow(True)
    ax.set_ylabel('effect of training'); ax.set_title('Longer training, three painters (wide intervals)')
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.12), ncol=4, handletextpad=0.4, columnspacing=1.2)
    fig.savefig(out); plt.close(fig)


def fig_mapper_unseen(T, out):
    fig_mapper(T, out, file='mapper_unseen_candidates.csv', title='Learned mapper, tested on 96 paintings it has never seen (5 folds of 4 painters)', recall_title='Recall@10 (chance 0.10)')


def fig_mapper(T, out, file='mapper.csv', title='Learned mapper, leave one painter out: 480 candidates, 456 of them seen in training',
               recall_title='Recall@10 (chance 0.02)'):
    df = pd.read_csv(f'{T}/{file}')
    sets = list(dict.fromkeys(df.features))
    methods = [m for m in ['raw', 'mapper, temperature 1.0', 'mapper, temperature 0.1'] if m in set(df.method)]
    label = {'raw': 'descriptor as it is', 'mapper, temperature 1.0': "learned mapper, the paper's setting (temperature 1)",
             'mapper, temperature 0.1': 'learned mapper, temperature 0.1'}
    fig, axes = plt.subplots(1, 2, figsize=(9.4, 0.5 * len(sets) + 1.7), sharey=True)
    fig.suptitle(title, x=0.125, ha='left', fontsize=10, fontweight='bold', y=1.0)
    for ax, col, sub, ref in [(axes[0], 'recall10', recall_title, None),
                                (axes[1], 'effect_of_training', 'Effect of training', 0)]:
        series = []
        for m, color in zip(methods, [BLUE, ORANGE, AQUA]):
            d = df[df.method == m].set_index('features')
            series.append((label[m], color, [d.loc[s, col] if s in d.index else 'nan' for s in sets]))
        dots(ax, [nice(s) for s in sets], series, ref=ref)
        ax.set_title(sub, fontsize=9.5, fontweight='normal')
    axes[0].set_xlim(left=0)
    fig.subplots_adjust(wspace=0.08)
    axes[0].legend(loc='upper left', bbox_to_anchor=(0, -0.1 - 0.25 / len(sets)), ncol=1, handletextpad=0.2)
    fig.savefig(out); plt.close(fig)


FIGURES = [('fig1_effect_of_training', fig_effect_of_training), ('fig2_represented_vs_manner', fig_represented_vs_manner),
           ('fig3_fame', fig_fame), ('fig4_recall', fig_recall), ('fig5_confusion_csd', fig_confusion),
           ('fig6_training_length', fig_training_length), ('fig7_mapper', fig_mapper),
           ('fig8_mapper_unseen_candidates', fig_mapper_unseen)]


def main(tables, out):
    os.makedirs(out, exist_ok=True)
    done = {}
    for name, f in FIGURES:
        try:
            f(tables, f'{out}/{name}.png'); done[name] = 'ok'
        except FileNotFoundError as e:
            done[name] = f'skipped, table missing: {os.path.basename(str(e.filename))}'
    for k, v in done.items(): print(f'{k}: {v}')
    return done


if __name__ == '__main__':
    main(*(sys.argv[1:3] if len(sys.argv) >= 3 else ['results/tables', 'results/figures']))
