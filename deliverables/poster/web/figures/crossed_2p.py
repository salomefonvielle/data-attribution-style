import sys, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
csv, out = sys.argv[1], sys.argv[2]
GREY, GREY2, TEXT, GRID = '#8a8f98', '#4a4f57', '#111111', '#e3e3e3'
plt.rcParams.update({'font.family':'Inter','font.size':13,'axes.edgecolor':GREY,'xtick.color':TEXT,'ytick.color':TEXT,
  'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False})
df = pd.read_csv(csv)
P = [('style, same subject (N+ vs O+)','Style','same painter vs other painters'),
     ('subject, same painter (N+ vs N-)','Subject','with the subject vs without'),
]
D = [('clip_b32','CLIP'),('dino','DINO'),('vit','ViT')]
fig, axs = plt.subplots(1,2,figsize=(5.97,2.3),sharey=True)
for ax,(c,t,s) in zip(axs,P):
    for i,(d,lab) in enumerate(D):
        r = df[(df.comparison==c)&(df.descriptor==d)].iloc[0]
        ax.plot([r.ci_low,r.ci_high],[i,i],color='#B9C0D2',lw=3.2,solid_capstyle='round')
        ax.plot(r.prob_first_ranked_higher,i,'o',color='#6E7B9B',ms=8,mec='white',mew=0.8)
    ax.axvline(0.5,color=GREY2,lw=1,ls='--')
    ax.set_xlabel('how often the first is ranked closer\nto the generated image',fontsize=11,color=GREY2)
    ax.set_xlim(0.42,0.88); ax.set_xticks([0.5,0.6,0.7,0.8]); ax.set_xticklabels(['0.5','0.6','0.7','0.8']); ax.tick_params(axis='x',length=0)
    ax.set_title(t,loc='left',fontsize=14,fontweight='bold',color=TEXT,pad=20)
    ax.text(0,1.02,s,transform=ax.transAxes,fontsize=12,color=GREY2,va='bottom')
    ax.grid(axis='x',color=GRID,lw=0.6); ax.set_axisbelow(True); ax.tick_params(axis='y',length=0)
axs[0].set_yticks(range(3)); axs[0].set_yticklabels([l for _,l in D]); axs[0].set_ylim(2.6,-0.6)
fig.tight_layout(w_pad=2); fig.savefig(out,dpi=288)
