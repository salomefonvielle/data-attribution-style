# Notebooks

Run on Kaggle, in order. Each notebook starts with its goal and ends with a summary to report in
[docs/plan.md](../docs/plan.md).

| Notebook | Goal | Step | Status |
| --- | --- | --- | --- |
| `tests/00_check_data_access.ipynb` | Check that the paper's data can be downloaded | Feasibility | ready |
| `tests/01_check_custom_diffusion.ipynb` | Check that Custom Diffusion runs on a free GPU (one painter) | Feasibility | ready |
| `02_reproduce_artchive.ipynb` | Reproduce the paper's CLIP and DINO evaluation | 1 | to do |
| `03_collect_paintings.ipynb` | Draw 24 WikiArt paintings per painter at random, split into 12 training paintings and 12 twins | data | launched on 21 December |
| `04_select_paintings.ipynb` | Keep the paintings in colour (no drawings or prints), build lots A and B of 12, 512 x 512 crops | data | launched on 21 December |
| `05_train_and_generate.ipynb` | Train Custom Diffusion models (lots A and B) and generate the images, one worker per GPU; `MODE = 'pilot'` first | data | pilot launched on 21 December |
| `06_extract_features.ipynb` | Extract CLIP, DINO and texture features on both datasets | 3 | to do |
| `07_evaluate.ipynb` | Recall, mAP, painter confusion matrix, figures | 3 | to do |
| `08_train_mapper.ipynb` | Reimplement and train the contrastive mapper (optional) | 3 | to do |
