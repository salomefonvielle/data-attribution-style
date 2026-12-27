import sys, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, NullLocator
csv, out = sys.argv[1], sys.argv[2]
GREY, GREY2, TEXT, GRID = '#8a8f98', '#4a4f57', '#111111', '#e3e3e3'
PRES, PRES2 = '#3F4047', '#B8BABF'
plt.rcParams.update({'font.family':'Inter','font.size':10,'axes.edgecolor':GREY,'xtick.color':TEXT,'ytick.color':TEXT,
  'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False})
df = pd.read_csv(csv); df = df[df.descriptor!='RULE']
D = [('clip_b32','CLIP'),('dino','DINO'),('vit','ViT'),('sscd','SSCD'),('csd','CSD')]
fig, axs = plt.subplots(1,2,figsize=(5.0,1.85),sharey=True)
for ax,(pr,t) in zip(axs,[('nosubject','Without a subject'),('genre','Genre prompt')]):
    for i,(d,lab) in enumerate(D):
        r = df[(df.prompt==pr)&(df.descriptor==d)].iloc[0]
        a, b = float(r.median_rank_240), float(r.median_rank_kept)
        ax.plot([b,a],[i,i],color=PRES2,lw=2.2,solid_capstyle='round',zorder=1)
        ax.plot(a,i,'o',ms=5.5,mfc='white',mec=PRES,mew=1.2,zorder=2)
        ax.plot(b,i,'o',ms=5.5,color=PRES,mec='white',mew=0.8,zorder=3)
    ax.set_xscale('log'); ax.set_xlim(0.8,40)
    ax.xaxis.set_major_locator(FixedLocator([1,2,5,10,30])); ax.xaxis.set_minor_locator(NullLocator())
    ax.set_xticklabels(['1','2','5','10','30']); ax.tick_params(axis='x',length=0)
    ax.set_title(t,loc='left',fontsize=11,fontweight='bold',color=TEXT,pad=6)
    ax.grid(axis='x',color=GRID,lw=0.6); ax.set_axisbelow(True); ax.tick_params(axis='y',length=0)
    ax.set_xlabel('median rank of the influential painting',fontsize=8.5,color=GREY2)
axs[0].set_yticks(range(5)); axs[0].set_yticklabels([l for _,l in D]); axs[0].set_ylim(4.6,-0.6)
fig.tight_layout(w_pad=1.2); fig.savefig(out,dpi=300)
