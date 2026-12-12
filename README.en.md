# ComfyUI Character on Twos

[简体中文](README.md) · English

**Hold the character for two exposures without making a moving background stutter.** Built for shots with an actor layer, opacity matte and clean plate. It holds the actor and matte together, then composites onto the current background. Frame count and shot length stay unchanged.

![Original motion on the left; actor on twos on the right. Both backgrounds keep advancing.](examples/on-twos.gif)

Left: original. Right: actor on twos. Playback is intentionally slow so the difference is visible.

## Install

From your ComfyUI directory, run the following and restart when the queue is idle:

```sh
git clone https://github.com/IchabodSherlock/ComfyUI-Character-On-Twos.git custom_nodes/ComfyUI-Character-On-Twos
```

Search for **Drama / Character on twos (clean plate)**. Category: `drama/animation`. Stable node ID: `DramaCharacterOnTwos`.

## Wiring

| Input | Source |
| --- | --- |
| `foreground` | Straight/unpremultiplied RGB actor frames |
| `opacity_white_is_actor` | One matching opacity mask per actor frame. **White = opaque actor.** Invert a transparency mask before connecting it. |
| `clean_background` | A still or equally long frame batch, with the actor removed |
| `first`, `last_inclusive` | **Zero-based, inclusive.** Pairing begins at the selected first frame. |

For six input frames with `first=2` and `last_inclusive=5`:

| Output frame | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Actor and matte | 0 | 1 | 2 | 2 | 4 | 4 |
| Moving background | 0 | 1 | 2 | 3 | 4 | 5 |

All image and mask dimensions must match. Output is an IMAGE batch; export at the original frame rate and attach the original audio. This is not interpolation or segmentation, and it does not undo camera motion baked into the actor layer. For flattened footage, prepare a clean plate and matte first, or explore [H3 AnimeCadence](https://github.com/tazmannner/ComfyUI-H3-AnimeCadence).

## Migration, demo and license

Existing workflows from the original bundle keep their node ID. Avoid loading a second copy of the same ID. The other node now lives in [Native Grid Cell](https://github.com/IchabodSherlock/ComfyUI-Native-Grid-Cell); neither repository depends on the other.

The node needs PyTorch but no model weights. Run `python -B -m unittest discover -s tests -v` to verify the exposure behavior. Run `python examples/demo.py` with Pillow to rebuild the synthetic GIF in `demo_output/`. [MIT License](LICENSE).
