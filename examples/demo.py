"""Generate the README preview from shapes only / 仅用几何图形生成对照。"""
from pathlib import Path
import sys

import torch
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from exposure import CharacterExposure


def make_demo(output):
    n, h, w = 32, 96, 152
    y, x = torch.meshgrid(torch.arange(h), torch.arange(w), indexing="ij")
    frames, mattes, plates = [], [], []
    for i in range(n):
        pos = min(i, n-i)
        stripes = ((x + 3*i)//16 % 2).bool()
        plate = torch.where(stripes[...,None],torch.tensor([.17,.29,.35]),torch.tensor([.25,.39,.45]))
        matte = ((x-30-5*pos)**2 + (y-49)**2 < 16**2).float()
        fg = torch.tensor([1.,.69,.23]).expand(h,w,3)
        frames.append(fg); mattes.append(matte); plates.append(plate)
    fg, mask, bg = map(torch.stack, (frames,mattes,plates))
    native = fg*mask[...,None] + bg*(1-mask[...,None])
    held, = CharacterExposure().compose(fg,mask,bg,0,n-1)
    divider = torch.ones(n,h,3,3)*.9
    movie = torch.cat([native,divider,held],dim=2)
    images = [Image.fromarray(a.numpy()) for a in (movie*255).round().byte()]
    output.parent.mkdir(parents=True, exist_ok=True)
    images[0].save(output,save_all=True,append_images=images[1:],duration=90,loop=0,disposal=2)


if __name__ == "__main__":
    make_demo(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"demo_output"/"on-twos.gif")
