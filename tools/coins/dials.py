"""3) Kontrola natočení textur.
Použití: python dials.py ID_MINCE [ID_MINCE ...]  → work/dials.jpg
Pro každou stranu (a = líc s hodnotou, b = rub) vykreslí texturu s ciferníkem po 15°.
Najdi, kam (ve stupních po směru hodin) ukazuje „nahoru“ motivu (text, číslice, portrét, znak),
a toto číslo PŘIČTI ke klíči skenu v data/angles.json. Pak znovu python build.py ID_MINCE.
Klíč skenu: catalog.json → val (strana a) / oth (strana b).
"""
import sys, os, math, cv2, numpy as np
from common import ROOT, WORK, load
cat = {c['id']: c for c in load('catalog.json')}
S = 360; tiles = []
for cid in sys.argv[1:]:
    for side in 'ab':
        T = cv2.resize(cv2.imread(os.path.join(ROOT, 'tex2', f'{cid}_{side}.jpg')), (S, S))
        C = np.full((S + 60, S + 60, 3), 255, np.uint8); C[30:30 + S, 30:30 + S] = T; c = (30 + S // 2, 30 + S // 2)
        for th in range(-165, 181, 15):
            a = math.radians(th); big = th % 45 == 0
            p0 = (int(c[0] + (S / 2 - 8) * math.sin(a)), int(c[1] - (S / 2 - 8) * math.cos(a)))
            p1 = (int(c[0] + (S / 2 + 8) * math.sin(a)), int(c[1] - (S / 2 + 8) * math.cos(a)))
            cv2.line(C, p0, p1, (0, 0, 255) if big else (0, 150, 0), 2 if big else 1)
            if big:
                cv2.putText(C, str(th), (int(c[0] + (S / 2 + 20) * math.sin(a)) - 12, int(c[1] - (S / 2 + 20) * math.cos(a)) + 5), 0, 0.45, (0, 0, 255), 1)
        k = cat[cid]['val' if side == 'a' else 'oth'] if cid in cat else '?'
        cv2.putText(C, f'{cid} {side}', (4, 16), 0, 0.45, (0, 0, 0), 1); cv2.putText(C, k, (4, S + 54), 0, 0.4, (90, 90, 90), 1)
        tiles.append(C)
while len(tiles) % 4: tiles.append(np.full_like(tiles[0], 255))
os.makedirs(WORK, exist_ok=True)
out = os.path.join(WORK, 'dials.jpg')
cv2.imwrite(out, np.vstack([np.hstack(tiles[i:i + 4]) for i in range(0, len(tiles), 4)]))
print(out)
