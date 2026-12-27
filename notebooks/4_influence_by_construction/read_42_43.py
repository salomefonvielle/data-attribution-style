# 4.2 and 4.3 of notebook 4a, code of its section 12.2 unchanged except:
#  - the gate is 4b.1 (met for both painters, notebook 4b) instead of 4.1 of 4a;
#  - read on all 32 images of the duplicated model seed 0 per painter (16 per prompt), not only those labelled
#    influential by the 4a measure (4b: the chosen painting raises the loss on 98% / 100% of its painter's images).
import numpy as np, pandas as pd
df = pd.read_csv('data/from_kaggle/influence_by_construction/influence_by_construction_per_image.csv')
DESCRIPTORS = ['clip_b32', 'dino', 'vit', 'sscd', 'csd']
mem = {'rembrandt': {'share_lot_b_kept': 0.0, 'chosen_kept': True}, 'sisley': {'share_lot_b_kept': 1/12, 'chosen_kept': True}}
RNG = np.random.default_rng(20261228); NB = 2000
fmt = lambda e: f'{e[0]:.3f} [{e[1]:.3f}, {e[2]:.3f}]'
def boot(values_by_group, stat=np.nanmean):
    vals = [np.asarray(v, float) for v in values_by_group if len(v)]
    if not vals: return (np.nan, np.nan, np.nan)
    est = np.mean([stat(v) for v in vals])
    bs = np.mean([stat(v[RNG.integers(len(v), size=(NB, len(v)))], axis=1) if stat is np.nanmean else
                  np.array([stat(v[ix]) for ix in RNG.integers(len(v), size=(NB, len(v)))]) for v in vals], axis=0)
    lo, hi = np.nanpercentile(bs, [2.5, 97.5])
    return est, lo, hi
READ = ['sisley', 'rembrandt']
out, sup = [], {}
for prompt in ['nosubject', 'genre']:
    inf = df[(df.painter.isin(READ)) & (df.pid == prompt)]
    groups = [inf[inf.painter == p] for p in READ]
    out.append(dict(question='4.2', painter='read', prompt=prompt, measure='n images read', value=str([len(g) for g in groups])))
    n_ok = 0; part = 0
    for d in DESCRIPTORS:
        med = boot([g[f'rank24_{d}'].to_numpy() for g in groups], stat=np.nanmedian)
        pa = boot([g[f'pref_a_{d}'].to_numpy() for g in groups]); pb = boot([g[f'pref_b_{d}'].to_numpy() for g in groups])
        med480 = boot([g[f'rank480_{d}'].to_numpy() for g in groups], stat=np.nanmedian)
        a_ok, b_ok, c_ok = med[0] <= 3, pa[1] > 0.5, pb[1] > 0.5
        n_ok += a_ok and b_ok and c_ok; part += a_ok
        out += [dict(question='4.2', painter='read', prompt=prompt, measure=f'(a) median rank of the chosen painting among 24 ({d})', value=fmt(med)),
                dict(question='4.2', painter='read', prompt=prompt, measure=f'(a) median rank among 480 ({d})', value=fmt(med480)),
                dict(question='4.2', painter='read', prompt=prompt, measure=f'(b) preference over present paintings of the same genre ({d})', value=fmt(pa)),
                dict(question='4.2', painter='read', prompt=prompt, measure=f'(c) preference over absent paintings of the same genre ({d})', value=fmt(pb))]
    out += [dict(question='4.2', painter='read', prompt=prompt, measure='D-TRAK: (a) median rank among 24', value=fmt(boot([g.dtrak_rank24.to_numpy() for g in groups], stat=np.nanmedian))),
            dict(question='4.2', painter='read', prompt=prompt, measure='D-TRAK: (b) preference over present, same genre', value=fmt(boot([g.dtrak_pref_a.to_numpy() for g in groups]))),
            dict(question='4.2', painter='read', prompt=prompt, measure='D-TRAK: (c) preference over absent, same genre', value=fmt(boot([g.dtrak_pref_b.to_numpy() for g in groups])))]
    sup[prompt] = 'supported' if n_ok >= 3 else ('partly supported (sees the painting, confuses it with look-alikes)' if part >= 3 else 'not supported')
    out.append(dict(question='4.2', painter='read', prompt=prompt, measure='rule: (a), (b), (c) for at least 3 of 5 descriptors', value=f'{n_ok} of 5 ({sup[prompt]})'))
    n_help = 0
    for d in DESCRIPTORS:
        m24 = boot([g[f'rank24_{d}'].to_numpy() for g in groups], stat=np.nanmedian)
        mk = boot([g[f'rank_kept_{d}'].to_numpy() for g in groups], stat=np.nanmedian)
        n_help += (m24[0] - mk[0]) >= 1
        out.append(dict(question='4.3', painter='read', prompt=prompt, measure=f'median rank among the 12 kept by the membership test ({d}); among 24 for comparison', value=f'{fmt(mk)}; {fmt(m24)}'))
    out.append(dict(question='4.3', painter='read', prompt=prompt, measure='D-TRAK: median rank among the 12 kept', value=fmt(boot([g.dtrak_rank_kept.to_numpy() for g in groups], stat=np.nanmedian))))
    out.append(dict(question='4.3', painter='read', prompt=prompt, measure='rule: median rank improves by at least 1 for at least 3 of 5 descriptors', value=f'{n_help} of 5 ({"presence helps" if n_help >= 3 else "presence does not help"})'))
for p in READ:
    out.append(dict(question='4.3', painter=p, prompt='all', measure='membership: share of lot B among the 12 kept; chosen painting kept', value=f"{mem[p]['share_lot_b_kept']:.3f}; {mem[p]['chosen_kept']}"))
S = pd.DataFrame(out); S.to_csv('results/tables/4_influence_by_construction/influence_by_construction_42_43.csv', index=False)
pd.set_option('display.max_colwidth', 120); pd.set_option('display.width', 230)
print(S.to_string(index=False))
for prompt, v in sup.items(): print(f'4.2 ({prompt}):', v)
