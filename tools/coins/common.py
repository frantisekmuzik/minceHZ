"""Společné cesty a segmentace mince ve skenu."""
import os, json, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))      # kořen repozitáře (web)
DATA = os.path.join(HERE, 'data')                            # naměřená data, jsou v gitu
WORK = os.path.join(HERE, 'work')                            # převedené skeny, NEJSOU v gitu
RAW = os.path.join(WORK, 'raw')

def load(name, default=None):
    p = os.path.join(DATA, name)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else default

def save(name, obj, **kw):
    json.dump(obj, open(os.path.join(DATA, name), 'w', encoding='utf-8'), ensure_ascii=False, **kw)

def coin_mask(img, close=21):
    """Maska největší tmavší oblasti na světlém pozadí skeneru (= mince)."""
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); b = cv2.GaussianBlur(g, (7, 7), 0)
    bg = np.percentile(b, 97)
    m = ((b < bg - 18) * 255).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((close, close), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    i = 1 + np.argmax(st[1:, 4])
    return b, ((lab == i) * 255).astype(np.uint8)
