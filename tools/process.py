"""Make consistent product images: cutouts (transparent, trimmed, padded) and gallery shots, as webp."""
import sys, json, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

def cutout(path, tol=14, holes=0):
    im = Image.open(path)
    if im.mode in ('RGBA','LA','P'):
        im = im.convert('RGBA')
        a = np.array(im)
        if a[...,3].min() < 250:  # real transparency
            return im
    rgb = np.array(im.convert('RGB')).astype(int)
    h,w,_ = rgb.shape
    corners = np.concatenate([rgb[:8,:8].reshape(-1,3), rgb[:8,-8:].reshape(-1,3), rgb[-8:,:8].reshape(-1,3), rgb[-8:,-8:].reshape(-1,3)])
    bg = np.median(corners,0)
    dist = np.abs(rgb-bg).max(2)
    near = dist < tol
    lab,_ = ndimage.label(near)
    border = set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]]))) - {0}
    mask_bg = np.isin(lab, list(border))
    if holes:
        sizes = ndimage.sum(near, lab, range(1, lab.max()+1))
        big = [i+1 for i,sz in enumerate(sizes) if sz > holes]
        mask_bg |= np.isin(lab, big)
    alpha = np.where(mask_bg, 0, 255).astype(np.uint8)
    # soften edge
    al = Image.fromarray(alpha).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
    out = im.convert('RGB'); out.putalpha(al)
    return out

def trim_pad(im, pad=0.08, size=1000):
    bbox = im.getchannel('A').point(lambda v: 255 if v>12 else 0).getbbox()
    im = im.crop(bbox)
    w,h = im.size; s = int(max(w,h)*(1+2*pad))
    can = Image.new('RGBA',(s,s),(0,0,0,0)); can.paste(im,((s-w)//2,(s-h)//2),im)
    return can.resize((size,size), Image.LANCZOS)

def gallery(path, maxside=1200):
    im = Image.open(path)
    if im.mode in ('RGBA','LA','P') and np.array(im.convert('RGBA'))[...,3].min() < 250:
        return trim_pad(cutout(path), pad=0.1, size=1100)
    im = im.convert('RGB'); im.thumbnail((maxside,maxside), Image.LANCZOS); return im

if __name__=='__main__':
    spec = json.load(open(sys.argv[1]))
    for pid, d in spec.items():
        trim_pad(cutout('img/'+d['hero'], d.get('tol',14), d.get('holes',0)), pad=d.get('pad',0.08)).save(f'proc/{pid}_hero.webp', quality=86)
        for i,g in enumerate(d['gallery']):
            if g.get('cut'):
                im = trim_pad(cutout('img/'+g['f'], g.get('tol',14)), pad=0.12, size=1100)
            else:
                im = gallery('img/'+g['f'])
            im.save(f'proc/{pid}_g{i}.webp', quality=82)
    print('ok')
