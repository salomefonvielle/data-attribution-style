# Twin images, with and without the painting made influential (descriptive, added on 28 December 2026).
# Written before reading the result, after the illustration of the report (Rembrandt img_16) was chosen, to check
# that it is not an exception. For each painter and each of the 32 generation slots i (same prompt, same seed),
# compare the image of a model trained with the painting copied 5 times (dup_s0, and dup_s1, dup_s2 as a check)
# with the image of the model trained without it (loo, model of 3d): is the first more similar to the painting?
# Reported: share of the 32 pairs, per descriptor (chance 0.5). No rule: influence is measured by the loss (4b).
# Inputs: data/from_kaggle/influence_by_construction/ (features of the 4a run). Run from the repository root.
import numpy as np, pandas as pd
D = 'data/from_kaggle/influence_by_construction'
gen = pd.read_csv(f'{D}/generated.csv'); idx = pd.read_csv(f'{D}/index_paintings.csv')
CHOSEN = {'sisley': 'lots/sisley/A_00.jpg', 'rembrandt': 'lots/rembrandt/A_01.jpg'}
DESCRIPTORS = ['clip_b32', 'dino', 'vit', 'sscd', 'csd']
rows = []
for d in DESCRIPTORS:
    G = np.load(f'{D}/feats/{d}_generated.npy').astype(np.float64); P = np.load(f'{D}/feats/{d}_paintings.npy').astype(np.float64)
    for p, f in CHOSEN.items():
        j = int(np.flatnonzero(idx.file.to_numpy() == f)[0])
        def sims(tag):
            sub = gen[gen.tag == f'{p}_{tag}'].sort_values('i'); assert len(sub) == 32
            return G[sub.index.to_numpy()] @ P[j], sub.pid.to_numpy()
        s_loo, pid = sims('loo')
        for t in ['dup_s0', 'dup_s1', 'dup_s2']:
            s_dup, _ = sims(t)
            win = s_dup > s_loo
            rows.append(dict(painter=p, descriptor=d, model_with=t, pairs=32, share_closer_with=win.mean(),
                             share_no_subject=win[pid == 'nosubject'].mean(), share_subject_prompt=win[pid != 'nosubject'].mean()))
df = pd.DataFrame(rows)
df.to_csv('results/tables/4_influence_by_construction/twins_with_without.csv', index=False)
pd.set_option('display.width', 200)
print(df.round(3).to_string(index=False))
print('\nRembrandt, subject prompt, img_16 (the illustration):')
for d in DESCRIPTORS:
    G = np.load(f'{D}/feats/{d}_generated.npy').astype(np.float64); P = np.load(f'{D}/feats/{d}_paintings.npy').astype(np.float64)
    j = int(np.flatnonzero(idx.file.to_numpy() == CHOSEN['rembrandt'])[0])
    a = gen[(gen.tag == 'rembrandt_dup_s0') & (gen.i == 16)].index[0]; b = gen[(gen.tag == 'rembrandt_loo') & (gen.i == 16)].index[0]
    print(d, round(float(G[a] @ P[j]), 3), round(float(G[b] @ P[j]), 3))
