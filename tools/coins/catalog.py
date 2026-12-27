"""Katalog mincí (kromě Albánie, ta je přímo ve viewer.js).
Každé volání c(...) = jedna mince. val = klíč skenu strany s hodnotou (líc v prohlížečce),
oth = klíč skenu druhé strany. Klíče jsou z data/info.json (zem__nazev-souboru).
Spusť: python catalog.py  → data/catalog.json
"""
import json, os
HERE=os.path.dirname(os.path.abspath(__file__))
C=[]
def c(id,country,name,year,metal,d,t,m,align,km,val,oth,shape='round',src='uCoin',note=None,dup=False,rho=None):
    C.append(dict(id=id,country=country,name=name,year=year,metal=metal,d=d,t=t,m=m,align=align,km=km,val=val,oth=oth,shape=shape,src=src,note=note,dup=dup))
A='argentina__argentina';c('argentina-10-centavos','argentina','10 centavos','1948','hliníkový bronz',19.5,1.5,3.0,'coin','KM# 41',A+'10centavos',A+'10centavos-z',src='Numista')
c('argentina-20-centavos','argentina','20 centavos','1949','hliníkový bronz',21,1.78,4.0,'coin','KM# 42',A+'20centavos-z',A+'20centavos',src='Numista')
c('argentina-5-centavos','argentina','5 centavos','1942–1950','hliníkový bronz',17,1.3,2.0,'coin','KM# 40',A+'5centavos',A+'5centavos-z',src='Numista',dup=True,note='Oba skeny zachycují stranu s hodnotou, zadní strana chybí.')
B='australie__australie'
c('australie-1-cent','australie','1 cent','1984','bronz',17.65,1.4,2.6,'medal','',B+'1',B+'1z',src='Wikipedia')
c('australie-2-centy','australie','2 centy','1981','bronz',21.59,1.9,5.2,'medal','',B+'2z',B+'2',src='Wikipedia')
c('australie-10-centu','australie','10 centů','1982','měďnikl',23.6,1.5,5.65,'medal','',B+'10',B+'10z',src='Wikipedia')
c('australie-20-centu','australie','20 centů','1966','měďnikl',28.65,2.0,11.3,'medal','',B+'20',B+'20-z',src='Wikipedia')
c('australie-1-dolar','australie','1 dolar','1985','hliníkový bronz',25.0,2.8,9.0,'medal','',B+'1dolar-z',B+'1dolarz',src='Wikipedia')
c('australie-2-dolary','australie','2 dolary','1988','hliníkový bronz',20.5,2.8,6.6,'medal','',B+'2dolars',B+'2dolars-z',src='Wikipedia')
K='belgicke-kongo__b-kongo'
c('belgicke-kongo-1-frank','belgicke-kongo','1 frank','1944','mosaz',19.2,1.15,2.48,'medal','KM# 26',K+'1frank1944',K+'1frank1944-z')
c('belgicke-kongo-2-franky-1943','belgicke-kongo','2 franky','1943','mosaz',29.1,1.7,6.0,'medal','KM# 25',K+'2frank1943',K+'2frank1943z',shape='hex',src='Numista, uCoin',note='Šestiúhelník; průměr je přes rohy.')
c('belgicke-kongo-2-franky-1947','belgicke-kongo','2 franky','1947','mosaz',22,1.72,5.0,'medal','KM# 28',K+'2frank1947',K+'2frank1947z')
c('belgicke-kongo-50-centimes','belgicke-kongo','50 centimes','1927','měďnikl',24,2.0,6.46,'coin','KM# 22',K+'50cent-z',K+'50cent')
O='bolivie__bolivie'
c('bolivie-20-centavos-a','bolivie','20 centavos','1942','zinek',21.7,None,3.25,None,'KM# 183',O+'20cent1z',O+'20cent1')
c('bolivie-20-centavos-b','bolivie','20 centavos','1942','zinek',21.7,None,3.25,None,'KM# 183',O+'20cent2z',O+'20cent2')
c('bolivie-50-centavos-a','bolivie','50 centavos','1942','bronz',24.6,1.8,5.1,'medal','KM# 182a',O+'50-1z',O+'50-1')
c('bolivie-50-centavos-b','bolivie','50 centavos','1942','bronz',24.6,1.8,5.1,'medal','KM# 182a',O+'50cent2z',O+'50cent2')
R='brazilie__'
c('brazilie-10-centavos','brazilie','10 centavos','1945','hliníkový bronz',17.22,2.0,2.97,'coin','KM# 555a',R+'10centavos',R+'10centavos-z')
c('brazilie-20-centavos','brazilie','20 centavos','1948','hliníkový bronz',19.26,2.0,4.0,'coin','KM# 562',R+'20centavos',R+'20centavos-z')
c('brazilie-1-cruzeiro','brazilie','1 cruzeiro','1945','hliníkový bronz',22.9,2.35,6.92,'coin','KM# 558',R+'1cruzeiro',R+'1cruzeiro-z')
c('brazilie-2-cruzeiros','brazilie','2 cruzeiros','1946','hliníkový bronz',25,2.24,7.4,'coin','KM# 559',R+'2cruzeiros',R+'2cruzeiros-z')
E='brit-vych-afrika__'
c('brit-vych-afrika-1-cent','brit-vych-afrika','1 cent','1928','bronz',20.2,None,1.91,None,'KM# 22',E+'brit-vych-afrika1cent1928',E+'brit-vych-afrika1cent1928z',shape='hole')
c('brit-vych-afrika-5-centu-1934','brit-vych-afrika','5 centů','1934','bronz',25.3,None,6.5,'medal','KM# 18',E+'brit-vych-afrika5cent1941-2',E+'brit-vych-afrika5cent1941-2-z',shape='hole',note='Ve složce označeno jako 1941, na minci je Jiří V. a rok 1934.')
c('brit-vych-afrika-5-centu-1941','brit-vych-afrika','5 centů','1941','bronz',26,1.65,6.32,'medal','KM# 25',E+'brit-vych-afrika5cent1941-1',E+'brit-vych-afrika5cent1941-1-z',shape='hole')
c('brit-vych-afrika-1-siling','brit-vych-afrika','1 šilink','1925','stříbro 0,250',27.8,None,7.78,'medal','KM# 21',E+'1shilling1925z',E+'1shilling1925')
Y='cejlon__cejlon'
c('cejlon-1-cent','cejlon','1 cent','1968','hliník',16.1,None,0.7,None,'KM# 127',Y+'1cent',Y+'1cent-z')
c('cejlon-2-centy-1957','cejlon','2 centy','1957','niklová mosaz',18,None,2.59,'medal','KM# 124',Y+'2centszluty',Y+'2centszluty-z',shape='poly')
c('cejlon-2-centy-a','cejlon','2 centy','1963','hliník',18.3,None,0.78,'medal','KM# 128',Y+'2cents-1',Y+'2cents-1-z',shape='poly')
c('cejlon-2-centy-b','cejlon','2 centy','1963','hliník',18.3,None,0.78,'medal','KM# 128',Y+'2cents-2',Y+'2cents-2-z',shape='poly')
c('cejlon-25-centu-1943','cejlon','25 centů','1943','niklová mosaz',19.3,1.4,2.75,'medal','KM# 115',Y+'25centszluty-z',Y+'25centszluty')
c('cejlon-25-centu-1963','cejlon','25 centů','1963','měďnikl',18,None,3.24,'medal','KM# 131',Y+'25cents',Y+'25cents-z')
D='dansko__'
c('dansko-1-koruna','dansko','1 koruna','1972','měďnikl',25.5,1.8,6.8,'medal','KM# 851',D+'1koruna1967',D+'1koruna1967z',note='Ve složce označeno jako 1967, na minci je rok 1972.')
c('dansko-10-korun','dansko','10 korun','1989','hliníkový bronz',23.35,None,7.0,'medal','KM# 867',D+'10korun1939',D+'10korun1939z',note='Ve složce označeno jako 1939, na minci je rok 1989.')
G='egypt__'
c('egypt-1-millieme','egypt','1 millieme','1933','bronz',23,1.3,4.3,'medal','KM# 344',G+'1millieme1933tm-kov',G+'1millieme1933tm-kov-z')
c('egypt-5-milliemes-1917-a','egypt','5 milliemes','1917','měďnikl',23.15,1.45,4.6,'medal','KM# 315',G+'5milliems1917sdirou',G+'5milliems1917sdirou-z',shape='hole')
c('egypt-5-milliemes-1917-b','egypt','5 milliemes','1917','měďnikl',23.15,1.45,4.6,'medal','KM# 315',G+'5milliems1917sdirou2',G+'5milliems1917sdirou2z',shape='hole',dup=True,note='Oba skeny zachycují stranu s hodnotou, zadní strana chybí.')
c('egypt-5-milliemes-1943','egypt','5 milliemes','1943','bronz',21.1,1.6,4.0,'medal','KM# 360',G+'5milliems-oranz-kov',G+'5milliems-oranz-kov-z',shape='poly')
c('egypt-10-milliemes-1958','egypt','10 milliemes','1958','hliníkový bronz',23,1.6,4.74,'medal','KM# 381',G+'10piastu-mosaz1958',G+'10piastu-mosaz1958z',note='Ve složce označeno jako 10 piastrů.')
c('egypt-10-milliemes-1967','egypt','10 milliemes','1967','hliník',23.5,None,1.5,'medal','KM# 411',G+'10piastu-hlinik1967',G+'10piastu-hlinik1967z',note='Ve složce označeno jako 10 piastrů.')
c('egypt-2-piastry-1942','egypt','2 piastry','1942','stříbro 0,835',19.2,1.5,2.8,'medal','KM# 365',G+'2piastry',G+'2piastry-z')
c('egypt-2-piastry-1944','egypt','2 piastry','1944','stříbro 0,500',21,1.3,2.8,'medal','KM# 369',G+'2piastry-sestihran-z',G+'2piastry-sestihran',shape='hex',note='Šestiúhelník; průměr je přes rohy.')
Q='ekvador__'
c('ekvador-10-centavos','ekvador','10 centavos','1946','měďnikl',19,1.3,3.0,'coin','KM# 76b',Q+'10centavos',Q+'10centavos-z')
c('ekvador-20-centavos','ekvador','20 centavos','1944','mosaz',21,1.0,3.72,'coin','KM# 77.1a',Q+'20centavos',Q+'20centavos-z')
c('ekvador-1-sucre-1928','ekvador','1 sucre','1928','stříbro 0,720',23.5,None,5.0,'coin','KM# 72',Q+'1sucre1928z',Q+'1sucre1928')
c('ekvador-1-sucre-1937','ekvador','1 sucre','1937','nikl',26.5,1.5,6.75,'coin','KM# 78.1',Q+'1sucre1937',Q+'1sucre1937z')
F='finsko__'
c('finsko-1-penni-1969','finsko','1 penni','1969','měď',15.72,1.11,1.58,'medal','KM# 44',F+'1penni1969',F+'1penni1969z')
c('finsko-1-penni-1973','finsko','1 penni','1973','hliník',15.72,1.0,0.45,'medal','KM# 44a',F+'1penni1973',F+'1penni1973-z')
c('finsko-10-pennia-1963','finsko','10 pennia','1963','hliníkový bronz',20,2.0,3.0,'medal','KM# 46',F+'10pennia',F+'10pennia-z')
c('finsko-10-pennia-1972','finsko','10 pennia','1972','hliníkový bronz',20,2.0,3.0,'medal','KM# 46',F+'10pennia2',F+'10pennia2-z')
c('finsko-5-markkaa','finsko','5 markkaa','1954','poniklované železo',18,None,2.55,None,'KM# 37a',F+'5marka1954',F+'5marka1954-z')
U='guatemala__'
c('guatemala-1-centavo','guatemala','1 centavo','1950','mosaz',22,None,2.75,None,'KM# 254',U+'1centavo',U+'1centavo-z')
c('guatemala-2-centavos','guatemala','2 centavos','1932','mosaz',25.5,1.6,5.9,'coin','KM# 250',U+'2centavos',U+'2centavos-z')
c('guatemala-1-4-quetzalu','guatemala','¼ quetzalu','1926','stříbro 0,720',27,1.7,8.33,'coin','KM# 243',U+'1-1-4quetzal',U+'1-1-4quetzal-z')
H='habes__'
c('habes-5-santeem','habes','5 santeem','1944','měď',20,None,4.0,'medal','KM# 33',H+'1santeem-z',H+'1santeem',note='Ve složce označeno jako 1 santeem; podle amharského nápisu jde o 5 santeem.')
c('habes-10-santeem','habes','10 santeem','1944','měď',22.8,None,6.0,None,'KM# 34',H+'5santeem-z',H+'5santeem',note='Ve složce označeno jako 5 santeem; podle amharského nápisu jde o 10 santeem.')
c('habes-50-santeem','habes','50 santeem','1944','stříbro 0,800',25.1,None,6.93,'medal','KM# 37',H+'stribrny-santeem-z',H+'stribrny-santeem')
P='pakistan__pakistan'
c('pakistan-1-pice','pakistan','1 pice','1956','niklová mosaz',20.59,1.06,2.3,'medal','KM# 12',P+'1-2anna',P+'1-2annaz',note='Ve složce označeno jako ½ anny.')
c('pakistan-1-2-anny','pakistan','½ anny','1955','niklová mosaz',19.8,None,2.5,None,'KM# 13',P+'1pice',P+'1picez',shape='poly',note='Ve složce označeno jako 1 pice.')
c('pakistan-1-anna-1949','pakistan','1 anna','1949','měďnikl',21,1.5,3.75,'medal','KM# 3',P+'1anna2',P+'1anna2z',shape='poly')
c('pakistan-1-anna-1950','pakistan','1 anna','1950','měďnikl',21,1.5,3.75,'medal','KM# 3',P+'1anna4',P+'1anna4z',shape='poly')
c('pakistan-1-anna-1952','pakistan','1 anna','1952','měďnikl',21,1.5,3.75,'medal','KM# 3',P+'1anna3',P+'1anna3z',shape='poly')
c('pakistan-1-anna-1956','pakistan','1 anna','1956','měďnikl',19.5,None,2.9,None,'KM# 14',P+'1anna1',P+'1anna1z',shape='poly')
c('pakistan-2-anny-1948','pakistan','2 anny','1948','měďnikl',25.4,1.5,5.8,'medal','KM# 4',P+'2annas1',P+'2annas1z',shape='poly')
c('pakistan-2-anny-1949','pakistan','2 anny','1949','měďnikl',25.4,1.5,5.8,'medal','KM# 4',P+'2annas2',P+'2annas2z',shape='poly')
c('pakistan-2-anny-1955','pakistan','2 anny','1955','měďnikl',25.4,None,5.8,None,'KM# 15',P+'2annas3',P+'2annas3z',shape='poly')
N='panama__panama'
c('panama-1-2-balboa-1934','panama','½ balboa','1934','stříbro 0,900',30.6,1.9,12.5,'coin','KM# 12.1',N+'50ets-2',N+'50ets-2z')
c('panama-1-2-balboa-1947','panama','½ balboa','1947','stříbro 0,900',30.6,1.9,12.5,'coin','KM# 12.1',N+'50ets-1',N+'50ets-1z')
c('panama-1-balboa-1931','panama','1 balboa','1931','stříbro 0,900',38.1,2.7,26.73,'coin','KM# 13',N+'1balboa-1',N+'1balboa-1z')
c('panama-1-balboa-1947','panama','1 balboa','1947','stříbro 0,900',38.1,2.7,26.73,'coin','KM# 13',N+'1balboa-2',N+'1balboa-2z')
json.dump(C,open(os.path.join(HERE,'data','catalog.json'),'w'),ensure_ascii=False,indent=1)
print(len(C),'mincí → data/catalog.json')
