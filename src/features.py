"""Feature extraction for attribution: CLIP, DINO and texture descriptors.

Run on GPU (Kaggle). Not tested yet: validate on a few images before
running on a whole dataset.

- CLIP and DINO: the network's final output, which mostly summarizes *content*.
- Texture: statistics of intermediate VGG19 layers, which describe *manner*
  (brushwork, palette, grain). This is the idea behind neural style transfer
  (Gatys et al., 2016).
"""
from __future__ import annotations

import numpy as np
import torch
import torch.nn.functional as F
from PIL import Image
from torchvision import models, transforms

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"


# ---------------------------------------------------------------- CLIP and DINO
def load_clip():
    import open_clip
    model, _, preprocess = open_clip.create_model_and_transforms("ViT-B-16", pretrained="openai")
    return model.eval().to(DEVICE), preprocess


def load_dino():
    model = torch.hub.load("facebookresearch/dino:main", "dino_vitb16")
    preprocess = transforms.Compose([
        transforms.Resize(256, interpolation=transforms.InterpolationMode.BICUBIC),
        transforms.CenterCrop(224),
        transforms.ToTensor(),
        transforms.Normalize((0.485, 0.456, 0.406), (0.229, 0.224, 0.225)),
    ])
    return model.eval().to(DEVICE), preprocess


@torch.no_grad()
def embed(paths: list[str], model, preprocess, kind: str, batch_size: int = 64) -> np.ndarray:
    """One feature row per image. kind = 'clip' or 'dino'."""
    out = []
    for i in range(0, len(paths), batch_size):
        batch = torch.stack([preprocess(Image.open(p).convert("RGB")) for p in paths[i:i + batch_size]]).to(DEVICE)
        feats = model.encode_image(batch) if kind == "clip" else model(batch)
        out.append(F.normalize(feats.float(), dim=1).cpu().numpy())
    return np.concatenate(out)


# ---------------------------------------------------------------- Texture
# VGG19 layers relu1_1, relu2_1, relu3_1, relu4_1 (indices in vgg19().features)
VGG_LAYERS = {1: "relu1_1", 6: "relu2_1", 11: "relu3_1", 20: "relu4_1"}


def load_vgg():
    vgg = models.vgg19(weights=models.VGG19_Weights.IMAGENET1K_V1).features[:21]
    preprocess = transforms.Compose([
        transforms.Resize(512),
        transforms.CenterCrop(512),
        transforms.ToTensor(),
        transforms.Normalize((0.485, 0.456, 0.406), (0.229, 0.224, 0.225)),
    ])
    return vgg.eval().to(DEVICE), preprocess


@torch.no_grad()
def texture_features(paths: list[str], vgg, preprocess, mode: str = "meanstd",
                     batch_size: int = 16) -> np.ndarray:
    """Texture descriptors.

    mode = 'meanstd': per-channel mean and standard deviation (1,920 dimensions, light).
    mode = 'gram':    full Gram matrices, upper triangle (174,560 dimensions, for small
                      candidate sets only).
    """
    out = []
    for i in range(0, len(paths), batch_size):
        x = torch.stack([preprocess(Image.open(p).convert("RGB")) for p in paths[i:i + batch_size]]).to(DEVICE)
        parts = []
        for idx, layer in enumerate(vgg):
            x = layer(x)
            if idx in VGG_LAYERS:
                b, c, h, w = x.shape
                fmap = x.reshape(b, c, h * w)
                if mode == "meanstd":
                    parts += [fmap.mean(dim=2), fmap.std(dim=2)]
                else:
                    gram = fmap @ fmap.transpose(1, 2) / (h * w)
                    iu = torch.triu_indices(c, c)
                    parts.append(gram[:, iu[0], iu[1]])
        # each layer is normalized separately so that none dominates
        feats = torch.cat([F.normalize(p, dim=1) for p in parts], dim=1)
        out.append(F.normalize(feats, dim=1).cpu().numpy())
    return np.concatenate(out)
