"""4) Textury a data mincí pro web.
Použití: python build.py [ID_MINCE ...]   (bez argumentu všechny mince z data/catalog.json)
Čte: work/raw/*.png, data/catalog.json, data/rot.json, data/rad.json, data/angles.json
Píše: ../../tex2/<id>_a.jpg (líc = strana s hodnotou), _b.jpg (rub), _ta/_tb (náhledy 256 px), _e.jpg (hrana)
      a ../../data/coins.json (sloučí se s existujícími záznamy, pořadí podle katalogu).
Úhel natočení skenu: data/angles.json[klic] (° proti směru hodin), jinak rot.json[klic].sym.
"""
import cv2, numpy as np, json, os, sys
from common import RAW, ROOT, load
R=load('rot.json');C=load('catalog.json');ANGF=load('angles.json',{})
ANG={k:ANGF.get(k,R[k]['sym']) for k in R}
ONLY=set(sys.argv[1:])
RHO={'zinek':7.13,'mosaz':8.5,'hliníkový bronz':7.7,'bronz':8.8,'měď':8.96,'měďnikl':8.9,'nikl':8.9,'hliník':2.7,'niklová mosaz':8.5,'poniklované železo':7.87,
     'stříbro 0,250':9.3,'stříbro 0,500':9.7,'stříbro 0,720':10.0,'stříbro 0,800':10.1,'stříbro 0,835':10.2,'stříbro 0,900':10.3}
OUT=os.path.join(ROOT,'tex2');os.makedirs(OUT,exist_ok=True)
S=1024;NP=360
def mask_of(k):
    im=cv2.imread(os.path.join(RAW,k+'.png'));g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);b=cv2.GaussianBlur(g,(7,7),0);bg=np.percentile(b,97)
    m=((b<bg-18)*255).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m);i=1+np.argmax(st[1:,4]);outer=((lab==i)*255).astype(np.uint8)
    filled=outer.copy();cs,_=cv2.findContours(outer,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);filled[:]=0;cv2.drawContours(filled,cs,-1,255,-1)
    return im,filled,outer
def warp(img,k,a,Rpx,interp=cv2.INTER_CUBIC,border=cv2.BORDER_REPLICATE):
    s=R[k];M=cv2.getRotationMatrix2D((s['cx'],s['cy']),a,S/(2*Rpx));M[0,2]+=S/2-s['cx'];M[1,2]+=S/2-s['cy']
    return cv2.warpAffine(img,M,(S,S),flags=interp,borderMode=border)
def polar(mask):
    # max radius along rays, in texture px from centre
    th=np.linspace(0,2*np.pi,NP,endpoint=False);rr=np.zeros(NP)
    ys,xs=np.nonzero(mask);ang=np.arctan2(-(ys-S/2+.5),xs-S/2+.5)%(2*np.pi);dist=np.hypot(xs-S/2+.5,ys-S/2+.5)
    bins=(ang/(2*np.pi)*NP).astype(int)%NP
    np.maximum.at(rr,bins,dist)
    # smooth circularly
    k=np.r_[rr[-3:],rr,rr[:3]];rr=np.convolve(k,np.ones(5)/5,'same')[3:-3]
    return th,rr
def regular(nside,mask):
    th,rr=polar(mask);a=np.sum(rr*np.cos(nside*th));b=np.sum(rr*np.sin(nside*th));ph=np.arctan2(b,a)/nside
    R0=np.percentile(rr,98);rc=0.12*R0;d=R0-rc;pts=[];h=np.pi/nside
    for kk in range(nside):
        aa=ph+2*np.pi*kk/nside;cx,cy=d*np.cos(aa),d*np.sin(aa)
        for j in range(13):
            bb=aa-h+2*h*j/12;pts.append((cx+rc*np.cos(bb),cy+rc*np.sin(bb)))
    pts=np.array(pts);dense=[]
    for i in range(len(pts)):
        p,q=pts[i],pts[(i+1)%len(pts)]
        for t in np.linspace(0,1,8,endpoint=False): dense.append(p+(q-p)*t)
    pts=np.array(dense);ang=np.arctan2(pts[:,1],pts[:,0])%(2*np.pi);r=np.hypot(pts[:,0],pts[:,1]);o=np.argsort(ang)
    return np.interp(th,ang[o],r[o],period=2*np.pi)
RAD=load('rad.json')
def dl(k):return max(0.0,R[k]['r']-RAD[k]['rin'])
data=[]
for c in C:
    if ONLY and c['id'] not in ONLY: continue
    kv,ko=c['val'],c['oth'];av,ao=ANG[kv],ANG[ko]
    imv,mv,mvo=mask_of(kv);imo,mo,_=mask_of(ko)
    # texture radius: generous to cover full outline
    if c['shape']=='round' or c['shape']=='hole':
        Rv=RAD[kv]['rin']*1.004;Ro=RAD[ko]['rin']*1.004
    else:
        Rv=R[kv]['r']*1.12;Ro=R[ko]['r']*1.12  # r = circle fit ~ mean radius
    tv=warp(imv,kv,av,Rv);mvw=warp(mv,kv,av,Rv,cv2.INTER_NEAREST,cv2.BORDER_CONSTANT)
    # outline (texture px, polar), front
    th=np.linspace(0,2*np.pi,NP,endpoint=False)
    if c['shape'] in('round','hole'): rr=np.full(NP,S/2*0.995)
    elif c['shape']=='hex': rr=regular(6,mvw)-dl(kv)*S/(2*Rv)
    else: th,rr=polar(mvw);rr=rr-dl(kv)*S/(2*Rv)
    # back: refine rotation for non-round so that back mask matches mirrored front outline
    if c['shape'] not in('round','hole') and not c['dup']:
        poly=np.stack([S/2+rr*np.cos(th),S/2-rr*np.sin(th)],1).astype(np.int32)
        ref=np.zeros((S,S),np.uint8);cv2.fillPoly(ref,[poly],255);ref=ref[:,::-1]
        e=int(round(dl(ko)));mo=cv2.erode(mo,np.ones((2*e+1,2*e+1),np.uint8)) if e>0 else mo
        best=None
        for da in np.arange(-20,20.1,0.5):
            for sc in (0.97,1.0,1.03):
                mw=warp(mo,ko,ao+da,Ro*sc,cv2.INTER_NEAREST,cv2.BORDER_CONSTANT)
                iou=((mw>0)&(ref>0)).sum()/(((mw>0)|(ref>0)).sum()+1)
                if best is None or iou>best[0]:best=(iou,da,sc)
        ao=ao+best[1];Ro=Ro*best[2];c['backIoU']=round(float(best[0]),3)
    to=warp(imo,ko,ao,Ro)
    # hole
    hole=0
    if c['shape']=='hole':
        inner=(warp(mvo,kv,av,Rv,cv2.INTER_NEAREST,cv2.BORDER_CONSTANT)==0)
        yy,xx=np.mgrid[:S,:S];dd=np.hypot(xx-S/2,yy-S/2);hm=inner&(dd<S*0.2)
        hole=(float(np.sqrt(hm.sum()/np.pi))+dl(kv)*S/(2*Rv))/(S/2)  # fraction of outer radius
    # fill outside outline with rim colour (and inside hole)
    def finish(t,mirror):
        T=t.copy();poly=np.stack([S/2+rr*np.cos(th)*(-1 if mirror else 1),S/2-rr*np.sin(th)],1).astype(np.int32)
        m=np.zeros((S,S),np.uint8);cv2.fillPoly(m,[poly],255)
        e1=cv2.erode(m,np.ones((14,14),np.uint8));e2=cv2.erode(m,np.ones((50,50),np.uint8))
        ring=(e1>0)&(e2==0);g=cv2.cvtColor(T,cv2.COLOR_BGR2GRAY)
        rv=T[ring&(g<200)];col=np.median(rv if len(rv)>500 else T[ring],axis=0)
        halo=(m>0)&(e1==0)&(g>np.mean(col)+35);T[halo]=col
        T[m==0]=col
        if hole: cv2.circle(T,(S//2,S//2),int(hole*S/2*0.97),col.tolist(),-1)
        return T,col
    TV,colv=finish(tv,False);TO,colo=finish(to,True)
    # scale: mm per texture px; catalogue d = max width (non-round) or diameter
    if c['shape'] in('round','hole'): widthpx=2*rr[0]
    else:
        P=np.stack([rr*np.cos(th),rr*np.sin(th)],1);widthpx=max(np.ptp(P@[np.cos(a),np.sin(a)]) for a in np.linspace(0,np.pi,180))
    mmpx=c['d']/widthpx;Rmm=S/2*mmpx
    t=c['t']
    if t is None:
        A=np.pi*(c['d']/2)**2*(1-hole**2) if c['shape'] in('round','hole') else 0.5*np.sum(rr**2)*(2*np.pi/NP)*mmpx**2
        t=round(1.15*c['m']/RHO[c['metal']]*1000/A,2);c['tEst']=True
    c['t3d']=t
    base=c['id']
    cv2.imwrite(f'{OUT}/{base}_a.jpg',TV,[cv2.IMWRITE_JPEG_QUALITY,80])
    cv2.imwrite(f'{OUT}/{base}_b.jpg',TV if c['dup'] else TO,[cv2.IMWRITE_JPEG_QUALITY,80])
    cv2.imwrite(f'{OUT}/{base}_ta.jpg',cv2.resize(TV,(256,256),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,80])
    cv2.imwrite(f'{OUT}/{base}_tb.jpg',cv2.resize(TV if c['dup'] else TO,(256,256),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,80])
    col=(colv+colo)/2;strip=np.tile(col,(32,1024,1)).astype(np.float32)+np.random.default_rng(1).normal(0,7,(32,1024,1))
    cv2.imwrite(f'{OUT}/{base}_e.jpg',np.clip(strip*0.85,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,75])
    out=dict(id=c['id'],country=c['country'],name=c['name'],year=c['year'],metal=c['metal'],d=c['d'],t=c['t'],t3d=t,tEst=bool(c.get('tEst')),m=c['m'],
             align=c['align'],km=c['km'],shape=c['shape'],src=c['src'],note=c['note'],dup=c['dup'],R=round(Rmm,3),hole=round(hole,4))
    if c['shape'] not in('round','hole'): out['outline']=[round(float(x*mmpx),3) for x in rr]
    data.append(out)
    print(f"{c['id']:34s} t3d={t:.2f}{'*' if c.get('tEst') else ' '} R={Rmm:.2f} hole={hole:.3f} {c.get('backIoU','')}")
CJ=os.path.join(ROOT,'data','coins.json')
old={x['id']:x for x in (json.load(open(CJ,encoding='utf-8')) if os.path.exists(CJ) else [])}
old.update({x['id']:x for x in data});order=[c['id'] for c in C]
merged=[old[i] for i in order if i in old]+[v for i,v in old.items() if i not in order]
json.dump(merged,open(CJ,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(data),'mincí sestaveno,',len(merged),'v data/coins.json')
