# Rule 4c (fixed in the header of 4c_presence_among_impressionists_colab.ipynb before any loss was computed)
import sys, numpy as np, pandas as pd
LOSS, IBC = "data/from_colab/presence_among_impressionists", "data/from_kaggle/influence_by_construction"   # run from the repository root
IMP = ['caillebotte', 'cassatt', 'degas', 'loiseau', 'maufra', 'monet', 'morisot', 'pissarro', 'renoir', 'sisley']
DES = ['clip_b32', 'dino', 'vit', 'sscd', 'csd']
m = np.load(f'{LOSS}/sisley_mem_dup_s0_240.npz'); b = np.load(f'{LOSS}/sisley_mem_base_240.npz')
files = [str(f) for f in m['files']]; assert files == [str(f) for f in b['files']] and len(files) == 240
score = b['L'].mean(axis=(1, 2)) - m['L'].mean(axis=(1, 2))       # base minus customised model (3c)
cand = pd.DataFrame({'file': ['lots/' + f for f in files], 'score': score})
cand['painter'] = cand.file.str.split('/').str[1]; cand['lot'] = cand.file.str.split('/').str[2].str[0]
kept = cand.nlargest(12, 'score')
print('12 kept:', 'sisley A', int(((kept.painter == 'sisley') & (kept.lot == 'A')).sum()),
      '| sisley B', int(((kept.painter == 'sisley') & (kept.lot == 'B')).sum()), '| other painters', int((kept.painter != 'sisley').sum()))
CHOSEN = 'lots/sisley/A_00.jpg'
chosen_kept = CHOSEN in set(kept.file); print('A_00 kept:', chosen_kept)
s24 = cand[cand.painter == 'sisley'].nlargest(12, 'score'); print('control, among the 24 of sisley: share of lot B in the 12 highest =', round((s24.lot == 'B').mean(), 3))
ix = pd.read_csv(f'{IBC}/index_paintings.csv'); gen = pd.read_csv(f'{IBC}/generated.csv')
rows = gen[gen.tag == 'sisley_dup_s0'].sort_values('i')
pos = {f: k for k, f in enumerate(ix.file)}
ci = [pos[f] for f in cand.file]; ki = [pos[f] for f in kept.file]; c0 = pos[CHOSEN]
out = []
for prompt in ['nosubject', 'genre']:
    sel = rows[rows.pid == prompt].index.values
    n_help = 0
    for d in DES:
        G = np.load(f'{IBC}/feats/{d}_generated.npy'); P = np.load(f'{IBC}/feats/{d}_paintings.npy')
        G = G / np.linalg.norm(G, axis=1, keepdims=True); P = P / np.linalg.norm(P, axis=1, keepdims=True)
        S = G[sel] @ P.T
        r240 = (S[:, ci] > S[:, [c0]]).sum(1) + 1
        rk = (S[:, ki] > S[:, [c0]]).sum(1) + 1 if chosen_kept else np.full(len(sel), np.nan)
        m240, mk = np.median(r240), np.median(rk)
        ok = chosen_kept and (m240 - mk) >= 1; n_help += ok
        out.append(dict(prompt=prompt, descriptor=d, median_rank_240=m240, median_rank_kept=mk, improves_by_1=ok))
    out.append(dict(prompt=prompt, descriptor='RULE', median_rank_240=np.nan, median_rank_kept=np.nan, improves_by_1=f'{n_help} of 5: ' + ('presence helps' if n_help >= 3 else 'presence does not help')))
R = pd.DataFrame(out); print(R.to_string(index=False)); R.to_csv('results/tables/4_influence_by_construction/presence_among_impressionists.csv', index=False)
kept.to_csv('results/tables/4_influence_by_construction/presence_among_impressionists_kept.csv', index=False)
