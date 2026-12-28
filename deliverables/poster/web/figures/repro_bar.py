import sys, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
out=sys.argv[1]
GREY, GREY2, TEXT, GRID = '#8a8f98', '#4a4f57', '#111111', '#e3e3e3'
plt.rcParams.update({'font.family':'Inter','font.size':13,'axes.edgecolor':GREY,'xtick.color':TEXT,'ytick.color':TEXT,
  'axes.spines.top':False,'axes.spines.right':False})
# Recall@10 of CLIP on Artchive, ChatGPT prompts, without mapper: paper 0.234, ours with the authors' code 0.237
fig,ax=plt.subplots(figsize=(2.67,1.52))
v=[0.234,0.237]; ax.bar([0,1],v,width=0.6,color=['#111111','#8a8f98'])
for i,x in enumerate(v): ax.text(i,x+0.01,f'{x:.3f}',ha='center',va='bottom',fontsize=13,color=TEXT)
ax.set_xticks([0,1]); ax.set_xticklabels(['Paper','Ours']); ax.tick_params(axis='x',length=0)
ax.set_ylim(0,0.3); ax.set_yticks([0,0.1,0.2,0.3]); ax.set_ylabel('Recall@10',fontsize=12)
ax.grid(axis='y',color=GRID,lw=0.6); ax.set_axisbelow(True)
fig.tight_layout(); fig.savefig(out,dpi=288)
