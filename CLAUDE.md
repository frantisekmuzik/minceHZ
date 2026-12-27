# minceHZ – prohlížečka mincí H+Z

Statická webová aplikace: mapa světa s historickými hranicemi → klik na stát → panel se seznamem mincí → 3D prohlížení mince vedle dnešní 20 Kč ve stejném měřítku. Bez build kroku, hostováno na GitHub Pages z větve `main`, složka `/` (soubor `.nojekyll` vypíná Jekyll).

Komunikace s autorem probíhá česky, texty v aplikaci jsou česky.

Lokální spuštění: `python -m http.server` v kořeni repozitáře a otevřít `http://localhost:8000/`. Přímé otevření `index.html` ze souboru nefunguje, protože `fetch` dat neprojde.

## Struktura

| Cesta | Co to je |
|---|---|
| `index.html` | Celé rozhraní a styly (CSS uvnitř). Načítá d3 7.9, topojson-client 3.1, three.js 0.160 (importmap) a písma Montserrat + Open Sans (@fontsource), vše z cdn.jsdelivr.net. |
| `viewer.js` | Veškerá logika (ES modul): data zemí `COUNTRIES`, albánské mince `COINS`, 20 Kč `REF`, doby ražby `PERIOD`, odkazy na zdroje `SRC`, mapa (d3), seznam mincí (drawer), 3D scéna (three.js), otevírání přes `#id-mince` v URL. |
| `data/coins.json` | Mince mimo Albánii (generuje `tools/coins/build.py`). Pole: `id, country, name, year, metal, d` (mm), `t` (katalog, může být `null`), `t3d` (tloušťka pro 3D), `tEst` (tloušťka odhadnutá z hmotnosti), `m` (g), `shape` (`round`/`hole`/`hex`/`scallop`/`square`…), `R` (poloviční šířka textury v mm), `hole` (poloměr díry jako podíl `R`), `outline` (jen neokrouhlé: 360 poloměrů v mm, úhel proti směru hodin od osy +x), `dup` (chybí sken rubu). `km`, `align`, `note`, `src` se v UI nezobrazují. |
| `data/borders.json` | TopoJSON, objekt `countries`, `properties.name` = český název z doby. Generuje `tools/borders/build_borders.py`. |
| `tex2/<id>_a.jpg`, `_b.jpg` | Textury líce a rubu (1024 px, mince je vepsaná do čtverce o straně `2R`, okolí vyplněné barvou okraje). |
| `tex2/<id>_ta.jpg`, `_tb.jpg` | Náhledy 256 px (seznam v panelu). |
| `tex2/<id>_e.jpg` | Textura hrany (jednobarevný pruh se šumem). |
| `tex/` | Starší pojmenování: albánské mince (`albanie1lek.jpg` = líc, `albanie1lek.z.jpg` = rub, `thumb_*`, `*_edge`) a 20 Kč (`czk20_front` = sv. Václav, `czk20_back` = lev, `czk20_edge`). |
| `tools/coins/` | Zpracování skenů → textury a `data/coins.json` (viz postup níže). `data/` uvnitř = naměřená data a katalog (v gitu), `work/` = převedené skeny (není v gitu). |
| `tools/borders/` | Sestavení `data/borders.json` z projektové geodatabáze `hranice.gdb` (není v repozitáři). |
| `tools/requirements.txt` | Python balíčky pro nástroje. |

## Požadavky na vzhled a chování (odsouhlasené autorem)

Styl webů katedry (vzor: zeleznice.namapach.cz a jeho stránka map.php):
- hlavní barva tmavě zelená `#014911`, světlejší akcent `#0a6a22`, jinak černá, bílá a šedé;
- černá hlavička 60 px, název Montserrat 700 bílý se zeleným proužkem vlevo; text Open Sans, šedý `#666`;
- ovládací tlačítka 3D „visí“ pod hlavičkou jako záložky (černé, zaoblené dole, zapnuté zeleně);
- černá patička s drobným textem; bez zbytečných ozdob.

Mapa:
- historické hranice (Afrika a Amerika 1950, Asie a Oceánie 1964, Evropa doplněná podle stavu 1950–1964), ne dnešní;
- státy s mincemi zeleně, ostatní šedě; popisky států, státy s mincemi výrazněji;
- klik na stát nebo výběr v rozbalovacím seznamu v hlavičce otevře vpravo panel se seznamem mincí a přiblíží stát;
- mapu nejde odtáhnout pryč (`translateExtent` podle rozsahu zeměkoule + rezerva), přiblížení 1–40×;
- náhledy mincí v panelu jsou všechny stejně velké (64 px).

3D prohlížečka:
- záhlaví obsahuje název, „exemplář z roku …“ a údaje: Země původu, Doba ražby, Kov, Hmotnost, Průměr (u šestiúhelníku „Průměr (přes rohy)“, u jiných neokrouhlých „Největší šířka“) a Zdroj dat s odkazem na konkrétní stránku katalogu;
- vedle mince je vždy 20 Kč ve stejném měřítku, každá má vlastní pravítko v mm, pravítko je čitelné z obou stran;
- světla jsou připnutá ke kameře a textury mají emisní složku, takže se při otáčení nemění nasvícení;
- po otevření je vždy vidět líc (strana s hodnotou) a 20 Kč ukazuje stejný typ strany (obě hodnota, nebo obě znak);
- obě strany stojí rovně, otáčí se kolem svislé osy; tlačítka Otočit, Hrana, Auto-rotace, 20 Kč, Výchozí pohled;
- otevření je okamžité, bez animace „vyletujícího“ náhledu.

Autor nechal odstranit (nevracet):
- srovnávací tabulku průměru, tloušťky a hmotnosti proti 20 Kč;
- náhledy líce a rubu v bočním panelu a celý pravý panel prohlížečky (údaje jsou jen v záhlaví);
- katalogová čísla (KM#) v záhlaví i v seznamu;
- poznámky typu „Ve složce označeno jako …“ a jiné interní poznámky v UI;
- nadpisy a průměr nad 3D modely;
- řádek pod názvem státu v panelu (např. „dnes DR Kongo · 4 mince“);
- větu o skenech a katalozích v patičce (zůstal jen zdroj 20 Kč a popis mapy);
- dřívější vzhledy: tmavý „AI“ styl i styl webu Havlasa (zelené pruhy po stranách, Georgia).

## Pravidla: líc, rub, natočení, názvy skenů

- Skeny jsou v projektové složce se skeny (mimo repozitář), podsložky podle zemí (`albanie`, `argentina`, …), soubory PDF nebo TIF, asi 800 dpi.
- Pár skenů tvoří soubor bez přípony a soubor s příponou `z` (`…z`, `…-z` nebo `….z`): **soubor bez `z` = strana s hodnotou = líc** (v aplikaci přední strana, `_a`), **soubor se `z` = rub** (`_b`). Názvy ale nejsou spolehlivé: u některých je strana s hodnotou ve `z` souboru a některé soubory mají v názvu jinou hodnotu nebo rok než mince. Rozhoduje obraz, ne název; páry a strany jsou určené v `tools/coins/catalog.py` (`val` = sken strany s hodnotou, `oth` = druhá strana).
- Klíč skenu = `<zem>__<nazev-souboru>` (ASCII, malá písmena, pomlčky), vytváří ho `conv.py`.
- Rozměr mince se bere z katalogu (`d`), ne z DPI skenu: DPI v TIF bývá o 6–10 % mimo. U neokrouhlých mincí je `d` největší šířka (šestiúhelník přes rohy).
- Okraj mince: maska skenu zahrnuje světlý stín skeneru, proto se poloměr bere z `rad.json` (`rin`), jinak by mince vyšly o 4–12 % menší a kolem textury by byl bílý lem.
- Natočení: textura musí stát „rovně“ – text, číslice, portrét nebo státní znak svisle, horní okraj motivu nahoře. Obě strany se zobrazují jako medaile (bez otočení o 180° podle `align`), protože se mince otáčí kolem svislé osy.
  - Konečný úhel každého skenu je v `tools/coins/data/angles.json` (° proti směru hodin, jak ho bere `cv2.getRotationMatrix2D`). `measure.py` dává jen první odhad (`sym`, osa zrcadlové souměrnosti), který u portrétů a u znaků bývá špatně o 180° nebo o desítky stupňů.
  - U neokrouhlých mincí se rub automaticky doladí (±20°) tak, aby jeho obrys seděl na zrcadlený obrys líce; obrys geometrie se bere z líce.
  - Kontrola: `python dials.py <id>…` → `work/dials.jpg` s ciferníkem; úhel, kam ukazuje „nahoru“ motivu (po směru hodin), přičti k úhlu klíče v `angles.json` a sestav znovu.
- Mince, kde chybí sken rubu, mají `dup: true` (rub = kopie líce, v UI bez poznámky).

## Postup: přidání nové mince

1. `pip install -r tools/requirements.txt`, systémově `pdfimages` (poppler-utils).
2. Skeny dej do projektové složky se skeny (podsložka země, pár souborů bez/se `z`).
3. `cd tools/coins && python conv.py <složka se skeny>` – převede vše do `work/raw/` a doplní `data/info.json`. (Albánie se přeskakuje, viz níže.)
4. `python measure.py` – změří jen nové klíče (střed, poloměr, okraj, odhad úhlu) do `data/rot.json` a `data/rad.json`.
5. Dohledej parametry (průměr, tloušťka, hmotnost, kov, roky ražby typu) v katalogu, nejlépe uCoin nebo Numista, a zapamatuj si URL stránky typu. Strany urči podle obrazu.
6. Přidej řádek `c(...)` do `catalog.py` (`id` = `<zem>-<hodnota>[-rok]`, `val`/`oth` klíče skenů, `shape`, `t=None` pokud katalog tloušťku nemá – pak se odhadne z hmotnosti a hustoty kovu v `RHO` v `build.py`), spusť `python catalog.py`.
7. `python build.py <id>` – vytvoří textury v `tex2/` a doplní záznam do `data/coins.json`.
8. `python dials.py <id>`, zkontroluj natočení obou stran, případně uprav `data/angles.json` a opakuj krok 7.
9. Do `viewer.js` doplň `PERIOD[id]` (roky ražby typu, en-dash, např. `"1948–1952"`) a `SRC[id]` (`[["uCoin","https://…"]]`, může být víc zdrojů).
10. Ověř v prohlížeči (seznam v panelu, líc po otevření, otočení, velikost vůči 20 Kč) a commitni `tex2/`, `data/coins.json`, `viewer.js`, `tools/coins/catalog.py` a `tools/coins/data/*.json`.

## Postup: přidání nového státu

1. Do `COUNTRIES` ve `viewer.js` přidej `{id, name, iso:[…]}`; volitelně `short` (krátký popisek na mapě) a `note` (dnešní název, zobrazí se v „Země původu“ v závorce). `id` musí odpovídat `country` u mincí (= název podsložky se skeny).
2. `iso` = ID prvku v `data/borders.json`. Pokud stát v mapě ještě nemá číselné ISO (prvky z historických vrstev mají ID `H###`, ruční doplňky `E##`), přidej jeho `Nazev_1950` do slovníku `M` v `tools/borders/build_borders.py` s číselným ISO (u historických celků ISO hlavního dnešního nástupce) a mapu přegeneruj:
   `cd tools/borders && npm i world-countries @highcharts/map-collection mapshaper && python build_borders.py <cesta>/hranice.gdb`.
   Celek složený z víc prvků (např. Britská východní Afrika = Keňa, Uganda, Tanganyika) má v `iso` víc kódů.
3. Pak přidej mince podle postupu výše.

## Známé nedořešené věci

- Doba ražby = roky ražby daného typu (podle uCoinu), ne skutečná doba oběhu; autor chtěl „dobu využívání“, ta zatím dohledaná není. Habeš: ražba s datem 1936 etiopského kalendáře (1944).
- Část odkazů „Zdroj dat“ vede jen na seznam v katalogu uCoin, ne na stránku typu: Belgické Kongo 2 franky 1947, Bolívie 20 centavos (oba kusy), Brazílie 10 centavos a 2 cruzeiros, Brit. vých. Afrika 1 šilink, Cejlon 2 centy 1957 a 25 centů (oba), Egypt 1 millieme a 5 milliemes (1917 a 1943), Ekvádor 1 sucre (oba), Finsko 1 penni 1973, Pákistán 1 pice a 2 anny 1955, Austrálie 2 a 10 centů, 1 a 2 dolary (Wikipedie + seznam). Argentina 5 centavos odkazuje na seznam v Numistě.
- Chybí sken rubu: Argentina 5 centavos, Egypt 5 milliemes 1917 (druhý kus). Složka Honduras je prázdná.
- Tloušťka je u 21 mincí odhadnutá z hmotnosti (`tEst`).
- Natočení, kde si nejsme jistí: Belgické Kongo 50 centimes (portrét krále Alberta beze změny), Pákistán 2 anny 1955 rub (zůstává asi 15° pootočený kvůli čtvercovému obrysu), Ekvádor 1 sucre 1928 (otočeno podle znaku, nápis UN SUCRE je pak nahoře).
- Albánie se zpracovávala dřív zvlášť: data jsou přímo v `COINS` ve `viewer.js`, textury v `tex/` se starým pojmenováním, původní skripty pro ni v repozitáři nejsou. Při úpravách ji lze převést na nový postup (`conv.py --include-albania`, záznamy do `catalog.py`, pak smazat z `COINS` a `tex/`).
- `PERIOD` a `SRC` jsou ve `viewer.js`, ne v `data/coins.json` – vhodné sjednotit (např. pole `period` a `links` v katalogu).
- Mapa: Evropa mimo doplněné celky (SSSR, Československo, Jugoslávie, NDR/NSR) má dnešní hranice; Sársko (1947–1956) a Západní Berlín nejsou vyznačené. Hranice NDR jsou odvozené z dnešních spolkových zemí.
- Mrtvý kód z dřívějších verzí: `ALIGN`, `circleOutline`, `lbls`, pole `km`/`align`/`note` se nezobrazují.
- Aplikace potřebuje internet (knihovny a písma z jsDelivr).
