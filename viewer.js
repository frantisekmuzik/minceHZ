import * as THREE from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
{
// ---------- data ----------
// přední strana = hodnota (soubor bez přípony), zadní strana = státní znak (soubor *.z)
// align je jen informace z katalogu; ve 3D se obě strany zobrazují vždy rovně
// sbírka podle složek se skeny; iso = číselné kódy ISO 3166-1 dnešních států na mapě
const COUNTRIES=[
 {id:'albanie',name:'Albánie',iso:['008']},
 {id:'argentina',name:'Argentina',iso:['032']},
 {id:'australie',name:'Austrálie',iso:['036']},
 {id:'belgicke-kongo',name:'Belgické Kongo',note:'dnes DR Kongo',iso:['180']},
 {id:'bolivie',name:'Bolívie',iso:['068']},
 {id:'brazilie',name:'Brazílie',iso:['076']},
 {id:'brit-vych-afrika',name:'Britská východní Afrika',short:'Brit. vých. Afrika',note:'dnes Keňa, Uganda a Tanzanie',iso:['404','800','834']},
 {id:'cejlon',name:'Cejlon',note:'dnes Srí Lanka',iso:['144']},
 {id:'dansko',name:'Dánsko',iso:['208']},
 {id:'egypt',name:'Egypt',iso:['818']},
 {id:'ekvador',name:'Ekvádor',iso:['218']},
 {id:'finsko',name:'Finsko',iso:['246']},
 {id:'guatemala',name:'Guatemala',iso:['320']},
 {id:'habes',name:'Habeš',note:'dnes Etiopie',iso:['231']},
 {id:'pakistan',name:'Pákistán',iso:['586']},
 {id:'panama',name:'Panama',iso:['591']}
];
let COINS=[
 {id:'albanie-1-lek',country:'albanie',name:'1 lek',year:'1947',metal:'zinek',d:20.1,t:1.67,m:3.2,dScan:20.1,obv:'albanie1lek',rev:'albanie1lek.z',align:'coin',km:'KM# 36'},
 {id:'albanie-2-leke',country:'albanie',name:'2 lekë',year:'1947',metal:'zinek',d:22.0,t:1.7,m:4.0,dScan:22.1,obv:'albanie2leke',rev:'albanie2leke.z',align:'coin',km:'KM# 37'},
 {id:'albanie-5-leke',country:'albanie',name:'5 lekë',year:'1947',metal:'zinek',d:26.6,t:1.74,m:6.2,dScan:26.8,obv:'albanie5leke',rev:'albanie5leke.z',align:'coin',km:'KM# 38'}
];
// 20 Kč: třináctiúhelník se zaoblenými rohy, šířka (průměr) 26 mm; fáze rohů změřena z fotografie strany s hodnotou.
// Přední strana = hodnota (sv. Václav), zadní = lev – stejně jako u albánských mincí, aby se vždy porovnávala stejná strana.
const REF={name:'20 Kč',d:26,t:2.55,m:8.43,align:'medal',rc:1.6,phase:1.80};
REF.dc=(REF.d-2*REF.rc)/(1+Math.cos(Math.PI/13));REF.R=REF.dc+REF.rc;
const PERIOD={"albanie-1-lek": "1947–1957", "albanie-2-leke": "1947–1957", "albanie-5-leke": "1947–1957", "argentina-10-centavos": "1942–1950", "argentina-20-centavos": "1942–1950", "argentina-5-centavos": "1942–1950", "australie-1-cent": "1966–1984", "australie-2-centy": "1966–1984", "australie-10-centu": "1966–1984", "australie-20-centu": "1966–1984", "australie-1-dolar": "1985–1998", "australie-2-dolary": "1988–1998", "belgicke-kongo-1-frank": "1944–1949", "belgicke-kongo-2-franky-1943": "1943", "belgicke-kongo-2-franky-1947": "1946–1947", "belgicke-kongo-50-centimes": "1921–1929", "bolivie-20-centavos-a": "1942", "bolivie-20-centavos-b": "1942", "bolivie-50-centavos-a": "1942", "bolivie-50-centavos-b": "1942", "brazilie-10-centavos": "1943–1947", "brazilie-20-centavos": "1948–1956", "brazilie-1-cruzeiro": "1942–1956", "brazilie-2-cruzeiros": "1942–1956", "brit-vych-afrika-1-cent": "1922–1935", "brit-vych-afrika-5-centu-1934": "1921–1936", "brit-vych-afrika-5-centu-1941": "1937–1943", "brit-vych-afrika-1-siling": "1921–1925", "cejlon-1-cent": "1963–1971", "cejlon-2-centy-1957": "1955–1957", "cejlon-2-centy-a": "1963–1971", "cejlon-2-centy-b": "1963–1971", "cejlon-25-centu-1943": "1943", "cejlon-25-centu-1963": "1963–1971", "dansko-1-koruna": "1960–1972", "dansko-10-korun": "1989–1993", "egypt-1-millieme": "1929–1935", "egypt-5-milliemes-1917-a": "1916–1917", "egypt-5-milliemes-1917-b": "1916–1917", "egypt-5-milliemes-1943": "1938–1943", "egypt-10-milliemes-1958": "1955–1958", "egypt-10-milliemes-1967": "1967", "egypt-2-piastry-1942": "1937–1942", "egypt-2-piastry-1944": "1944", "ekvador-10-centavos": "1946", "ekvador-20-centavos": "1942–1944", "ekvador-1-sucre-1928": "1928–1934", "ekvador-1-sucre-1937": "1937", "finsko-1-penni-1969": "1963–1969", "finsko-1-penni-1973": "1969–1979", "finsko-10-pennia-1963": "1963–1982", "finsko-10-pennia-1972": "1963–1982", "finsko-5-markkaa": "1953–1962", "guatemala-1-centavo": "1949–1954", "guatemala-2-centavos": "1932", "guatemala-1-4-quetzalu": "1926–1949", "habes-5-santeem": "1944 (dle etiop. kalendáře 1936)", "habes-10-santeem": "1944 (dle etiop. kalendáře 1936)", "habes-50-santeem": "1944 (dle etiop. kalendáře 1936)", "pakistan-1-pice": "1953–1959", "pakistan-1-2-anny": "1953–1958", "pakistan-1-anna-1949": "1948–1952", "pakistan-1-anna-1950": "1948–1952", "pakistan-1-anna-1952": "1948–1952", "pakistan-1-anna-1956": "1953–1958", "pakistan-2-anny-1948": "1948–1951", "pakistan-2-anny-1949": "1948–1951", "pakistan-2-anny-1955": "1953–1959", "panama-1-2-balboa-1934": "1930–1947", "panama-1-2-balboa-1947": "1930–1947", "panama-1-balboa-1931": "1931–1947", "panama-1-balboa-1947": "1931–1947"};
const SRC={"albanie-1-lek": [["uCoin", "https://en.ucoin.net/coin/albania-1-lek-1947-1957/?tid=29329"]], "albanie-2-leke": [["uCoin", "https://en.ucoin.net/coin/albania-2-leke-1947-1957/?tid=29333"]], "albanie-5-leke": [["uCoin", "https://en.ucoin.net/coin/albania-5-leke-1947-1957/?tid=29335"]], "argentina-10-centavos": [["Numista", "https://en.numista.com/3248"]], "argentina-20-centavos": [["Numista", "https://en.numista.com/1281"]], "argentina-5-centavos": [["Numista", "https://en.numista.com/catalogue/argentina-2.html"]], "belgicke-kongo-1-frank": [["uCoin", "https://en.ucoin.net/coin/belgian_congo-1-franc-1944-1949/?tid=63448"]], "belgicke-kongo-2-franky-1943": [["Numista", "https://en.numista.com/catalogue/pieces7011.html"], ["uCoin", "https://en.ucoin.net/coin/belgian_congo-2-francs-1943/?tid=63451"]], "belgicke-kongo-2-franky-1947": [["uCoin", "https://en.ucoin.net/catalog/?country=belgian_congo"]], "belgicke-kongo-50-centimes": [["uCoin", "https://en.ucoin.net/coin/belgian_congo-50-centimes-1921-1929/?tid=63409"]], "bolivie-20-centavos-a": [["uCoin", "https://en.ucoin.net/catalog/?year=1942"]], "bolivie-20-centavos-b": [["uCoin", "https://en.ucoin.net/catalog/?year=1942"]], "bolivie-50-centavos-a": [["uCoin", "https://en.ucoin.net/coin/bolivia-50-centavos-1942/?tid=42848"]], "bolivie-50-centavos-b": [["uCoin", "https://en.ucoin.net/coin/bolivia-50-centavos-1942/?tid=42848"]], "brazilie-10-centavos": [["uCoin", "https://en.ucoin.net/catalog/?year=1943"]], "brazilie-20-centavos": [["uCoin", "https://en.ucoin.net/coin/brazil-20-centavos-1948-1956/?tid=23722"]], "brazilie-1-cruzeiro": [["uCoin", "https://en.ucoin.net/coin/brazil-1-cruzeiro-1942-1956/?tid=23878"]], "brazilie-2-cruzeiros": [["uCoin", "https://en.ucoin.net/catalog/?year=1945"]], "brit-vych-afrika-1-cent": [["uCoin", "https://en.ucoin.net/coin/british_east_africa-1-cent-1922-1935/?tid=64862"]], "brit-vych-afrika-5-centu-1934": [["uCoin", "https://en.ucoin.net/coin/british_east_africa-5-cents-1921-1936/?tid=64882"]], "brit-vych-afrika-5-centu-1941": [["uCoin", "https://en.ucoin.net/coin/british_east_africa-5-cents-1937-1943/?tid=64893"]], "brit-vych-afrika-1-siling": [["uCoin", "https://en.ucoin.net/catalog/?rl=GEORGIVS-V"]], "cejlon-1-cent": [["uCoin", "https://en.ucoin.net/coin/ceylon-1-cent-1963-1971/?tid=46681"]], "cejlon-2-centy-1957": [["uCoin", "https://en.ucoin.net/catalog/?value=2-cents"]], "cejlon-2-centy-a": [["uCoin", "https://en.ucoin.net/coin/ceylon-2-cents-1963-1971/?tid=46688"]], "cejlon-2-centy-b": [["uCoin", "https://en.ucoin.net/coin/ceylon-2-cents-1963-1971/?tid=46688"]], "cejlon-25-centu-1943": [["uCoin", "https://en.ucoin.net/catalog/?country=ceylon&period=351"]], "cejlon-25-centu-1963": [["uCoin", "https://en.ucoin.net/catalog/?country=sri_lanka"]], "dansko-1-koruna": [["uCoin", "https://en.ucoin.net/coin/denmark-1-krone-1960-1972/?tid=19495"]], "dansko-10-korun": [["uCoin", "https://en.ucoin.net/coin/denmark-10-kroner-1989-1993/?tid=5635"]], "egypt-1-millieme": [["uCoin", "https://en.ucoin.net/catalog/?country=egypt&period=475"]], "egypt-5-milliemes-1917-a": [["uCoin", "https://en.ucoin.net/catalog/?country=egypt&period=481"]], "egypt-5-milliemes-1917-b": [["uCoin", "https://en.ucoin.net/catalog/?country=egypt&period=481"]], "egypt-5-milliemes-1943": [["uCoin", "https://en.ucoin.net/catalog/?country=egypt&period=475"]], "egypt-10-milliemes-1958": [["uCoin", "https://en.ucoin.net/coin/egypt-10-milliemes-1955-1958/?tid=52897"]], "egypt-10-milliemes-1967": [["uCoin", "https://en.ucoin.net/coin/egypt-10-milliemes-1967/?tid=50197"]], "egypt-2-piastry-1942": [["uCoin", "https://en.ucoin.net/coin/egypt-2-piastres-1937-1942/?tid=56936"]], "egypt-2-piastry-1944": [["uCoin", "https://en.ucoin.net/coin/egypt-2-piastres-1944/?tid=56939"]], "ekvador-10-centavos": [["uCoin", "https://en.ucoin.net/coin/ecuador-10-centavos-1946/?tid=35798"]], "ekvador-20-centavos": [["uCoin", "https://en.ucoin.net/coin/ecuador-20-centavos-1942-1944/?tid=35804"]], "ekvador-1-sucre-1928": [["uCoin", "https://en.ucoin.net/catalog/?cl=UN-SUCRE"]], "ekvador-1-sucre-1937": [["uCoin", "https://en.ucoin.net/catalog/?cl=UN-SUCRE"]], "finsko-1-penni-1969": [["uCoin", "https://en.ucoin.net/coin/finland-1-penni-1963-1969/?tid=15026"]], "finsko-1-penni-1973": [["uCoin", "https://en.ucoin.net/catalog/?cl=SUOMEN-TASAVALTA"]], "finsko-10-pennia-1963": [["uCoin", "https://en.ucoin.net/coin/finland-10-pennia-1963-1982/?tid=15103"]], "finsko-10-pennia-1972": [["uCoin", "https://en.ucoin.net/coin/finland-10-pennia-1963-1982/?tid=15103"]], "finsko-5-markkaa": [["uCoin", "https://en.ucoin.net/coin/finland-5-markkaa-1953-1962/?tid=19203"]], "guatemala-1-centavo": [["uCoin", "https://en.ucoin.net/coin/guatemala-1-centavo-1949-1954/?tid=31170"]], "guatemala-2-centavos": [["uCoin", "https://en.ucoin.net/coin/guatemala-2-centavos-1932/?tid=65835"]], "guatemala-1-4-quetzalu": [["uCoin", "https://en.ucoin.net/coin/guatemala-1-4-quetzal-1926-1949/?tid=65869"]], "habes-5-santeem": [["uCoin", "https://en.ucoin.net/coin/ethiopia-5-santeem-1944/?tid=66942"]], "habes-10-santeem": [["uCoin", "https://en.ucoin.net/coin/ethiopia-10-santeem-1944/?tid=66943"]], "habes-50-santeem": [["uCoin", "https://en.ucoin.net/coin/ethiopia-50-santeem-1944/?tid=66946"]], "pakistan-1-pice": [["uCoin", "https://en.ucoin.net/catalog/?country=pakistan"]], "pakistan-1-2-anny": [["uCoin", "https://en.ucoin.net/coin/pakistan-1-2-anna-1953-1958/?tid=52168"]], "pakistan-1-anna-1949": [["uCoin", "https://en.ucoin.net/coin/pakistan-1-anna-1948-1952/?tid=52171"]], "pakistan-1-anna-1950": [["uCoin", "https://en.ucoin.net/coin/pakistan-1-anna-1948-1952/?tid=52171"]], "pakistan-1-anna-1952": [["uCoin", "https://en.ucoin.net/coin/pakistan-1-anna-1948-1952/?tid=52171"]], "pakistan-1-anna-1956": [["uCoin", "https://en.ucoin.net/coin/pakistan-1-anna-1956/?cid=52179"]], "pakistan-2-anny-1948": [["uCoin", "https://en.ucoin.net/coin/pakistan-2-annas-1948-1951/?tid=52213"]], "pakistan-2-anny-1949": [["uCoin", "https://en.ucoin.net/coin/pakistan-2-annas-1948-1951/?tid=52213"]], "pakistan-2-anny-1955": [["uCoin", "https://en.ucoin.net/catalog/?country=pakistan&period=416"]], "panama-1-2-balboa-1934": [["uCoin", "https://en.ucoin.net/coin/panama-1-2-balboa-1930-1947/?tid=70935"]], "panama-1-2-balboa-1947": [["uCoin", "https://en.ucoin.net/coin/panama-1-2-balboa-1930-1947/?tid=70935"]], "panama-1-balboa-1931": [["uCoin", "https://en.ucoin.net/coin/panama-1-balboa-1931-1947/?tid=70937"]], "panama-1-balboa-1947": [["uCoin", "https://en.ucoin.net/coin/panama-1-balboa-1931-1947/?tid=70937"]], "australie-1-cent": [["Wikipedie", "https://en.wikipedia.org/wiki/Coins_of_the_Australian_dollar"], ["uCoin", "https://en.ucoin.net/coin/australia-1-cent-1966-1984/?tid=13243"]], "australie-2-centy": [["Wikipedie", "https://en.wikipedia.org/wiki/Coins_of_the_Australian_dollar"], ["uCoin", "https://en.ucoin.net/catalog/?country=australia"]], "australie-10-centu": [["Wikipedie", "https://en.wikipedia.org/wiki/Coins_of_the_Australian_dollar"], ["uCoin", "https://en.ucoin.net/catalog/?country=australia"]], "australie-20-centu": [["Wikipedie", "https://en.wikipedia.org/wiki/Coins_of_the_Australian_dollar"], ["uCoin", "https://en.ucoin.net/coin/australia-20-cents-1966-1984/?tid=13450"]], "australie-1-dolar": [["Wikipedie", "https://en.wikipedia.org/wiki/Coins_of_the_Australian_dollar"], ["uCoin", "https://en.ucoin.net/catalog/?country=australia"]], "australie-2-dolary": [["Wikipedie", "https://en.wikipedia.org/wiki/Coins_of_the_Australian_dollar"], ["uCoin", "https://en.ucoin.net/catalog/?country=australia"]]};
const ALIGN={coin:'coin ↑↓',medal:'medal ↑↑'};
const fmt=(x,n=1)=>x.toLocaleString('cs-CZ',{minimumFractionDigits:n,maximumFractionDigits:n});
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

// ---------- mapa ----------
// sjednocení dat: albánské mince (ručně) + ostatní z data/coins.json
COINS=COINS.map(c=>({...c,texA:`tex/${c.obv}.jpg`,texB:`tex/${c.rev}.jpg`,texE:`tex/${c.rev}_edge.jpg`,thA:`tex/thumb_${c.obv}.jpg`,thB:`tex/thumb_${c.rev}.jpg`,R:c.d/2*1.005,hole:0,shape:'round',t3d:c.t,src:'Numista, uCoin, Stash of Coins'}));
const norm=c=>({...c,texA:`tex2/${c.id}_a.jpg`,texB:`tex2/${c.id}_b.jpg`,texE:`tex2/${c.id}_e.jpg`,thA:`tex2/${c.id}_ta.jpg`,thB:`tex2/${c.id}_tb.jpg`});
const coinsOf=id=>COINS.filter(c=>c.country===id).sort((a,b)=>a.d-b.d||String(a.year).localeCompare(String(b.year)));
const setStatus=()=>COUNTRIES.forEach(c=>c.status=coinsOf(c.id).length?'a':'p');setStatus();
const byIso={};COUNTRIES.forEach(c=>c.iso.forEach(i=>byIso[i]=c));
const svg=d3.select('#map'),wrap=$('mapwrap');
const defs=svg.append('defs');
defs.append('pattern').attr('id','hatch').attr('patternUnits','userSpaceOnUse').attr('width',6).attr('height',6).attr('patternTransform','rotate(45)')
  .call(p=>{p.append('rect').attr('width',6).attr('height',6).attr('fill','var(--prep)');p.append('rect').attr('width',2).attr('height',6).attr('fill','#ffffff38')});
const gMap=svg.append('g'),gOce=svg.append('g'),gLab=svg.append('g');
// názvy oceánů (zeměpisná délka, šířka)
const OCEANS=[['Tichý oceán',-140,8],['Tichý oceán',165,12],['Atlantský oceán',-42,30],['Atlantský oceán',-17,-26],['Indický oceán',78,-24],['Severní ledový oceán',-150,79],['Jižní oceán',40,-58]];
let oce=[];
let feats=[],proj,path,curT=d3.zoomIdentity,selC=null,labels=[];
const zoom=d3.zoom().scaleExtent([1,40]).on('zoom',e=>{curT=e.transform;gMap.attr('transform',curT);drawLabels();
  const k=curT.k;defs.select('#hatch').attr('width',6/k).attr('height',6/k).selectAll('rect').attr('height',6/k).filter((d,i)=>i===0).attr('width',6/k);defs.select('#hatch rect:nth-child(2)').attr('width',2/k)});
svg.call(zoom).on('dblclick.zoom',null);
// největší část státu – podle ní umístíme popisek (Francie, USA…)
function mainPart(f){if(f.geometry.type!=='MultiPolygon')return f;let best=null,ba=-1;for(const c of f.geometry.coordinates){const p={type:'Feature',geometry:{type:'Polygon',coordinates:c}},a=d3.geoArea(p);if(a>ba){ba=a;best=p}}return best}
Promise.all([fetch('data/borders.json').then(r=>r.json()),fetch('data/coins.json').then(r=>r.json())]).then(([topo,more])=>{
  COINS=COINS.concat(more.map(norm));setStatus();fillQuick();
  feats=topojson.feature(topo,topo.objects.countries).features.filter(f=>f.id!=='010');
  feats.forEach(f=>{f.col=byIso[f.id]||null;f.main=mainPart(f)});
  drawMap();new ResizeObserver(drawMap).observe(wrap);
  fromHash();
});
function drawMap(){
  const w=wrap.clientWidth,h=wrap.clientHeight;if(!w||!feats.length)return;
  svg.attr('viewBox',`0 0 ${w} ${h}`);
  proj=d3.geoNaturalEarth1().fitExtent([[10,60],[w-10,h-10]],{type:'FeatureCollection',features:feats});
  path=d3.geoPath(proj);
  const [[bx0,by0],[bx1,by1]]=path.bounds({type:'Sphere'});
  zoom.extent([[0,0],[w,h]]).translateExtent([[bx0-w*.3,by0-h*.15],[bx1+w*.3,by1+h*.15]]);
  gMap.selectAll('*').remove();
  gMap.append('path').attr('class','grat').attr('d',path(d3.geoGraticule10()));
  gMap.selectAll('path.c').data(feats).join('path')
    .attr('class',f=>'c'+(f.col?' '+f.col.status:'')+(selC&&f.col===selC?' sel':''))
    .attr('d',path)
    .on('click',(e,f)=>{if(f.col)selectCountry(f.col)})
    .append('title').text(f=>f.properties.name+(f.col?'':' – bez mincí'));
  gMap.selectAll('path.c.a,path.c.p,path.c.sel').raise();
  oce=OCEANS.map(([text,lon,lat])=>{const p=proj([lon,lat]);return{text,x:p[0],y:p[1]}});
  labels=feats.filter(f=>f.properties.name).map(f=>{const c=path.centroid(f.main),b=path.bounds(f.main);return{f,x:c[0],y:c[1],size:Math.max(b[1][0]-b[0][0],b[1][1]-b[0][1]),pri:f.col?2:0,text:f.col?(f.col.short||f.col.name):f.properties.name,area:d3.geoArea(f)}})
    .filter(l=>isFinite(l.x));
  // jeden popisek na položku sbírky: u více států (Brit. vých. Afrika) uprostřed celku, jinak u největšího území s daným kódem
  const done=new Set();labels=labels.sort((a,b)=>b.area-a.area).filter(l=>{if(!l.f.col)return true;if(done.has(l.f.col.id))return false;done.add(l.f.col.id);
    if(l.f.col.iso.length>1){const c=path.centroid({type:'FeatureCollection',features:feats.filter(f=>f.col===l.f.col).map(f=>f.main)});l.x=c[0];l.y=c[1]}return true});
  labels.sort((a,b)=>b.pri-a.pri||b.size-a.size);
  gMap.attr('transform',curT);drawLabels();
  if(selC)zoomTo(selC);
}
function drawLabels(){
  const k=curT.k,placed=[],out=[];
  for(const l of labels){
    const fs=l.pri?14:12,wpx=l.text.length*fs*0.56,big=l.size*k;
    if(!l.pri&&big<wpx*0.9)continue;
    const [x,y]=curT.apply([l.x,l.y]);
    const r={x0:x-wpx/2-3,x1:x+wpx/2+3,y0:y-fs*0.7,y1:y+fs*0.7};
    if(placed.some(q=>r.x0<q.x1&&r.x1>q.x0&&r.y0<q.y1&&r.y1>q.y0))continue;
    placed.push(r);out.push({...l,sx:x,sy:y})}
  const oo=[];for(const o of oce){const [x,y]=curT.apply([o.x,o.y]),w=o.text.length*7.6;const r={x0:x-w/2,x1:x+w/2,y0:y-8,y1:y+8};if(placed.some(q=>r.x0<q.x1&&r.x1>q.x0&&r.y0<q.y1&&r.y1>q.y0))continue;oo.push({...o,sx:x,sy:y})}
  gOce.selectAll('text').data(oo).join('text').attr('class','o').attr('x',d=>d.sx).attr('y',d=>d.sy).text(d=>d.text);
  gLab.selectAll('text').data(out,d=>d.text).join('text').attr('class',d=>d.f.col?d.f.col.status:'').attr('x',d=>d.sx).attr('y',d=>d.sy).text(d=>d.text);
}
function zoomTo(col){
  const fs=feats.filter(f=>col.iso.includes(f.id)).map(f=>f.main);if(!fs.length)return;
  const [[x0,y0],[x1,y1]]=path.bounds({type:'FeatureCollection',features:fs});
  const w=wrap.clientWidth,h=wrap.clientHeight,dw=$('drawer').offsetWidth,side=w>700,aw=side?w-dw:w,ah=side?h:h*0.38;
  const k=Math.min(10,0.55/Math.max((x1-x0)/aw,(y1-y0)/ah));
  const t=d3.zoomIdentity.translate(aw/2,(side?h/2:ah/2+20)).scale(k).translate(-(x0+x1)/2,-(y0+y1)/2);
  svg.transition().duration(matchMedia('(prefers-reduced-motion:reduce)').matches?0:650).call(zoom.transform,t);
}
function selectCountry(col){
  selC=col;gMap.selectAll('path.c').classed('sel',f=>f.col===col);gMap.selectAll('path.sel').raise();
  $('dtitle').textContent=col.name;
  const list=coinsOf(col.id);
  $('dlist').innerHTML=list.length?list.map(c=>{const s=64;return `<button class="coin" data-id="${c.id}"><span class="pic"><img src="${c.thA}" alt="" width="${s}" height="${s}" loading="lazy"></span><span><b>${esc(c.name)}</b><span>${c.year} · ${esc(c.metal)}</span></span></button>`}).join('')
    :'<p class="empty">Skeny mincí z této země máme, ale zatím nejsou zpracované pro 3D prohlížení.</p>';
  const d=$('drawer');d.classList.add('on');d.setAttribute('aria-hidden','false');
  $('quick').value=col.id;
  zoomTo(col);
}
function closeDrawer(){selC=null;$('drawer').classList.remove('on');$('drawer').setAttribute('aria-hidden','true');gMap.selectAll('path.c').classed('sel',false);$('quick').value=''}
$('dclose').addEventListener('click',closeDrawer);
$('dlist').addEventListener('click',e=>{const b=e.target.closest('.coin');if(b)open(b.dataset.id)});
function fillQuick(){$('quick').innerHTML='<option value="">Vybrat zemi…</option>'+[...COUNTRIES].filter(c=>c.status==='a').sort((a,b)=>a.name.localeCompare(b.name,'cs')).map(c=>`<option value="${c.id}">${esc(c.name)} (${coinsOf(c.id).length})</option>`).join('')}
fillQuick();
$('quick').addEventListener('change',e=>{const c=COUNTRIES.find(x=>x.id===e.target.value);if(c)selectCountry(c);else closeDrawer()});
$('zin').addEventListener('click',()=>svg.transition().duration(250).call(zoom.scaleBy,1.6));
$('zout').addEventListener('click',()=>svg.transition().duration(250).call(zoom.scaleBy,1/1.6));
$('zall').addEventListener('click',()=>svg.transition().duration(400).call(zoom.transform,d3.zoomIdentity));

// ---------- three.js ----------
const stage=$('stage');
const renderer=new THREE.WebGLRenderer({antialias:true,alpha:true});
renderer.setPixelRatio(Math.min(devicePixelRatio,2));
renderer.outputColorSpace=THREE.SRGBColorSpace;
stage.prepend(renderer.domElement);
const scene=new THREE.Scene();
const camera=new THREE.PerspectiveCamera(28,1,1,2000);
scene.add(camera);
// světla jsou připnutá ke kameře: ať se mince otočí jakkoli, strana obrácená k divákovi je nasvícená stejně
scene.add(new THREE.AmbientLight(0xffffff,0.9));
const key=new THREE.DirectionalLight(0xffffff,1.1);key.position.set(-0.45,0.55,1);camera.add(key);key.target.position.set(0,0,-1);camera.add(key.target);
const fill=new THREE.DirectionalLight(0xffffff,0.35);fill.position.set(0.5,-0.3,1);camera.add(fill);fill.target.position.set(0,0,-1);camera.add(fill.target);
const controls=new OrbitControls(camera,renderer.domElement);
controls.enableDamping=true;controls.minDistance=25;controls.maxDistance=400;
const loader=new THREE.TextureLoader();
const aniso=renderer.capabilities.getMaxAnisotropy();
const texCache={};
function tex(src){if(texCache[src])return texCache[src];const t=loader.load(src);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=aniso;return texCache[src]=t}

// obrysy (mm, proti směru hodinových ručiček)
function circleOutline(r,n=160){const p=[];for(let i=0;i<n;i++){const a=i/n*Math.PI*2;p.push([r*Math.cos(a),r*Math.sin(a)])}return p}
function polyOutline(dc,sides,rc,phaseDeg,seg=8){
  const p=[],h=Math.PI/sides,ph=phaseDeg*Math.PI/180;
  for(let k=0;k<sides;k++){const a=ph+2*Math.PI*k/sides,cx=dc*Math.cos(a),cy=dc*Math.sin(a);
    for(let j=0;j<=seg;j++){const b=a-h+2*h*j/seg;p.push([cx+rc*Math.cos(b),cy+rc*Math.sin(b)])}}
  return p}
// mince z polárního obrysu: radii[i] = poloměr (mm) ve směru i/N·2π; R = polovina šířky textury (mm); hole = poloměr díry (mm)
// skupiny: 0 přední strana (+Z), 1 zadní (−Z, UV zrcadlené, aby se při otočení kolem svislé osy četla správně), 2 hrana (vnější i vnitřní)
function coinGeometryR(radii,R,t,hole=0){
  const n=radii.length,z=t/2,D=2*R,P=[],N=[],U=[],I=[],g=new THREE.BufferGeometry();
  const pt=radii.map((r,i)=>{const a=i/n*Math.PI*2;return[r*Math.cos(a),r*Math.sin(a)]});
  const hp=hole?radii.map((r,i)=>{const a=i/n*Math.PI*2;return[hole*Math.cos(a),hole*Math.sin(a)]}):null;
  let v=0;
  const cap=(zz,nz,mir)=>{const u=(x,y)=>[mir?-x/D+.5:x/D+.5,y/D+.5],s0=v;
    if(!hole){P.push(0,0,zz);N.push(0,0,nz);U.push(.5,.5);pt.forEach(([x,y])=>{P.push(x,y,zz);N.push(0,0,nz);U.push(...u(x,y))});
      for(let i=0;i<n;i++){const a=s0+1+i,b=s0+1+(i+1)%n;nz>0?I.push(s0,a,b):I.push(s0,b,a)}v+=n+1}
    else{pt.forEach(([x,y],i)=>{P.push(x,y,zz);N.push(0,0,nz);U.push(...u(x,y));const[hx,hy]=hp[i];P.push(hx,hy,zz);N.push(0,0,nz);U.push(...u(hx,hy))});
      for(let i=0;i<n;i++){const o0=s0+2*i,i0=o0+1,o1=s0+2*((i+1)%n),i1=o1+1;nz>0?I.push(i0,o0,o1,i0,o1,i1):I.push(i0,o1,o0,i0,i1,o1)}v+=2*n}};
  const c0=I.length;cap(z,1,false);g.addGroup(c0,I.length-c0,0);
  const c1=I.length;cap(-z,-1,true);g.addGroup(c1,I.length-c1,1);
  const c2=I.length;
  const wall=(ring,out)=>{const nr=ring.map((p,i)=>{const a=ring[(i-1+n)%n],b=ring[(i+1)%n],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1;return out?[dy/l,-dx/l]:[-dy/l,dx/l]});
    const s0=v;for(let i=0;i<=n;i++){const k=i%n,[x,y]=ring[k],[nx,ny]=nr[k],u=i/n;P.push(x,y,-z,x,y,z);N.push(nx,ny,0,nx,ny,0);U.push(u,0,u,1)}
    for(let i=0;i<n;i++){const b0=s0+2*i,t0=b0+1,b1=b0+2,t1=b0+3;out?I.push(b0,b1,t1,b0,t1,t0):I.push(b0,t1,b1,b0,t0,t1)}v+=2*(n+1)};
  wall(pt,true);if(hole)wall(hp,false);
  g.addGroup(c2,I.length-c2,2);
  g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setIndex(I);return g}
const polyRadii=(o,n)=>{const a=o.map(p=>[(Math.atan2(p[1],p[0])+2*Math.PI)%(2*Math.PI),Math.hypot(p[0],p[1])]).sort((x,y)=>x[0]-y[0]);const r=[];for(let i=0;i<n;i++){const t=i/n*2*Math.PI;let j=a.findIndex(q=>q[0]>=t);if(j<0)j=0;const q1=a[j],q0=a[(j-1+a.length)%a.length];let d=q1[0]-q0[0];if(d<0)d+=2*Math.PI;let f=t-q0[0];if(f<0)f+=2*Math.PI;r.push(q0[1]+(q1[1]-q0[1])*(d?f/d:0))}return r};
const toRadii=(o)=>{const n=o.length,r=[];for(let i=0;i<n;i++)r.push(Math.hypot(...o[i]));return r};
const faceMat=(map,o={})=>new THREE.MeshStandardMaterial({map,bumpMap:map,bumpScale:o.bump??1.6,metalness:o.metal??.15,roughness:o.rough??.6,emissiveMap:map,emissive:new THREE.Color(o.glow??0.5,o.glow??0.5,o.glow??0.5)});

// pravítko v mm, začíná na levém okraji mince
function ruler(len){const px=24,W=len*px+4,H=70,c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');
  x.fillStyle='#333';x.fillRect(0,0,W,3);x.font='600 22px Montserrat, Arial, sans-serif';
  for(let i=0;i<=len;i++){const h=i%10===0?30:i%5===0?20:11;x.fillRect(i*px,0,2,h)}
  for(let i=0;i<=len;i+=10){x.textAlign=i===0?'left':i>=len-2?'right':'center';x.fillText(i===0?'0':i/10+' cm',i*px+(i===0?0:i>=len-2?2:1),60)}
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=aniso;
  const w=W/px,h=H/px;const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:t,transparent:true,depthWrite:false}));
  m.userData={w,h};return m}

// stav
let viewerOn=false,group=null,pieces=[],cur=null,spin=false,showRef=true,lbls=[],total=60;
function makePiece(mesh,align,h){const pivot=new THREE.Group();pivot.add(mesh);return{pivot,mesh,align,h,rx:0,ry:0,tx:0,ty:0}}
function build(c){
  if(group){scene.remove(group);group.traverse(o=>{if(o.geometry)o.geometry.dispose();if(o.material&&o.material.map&&o.material.map.isCanvasTexture)o.material.map.dispose()})}
  group=new THREE.Group();pieces=[];
  const R=c.d/2;
  const radii=c.outline||Array.from({length:180},()=>c.d/2);
  const em=t=>new THREE.MeshStandardMaterial({map:t,metalness:.15,roughness:.65,emissiveMap:t,emissive:new THREE.Color(.5,.5,.5)});
  const coin=new THREE.Mesh(coinGeometryR(radii,c.R,c.t3d,c.hole*c.R),[faceMat(tex(c.texA)),faceMat(tex(c.texB)),em(tex(c.texE))]);
  const refO=polyOutline(REF.dc,13,REF.rc,REF.phase);
  const o={metal:.3,rough:.5,bump:1.1,glow:.4};
  const ref=new THREE.Mesh(coinGeometryR(polyRadii(refO,360),REF.R,REF.t),[faceMat(tex('tex/czk20_front.jpg'),o),faceMat(tex('tex/czk20_back.jpg'),o),new THREE.MeshStandardMaterial({map:tex('tex/czk20_edge.jpg'),metalness:.3,roughness:.45,emissiveMap:tex('tex/czk20_edge.jpg'),emissive:new THREE.Color(.45,.45,.45)})]);
  const gap=9,rr=REF.R;
  total=2*R+gap+2*rr;
  const pc=makePiece(coin,c.align,R),pr=makePiece(ref,REF.align,rr);
  pc.pivot.position.x=-total/2+R;pr.pivot.position.x=total/2-rr;
  pieces=[pc,pr];
  group.add(pc.pivot,pr.pivot);
  // samostatné měřítko pod každou mincí
  const yb=-Math.max(R,rr)-4;
  // pravítko visí v držáku, který se natáčí ke kameře, takže je čitelné z obou stran a vždy začíná na levém okraji mince
  const mk=(p,len,left)=>{const h=new THREE.Group(),rl=ruler(len);rl.position.set(left+rl.userData.w/2,yb-rl.userData.h/2,0);h.add(rl);h.position.x=p.pivot.position.x;p.ruler=h;group.add(h)};
  mk(pc,Math.ceil(c.d/5)*5,-Math.max(...radii.map((r,i)=>-r*Math.cos(i/radii.length*2*Math.PI))));
  mk(pr,30,-REF.d/2);
  scene.add(group);
  applyRef();resetView();
}
function applyRef(){if(!pieces[1])return;pieces[1].pivot.visible=showRef;pieces[1].ruler.visible=showRef}
function resetView(){
  pieces.forEach(p=>{p.tx=p.ty=0});
  resize();const w=total+16;
  const dist=w/2/Math.tan(THREE.MathUtils.degToRad(camera.fov/2))/Math.min(camera.aspect,1.6)*1.05;
  controls.enableDamping=false;camera.position.set(0,0,dist);controls.target.set(0,-3,0);controls.update();controls.enableDamping=true}
// otočení na druhou stranu kolem svislé osy; obě strany stojí rovně
function flip(p){p.ty=Math.round(p.ty/Math.PI)*Math.PI+Math.PI}
function showFace(p,f){p.tx=0;p.ty=f===1?Math.PI:0}
function resize(){const r=stage.getBoundingClientRect();if(!r.width)return;renderer.setSize(r.width,r.height,false);camera.aspect=r.width/r.height;camera.updateProjectionMatrix()}
new ResizeObserver(resize).observe(stage);
const v3=new THREE.Vector3();
function loop(){
  requestAnimationFrame(loop);
  if(!viewerOn)return;
  pieces.forEach(p=>{if(spin)p.ty+=0.012;p.rx+=(p.tx-p.rx)*0.09;p.ry+=(p.ty-p.ry)*0.09;p.pivot.rotation.set(p.rx,p.ry,0);
    if(p.ruler)p.ruler.rotation.y=Math.atan2(camera.position.x-p.ruler.position.x,camera.position.z)});
  controls.update();renderer.render(scene,camera);
}
loop();

// ---------- open / close ----------
function open(id){
  const c=COINS.find(x=>x.id===id);if(!c)return;cur=c;
  const co=COUNTRIES.find(x=>x.id===c.country);
  $('vtitle').textContent=c.name;$('vsub').textContent=c.year?'exemplář z roku '+c.year:'';
  const src=(SRC[c.id]||[]).map(([n,u])=>`<a href="${u}" target="_blank" rel="noopener">${n}</a>`).join(', ');
  $('vdl').innerHTML=[['Země původu',co?co.name+(co.note?' ('+co.note+')':''):''],['Doba ražby',PERIOD[c.id]||'neuvedeno'],['Kov',c.metal],['Hmotnost',fmt(c.m,2).replace(/0$/,'')+' g'],[c.shape==='hex'?'Průměr (přes rohy)':c.outline?'Největší šířka':'Průměr',fmt(c.d,c.d%1?2:1).replace(/0$/,'')+' mm']].map(([a,b])=>`<div><dt>${a}</dt><dd>${esc(b)}</dd></div>`).join('')+`<div><dt>Zdroj dat</dt><dd>${src}</dd></div>`;
  $('viewer').classList.add('on');viewerOn=true;document.body.style.overflow='hidden';
  $('load').style.display='';
  if(location.hash!=='#'+id)history.replaceState(null,'','#'+id);
  requestAnimationFrame(()=>{build(c);$('close').focus();
    setTimeout(()=>$('load').style.display='none',300)})
}
function close(){$('viewer').classList.remove('on');viewerOn=false;spin=false;$('bSpin').setAttribute('aria-pressed','false');document.body.style.overflow='';history.replaceState(null,'',location.pathname+location.search);document.querySelector(`.coin[data-id="${cur?.id}"]`)?.focus()}
$('close').addEventListener('click',close);
addEventListener('keydown',e=>{if(e.key!=='Escape')return;if(viewerOn)close();else if(selC)closeDrawer()});
$('bFlip').addEventListener('click',()=>pieces.forEach(flip));
$('bEdge').addEventListener('click',()=>pieces.forEach(p=>{const m=((p.ty%Math.PI)+Math.PI)%Math.PI;p.ty+=Math.abs(m-Math.PI/2)<.05?Math.PI/2:Math.PI/2-m}));
$('bSpin').addEventListener('click',e=>{spin=!spin;e.currentTarget.setAttribute('aria-pressed',spin);if(!spin)pieces.forEach(p=>{p.ty=Math.round(p.ty/Math.PI)*Math.PI})});
$('bRef').addEventListener('click',e=>{showRef=!showRef;e.currentTarget.setAttribute('aria-pressed',showRef);applyRef()});
$('bReset').addEventListener('click',resetView);
function fromHash(){const h=location.hash.slice(1),c=COINS.find(c=>c.id===h);if(c){if(!selC)selectCountry(COUNTRIES.find(x=>x.id===c.country));open(h)}else if(viewerOn)close()}
addEventListener('hashchange',fromHash);
window.__dbg={pieces,get p(){return pieces}};
}
