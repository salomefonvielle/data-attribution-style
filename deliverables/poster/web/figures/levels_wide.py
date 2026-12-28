import re, sys, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
csv=sys.argv[1]; out=sys.argv[2]
GREY, GREY2, TEXT, GRID = '#8a8f98', '#4a4f57', '#111111', '#e3e3e3'
plt.rcParams.update({'font.family':'Inter','font.size':13,'axes.edgecolor':GREY,'axes.labelcolor':TEXT,
  'xtick.color':TEXT,'ytick.color':TEXT,'axes.spines.top':False,'axes.spines.right':False})
D=[('clip_b32','CLIP'),('dino','DINO'),('vit','ViT'),('sscd','SSCD'),('csd','CSD')]
iv=lambda c: tuple(float(x) for x in re.findall(r'[\d.]+',c)[:3])
lv=pd.read_csv(csv); lv=lv[(lv.method=='raw')&(lv.prompts=='gpt')]
N={1:252,2:228,3:24}
fig,ax=plt.subplots(figsize=(4.86,2.5)); allr=[]
for d,_ in D:
    r=[iv(lv[(lv.descriptor==d)&(lv.level==k)].recall10.iloc[0])[0]/(10/N[k]) for k in (1,2,3)]
    allr.append(r); ax.plot([1,2,3],r,color=GREY,lw=2,marker='o',ms=6,mec='white',mew=0.8,zorder=2)
for k in (1,2,3):
    v=[r[k-1] for r in allr]
    t=f'{min(v):.1f} to {max(v):.1f}\u00d7' if k<3 else f'{min(v):.2f} to {max(v):.2f}\u00d7'
    ax.text(k,max(v)*1.32,t,fontsize=13,color=TEXT,ha='center',va='bottom',fontweight='bold' if k==3 else None)
ax.axhline(1,color=GREY2,lw=1,ls='--',zorder=1); ax.text(0.65,1.04,'chance',fontsize=12,color=GREY2,ha='left',va='bottom')
ax.set_xticks([1,2,3]); ax.set_xticklabels(['other styles','same style','same painter']); ax.tick_params(axis='x',length=0,pad=3)
ax.set_xlim(0.45,3.55); ax.set_yscale('log'); ax.set_ylim(0.8,13)
ax.set_yticks([1,2,4,8]); ax.set_yticklabels(['1\u00d7','2\u00d7','4\u00d7','8\u00d7']); ax.minorticks_off()
ax.set_ylabel('Recall@10 / chance',fontsize=11); ax.grid(axis='y',color=GRID,lw=0.6); ax.set_axisbelow(True)
fig.tight_layout(); fig.savefig(out,dpi=288,bbox_inches='tight',pad_inches=0.03); print([[round(x,2) for x in r] for r in allr])
