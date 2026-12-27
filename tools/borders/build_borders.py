"""Mapa s historickými hranicemi → data/borders.json (TopoJSON).
Použití: python build_borders.py CESTA/hranice.gdb
Potřebuje: pip install geopandas pyogrio shapely pyproj
           npm i world-countries @highcharts/map-collection mapshaper  (do složky NM, výchozí ./node_modules)
Vstup hranice.gdb (projektová data, nejsou v repozitáři) má vrstvy:
  africa_1950 (ve skutečnosti DNEŠNÍ hranice světa, použije se jen pro Evropu, Grónsko a díry),
  afrika_1950_solo, amerika_1950, asie_1964, oceanie_1964 (pole Nazev_1950 = český název).
Doplněno ručně „podle kontextu“ (stav 1950–1964):
  SSSR = SSSR z asie_1964 + RUS, UKR, BLR, MDA, EST, LVA, LTU; Československo; Jugoslávie;
  NDR/NSR (hranice z východoněmeckých spolkových zemí v @highcharts/map-collection, celý Berlín v NDR);
  Grónsko, Kapverdy, Zanzibar, Falklandy z dnešní vrstvy. Ostatní Evropa = dnešní hranice.
ID prvků: státy s mincemi mají číselné ISO (viz COUNTRIES[].iso ve viewer.js), ostatní H###/E##/ISO.
"""
import sys, os, subprocess, json
HERE=os.path.dirname(os.path.abspath(__file__))
NM=os.environ.get('NM',os.path.join(HERE,'node_modules'))
ROOT=os.path.abspath(os.path.join(HERE,'..','..'))

def east_germany(deu):
    """Polygon NDR: východní spolkové země z Highcharts, přizpůsobené obrysu Německa z gdb."""
    import geopandas as gpd
    from shapely.geometry import shape
    from shapely.ops import unary_union
    from shapely.affinity import affine_transform
    d=json.load(open(os.path.join(NM,'@highcharts','map-collection','countries','de','de-all.geo.json'),encoding='utf-8'))
    crs=d['hc-transform']['default']['crs']
    raw={x['properties']['name']:shape(x['geometry']).buffer(0) for x in d['features']}
    allr=unary_union(list(raw.values()))
    dp=gpd.GeoSeries([deu],crs=4326).to_crs(crs).iloc[0]
    rb,db=allr.bounds,dp.bounds;sx=(db[2]-db[0])/(rb[2]-rb[0]);sy=(db[3]-db[1])/(rb[3]-rb[1])
    M=[sx,0,0,sy,db[0]-sx*rb[0],db[1]-sy*rb[1]]
    east=['Mecklenburg-Vorpommern','Brandenburg','Berlin','Sachsen','Sachsen-Anhalt','Thüringen']
    return gpd.GeoSeries([affine_transform(unary_union([raw[n] for n in east]),M)],crs=crs).to_crs(4326).iloc[0]

import geopandas as gpd,pandas as pd
from shapely.ops import unary_union
G=sys.argv[1]
wc=json.load(open(os.path.join(NM,'world-countries','countries.json'),encoding='utf-8'))
num={c['cca3']:c['ccn3'] for c in wc};ces={c['cca3']:c['translations']['ces']['common'] for c in wc}
a=gpd.read_file(G,layer='africa_1950');a['continent']=a.continent.str.strip();a['status']=a.status.str.strip()
a['geometry']=a.geometry.force_2d().make_valid()
geo={r.iso3:r.geometry for _,r in a.iterrows() if r.iso3}
M={'Belgické Kongo':'180','Keňa':'404','Uganda':'800','Tanganyika':'834','Ethiopie':'231','Egypt':'818','Cejlon':'144','Pákistán':'586','Austrálie':'036',
 'Argentina':'032','Bolívie':'068','Brazílie':'076','Ekvádor':'218','Guatemala':'320','Panama':'591'}
SOV=['RUS','UKR','BLR','MDA','EST','LVA','LTU']
rows=[];i=0;hist=[]
for l in ['afrika_1950_solo','amerika_1950','asie_1964','oceanie_1964']:
  d=gpd.read_file(G,layer=l)
  for _,r in d.iterrows():
    n=r.Nazev_1950.strip();i+=1;g=gpd.GeoSeries([r.geometry]).force_2d().make_valid()[0]
    if n=='SSSR': g=unary_union([g]+[geo[k] for k in SOV]).buffer(0)
    hist.append(g);rows.append(dict(id=M.get(n,'H%03d'%i),name=n,geometry=g))
hu=unary_union(hist).buffer(0.05)
skip=set(SOV)|{'CZE','SVK','SRB','MNE','HRV','SVN','BIH','MKD','KOS','DEU'}
eu=a[(a.continent=='Europe')&~a.iso3.isin(skip)]
for _,r in eu.iterrows():
  rows.append(dict(id=num.get(r.iso3,'X'+r.iso3),name=ces.get(r.iso3,r['name']),geometry=r.geometry.difference(hu)))
ddr=east_germany(geo['DEU']).buffer(0.02)
de=geo['DEU']
rows+=[dict(id='E01',name='NDR',geometry=de.intersection(ddr)),dict(id='E02',name='NSR',geometry=de.difference(ddr)),
 dict(id='E03',name='Československo',geometry=unary_union([geo['CZE'],geo['SVK']])),
 dict(id='E04',name='Jugoslávie',geometry=unary_union([geo[k] for k in ['SRB','MNE','HRV','SVN','BIH','MKD','KOS']])),
 dict(id='E05',name='Grónsko',geometry=geo['GRL']),dict(id='E06',name='Kapverdy',geometry=geo['CPV']),
 dict(id='E07',name='Zanzibar',geometry=geo['TZA'].difference(hu)),dict(id='E08',name='Falklandy',geometry=geo['FLK'])]
g=gpd.GeoDataFrame(rows,crs=4326);g=g[~g.geometry.is_empty];g['geometry']=g.geometry.make_valid()
s=g[g.name=='SSSR'].total_bounds;print('SSSR',s)
g.to_file(os.path.join(HERE,'hist.geojson'),driver='GeoJSON')

subprocess.run([os.path.join(NM,'.bin','mapshaper'),os.path.join(HERE,'hist.geojson'),'-filter-islands','min-area=2km2','remove-empty',
  '-dissolve2','id','copy-fields=name','-simplify','12%','keep-shapes','-clean','-rename-layers','countries',
  '-o','format=topojson','id-field=id','quantization=100000',os.path.join(ROOT,'data','borders.json')],check=True)
os.remove(os.path.join(HERE,'hist.geojson'))
