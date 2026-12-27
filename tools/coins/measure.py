"""2) Změření mince ve skenu: střed, poloměr, odhad natočení, skutečný okraj.
Použití: python measure.py [--all]   (bez --all jen klíče, které v rot.json ještě nejsou)
Výstup: data/rot.json (cx, cy, r, clipped, sym) a data/rad.json (rin = okraj bez světlého stínu skeneru).
sym = úhel (°, proti směru hodin), při kterém je obraz nejvíc zrcadlově souměrný podle svislé osy.
Je to jen PRVNÍ ODHAD natočení; konečné úhly jsou v data/angles.json (viz dials.py).
"""
import sys, os, cv2, numpy as np
from common import RAW, load, save, coin_mask

def circfit(pts):
    x, y = pts[:, 0].astype(float), pts[:, 1].astype(float)
    A = np.c_[2 * x, 2 * y, np.ones_like(x)]; b = x * x + y * y
    c = np.linalg.lstsq(A, b, rcond=None)[0]
    return c[0], c[1], np.sqrt(c[2] + c[0] ** 2 + c[1] ** 2)

def main():
    info = load('info.json', {}); rot = load('rot.json', {}); rad = load('rad.json', {})
    keys = [k for k in info if '--all' in sys.argv or k not in rot]
    N = 384
    for k in keys:
        im = cv2.imread(os.path.join(RAW, k + '.png')); H, W = im.shape[:2]
        b, mm = coin_mask(im)
        cs, _ = cv2.findContours(mm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        c = max(cs, key=cv2.contourArea)[:, 0, :]
        keep = (c[:, 0] > 3) & (c[:, 1] > 3) & (c[:, 0] < W - 4) & (c[:, 1] < H - 4)   # bez bodů na okraji (oříznuté skeny)
        cx, cy, r = circfit(c[keep])
        gx = cv2.Sobel(b, cv2.CV_32F, 1, 0); gy = cv2.Sobel(b, cv2.CV_32F, 0, 1)
        mag = cv2.GaussianBlur(cv2.magnitude(gx, gy), (0, 0), 5)
        yy, xx = np.mgrid[:N, :N]; mask = np.hypot(xx - N / 2, yy - N / 2) < N / 2 * 0.85
        def score(a):
            M = cv2.getRotationMatrix2D((cx, cy), a, N / (2 * r)); M[0, 2] += N / 2 - cx; M[1, 2] += N / 2 - cy
            t = cv2.warpAffine(mag, M, (N, N)); return np.corrcoef(t[mask], t[:, ::-1][mask])[0, 1]
        angs = np.arange(-90, 90, 2.0); a0 = angs[int(np.argmax([score(a) for a in angs]))]
        fine = np.arange(a0 - 2, a0 + 2.01, 0.25); a1 = float(fine[int(np.argmax([score(a) for a in fine]))])
        rot[k] = dict(cx=float(cx), cy=float(cy), r=float(r), clipped=bool((~keep).sum() > 10), sym=a1)
        # skutečný okraj: první poloměr zevnitř, kde medián jasu přesáhne polovinu mezi mincí a pozadím
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); bg = np.percentile(g, 97)
        rs = np.arange(int(r * 0.8), int(r * 1.05)); th = np.linspace(0, 2 * np.pi, 720, endpoint=False)
        X = (cx + np.outer(rs, np.cos(th))).astype(np.float32); Y = (cy + np.outer(rs, np.sin(th))).astype(np.float32)
        P = cv2.remap(g, X, Y, cv2.INTER_LINEAR, borderValue=255).astype(float)
        med = np.median(P, axis=1); dark = np.median(P[:len(rs) // 4]); above = np.where(med >= (dark + bg) / 2)[0]
        rad[k] = dict(r=float(r), rin=int(rs[above[0]] if len(above) else rs[-1]))
        print(f'{k:50s} r={r:7.1f} rin={rad[k]["rin"]:5d} sym={a1:6.2f}')
    save('rot.json', rot); save('rad.json', rad)

if __name__ == '__main__':
    main()
