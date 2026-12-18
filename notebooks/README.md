# Notebooks

Run on Kaggle, in order. Each notebook starts with its goal and ends with a summary to report in
[docs/plan.md](../docs/plan.md).

| Notebook | Goal | Step | Status |
| --- | --- | --- | --- |
| `tests/00_check_data_access.ipynb` | Check that the paper's data can be downloaded | Feasibility | ready |
| `tests/01_check_custom_diffusion.ipynb` | Check that Custom Diffusion runs on a free GPU (one painter) | Feasibility | ready |
| `02_reproduce_artchive.ipynb` | Reproduce the paper's CLIP and DINO evaluation | 1 | to do |
| `03_build_impressionist_dataset.ipynb` | Train Custom Diffusion on all painters and generate images | 2 | to do |
| `04_extract_features.ipynb` | Extract CLIP, DINO and texture features on both datasets | 3 | to do |
| `05_evaluate.ipynb` | Recall, mAP, painter confusion matrix, figures | 3 | to do |
| `06_train_mapper.ipynb` | Reimplement and train the contrastive mapper (optional) | 3 | to do |
