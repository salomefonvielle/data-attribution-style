import sys, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
out=sys.argv[1]
GREY, TEXT, GRID = '#8a8f98', '#111111', '#e3e3e3'
plt.rcParams.update({'font.family':'Inter','font.size':12,'axes.edgecolor':GREY,'xtick.color':TEXT,'ytick.color':TEXT,
  'axes.spines.top':False,'axes.spines.right':False})
# Recall@10 of CLIP with the authors' mapper, ChatGPT prompts, 10 Artchive artists
# (results/tables/0_reimplementation/regenerated_vs_theirs.csv): their code on their images 0.175,
# our code on their images 0.175, our code on images of the models we retrained 0.119.
fig,ax=plt.subplots(figsize=(2.67,1.0))
lab=['Their code','Our code','Our models']; v=[0.175,0.175,0.119]
ax.barh([2,1,0],v,height=0.62,color=['#111111','#8a8f98','#8a8f98'])
for y,x in zip([2,1,0],v): ax.text(x+0.004,y,f'{x:.3f}',va='center',ha='left',fontsize=12,color=TEXT)
ax.set_yticks([2,1,0]); ax.set_yticklabels(lab,fontsize=12); ax.tick_params(axis='y',length=0)
ax.set_xlim(0,0.26); ax.set_xticks([0,0.1,0.2]); ax.tick_params(axis='x',labelsize=10)
ax.grid(axis='x',color=GRID,lw=0.6); ax.set_axisbelow(True)
fig.tight_layout(pad=0.3); fig.savefig(out,dpi=288)
