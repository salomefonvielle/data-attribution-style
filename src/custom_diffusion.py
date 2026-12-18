"""Load Custom Diffusion weights into a diffusers UNet.

With diffusers 0.30.3, `unet.load_attn_procs(..., weight_name='pytorch_custom_diffusion_weights.bin')`
returns without error but leaves the default attention processors in place, so the trained
key/value weights are silently ignored at generation (checked in notebooks/tests/02).
This function installs the Custom Diffusion processors by hand, the same way the training script does.
"""
import torch
from diffusers.models.attention_processor import CustomDiffusionAttnProcessor2_0


def load_custom_diffusion(unet, weights_path):
    state = torch.load(weights_path, map_location="cpu")
    cfg = unet.config
    procs, used = {}, set()
    for name in unet.attn_processors:
        if name.startswith("mid_block"):
            hidden = cfg.block_out_channels[-1]
        elif name.startswith("up_blocks"):
            hidden = list(reversed(cfg.block_out_channels))[int(name[len("up_blocks.")])]
        else:
            hidden = cfg.block_out_channels[int(name[len("down_blocks.")])]
        cross = None if name.endswith("attn1.processor") else cfg.cross_attention_dim
        sub = {k[len(name) + 1:]: v for k, v in state.items() if k.startswith(name + ".")}
        proc = CustomDiffusionAttnProcessor2_0(
            train_kv=bool(sub), train_q_out=False, hidden_size=hidden, cross_attention_dim=cross
        )
        if sub:
            proc.load_state_dict(sub)
            used |= {name + "." + k for k in sub}
        procs[name] = proc.to(unet.device, unet.dtype)
    unet.set_attn_processor(procs)
    unused = sorted(set(state) - used)
    print(f"{len(used)} of {len(state)} tensors loaded; unused keys ({len(unused)}):", unused[:6])
    return len(used)
