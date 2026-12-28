import re, sys, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
# Fig. 2 of the poster: Recall@10 / chance at the three levels, mean of the three features that have the
# authors' mapper (CLIP, DINO, ViT), without and with it. ChatGPT prompts, 10 impressionists.
csv=sys.argv[1]; out=sys.argv[2]
GREY, GREY2, TEXT, GRID, DARK = '#8a8f98', '#4a4f57', '#111111', '#e3e3e3', '#111111'
plt.rcParams.update({'font.family':'Inter','font.size':13,'axes.edgecolor':GREY,'axes.labelcolor':TEXT,
  'xtick.color':TEXT,'ytick.color':TEXT,'axes.spines.top':False,'axes.spines.right':False})
F=['clip_b32','dino','vit']; N={1:252,2:228,3:24}
first=lambda c: float(re.findall(r'[\d.]+',c)[0])
lv=pd.read_csv(csv); lv=lv[lv.prompts=='gpt']
def mean_curve(method):
    return [sum(first(lv[(lv.descriptor==d)&(lv.method==method)&(lv.level==k)].recall10.iloc[0])/(10/N[k]) for d in F)/len(F) for k in (1,2,3)]
raw, mp = mean_curve('raw'), mean_curve("authors' mapper")
fig,ax=plt.subplots(figsize=(4.86,2.5))
ax.plot([1,2,3],raw,color=GREY,lw=2.4,marker='o',ms=6,mec='white',mew=0.8,zorder=3)
ax.plot([1,2,3],mp,color=DARK,lw=2.4,marker='o',ms=6,mec='white',mew=0.8,zorder=2,ls=(0,(4,2)))
ax.text(0.92,raw[0]/1.13,'without mapper',fontsize=11,color=GREY2,ha='right',va='center')
ax.text(0.92,mp[0]*1.12,'with mapper',fontsize=11,color=TEXT,ha='right',va='center')
for k in (1,2,3):
    a,b=raw[k-1],mp[k-1]
    t=f'{a:.1f}× → {b:.1f}×' if k<3 else f'{a:.2f}× → {b:.2f}×'
    ax.text(k,max(a,b)*1.28,t,fontsize=12,color=TEXT,ha='center',va='bottom',fontweight='bold' if k==3 else None)
import matplotlib.transforms as mt
tr=mt.blended_transform_factory(ax.transData,ax.transAxes)
for x in (1.5,2.5): ax.plot([x,x],[-0.03,-0.17],transform=tr,color=GREY,lw=1.2,clip_on=False)
ax.axhline(1,color=GREY2,lw=1,ls='--',zorder=1); ax.text(1.05,1.04,'chance',fontsize=12,color=GREY2,ha='left',va='bottom')
ax.set_xticks([1,2,3]); ax.set_xticklabels(['other styles','same style','same painter'],fontsize=12); ax.tick_params(axis='x',length=0,pad=3)
ax.set_xlim(0.05,3.55); ax.set_yscale('log'); ax.set_ylim(0.8,14)
ax.set_yticks([1,2,4,8]); ax.set_yticklabels(['1×','2×','4×','8×']); ax.minorticks_off()
ax.set_ylabel('Recall@10 / chance',fontsize=11); ax.grid(axis='y',color=GRID,lw=0.6); ax.set_axisbelow(True)
fig.tight_layout(); fig.savefig(out,dpi=288,bbox_inches='tight',pad_inches=0.03)
print([round(x,2) for x in raw],[round(x,2) for x in mp])
