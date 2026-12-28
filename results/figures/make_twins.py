# Illustration only (report 4.1, poster): one image of the Rembrandt model whose painting A_01 is copied 5 times
# (notebook 4a, model dup_s0), and the twin image of the model trained without A_01 (3d, loo_01): same prompt
# ("a portrait painting of a person in the style of <new1> art"), same generation seed (img_16).
# The image was chosen after the run, on the sheet of 4a; no rule or measure uses it (influence is measured in 4b).
# The models dup_s1 and dup_s2 give the same young woman for img_16 (checked, not drawn here).
# Inputs: data/from_kaggle/influence_by_construction/illustration/ (copied from the outputs of DL_25 and DL_04).
# Run from the repository root.
import matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
D = 'data/from_kaggle/influence_by_construction/illustration'
panels = [(f'{D}/rembrandt_A_01.jpg', 'Painting A_01'),
          (f'{D}/rembrandt_dup_s0_img_16.png', 'With it (×5)'),
          (f'{D}/rembrandt_loo_img_16.png', 'Without it')]
plt.rcParams.update({'font.family': 'Inter', 'font.size': 8})
fig, axs = plt.subplots(1, 3, figsize=(3.35, 1.3))
for ax, (f, t) in zip(axs, panels):
    ax.imshow(Image.open(f).convert('RGB')); ax.set_axis_off(); ax.set_title(t, fontsize=8, pad=3)
fig.tight_layout(pad=0.2, w_pad=0.4)
fig.savefig('results/figures/fig_twins.pdf', dpi=300)
fig.savefig('results/figures/fig_twins.png', dpi=300)
