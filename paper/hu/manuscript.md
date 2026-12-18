# Verifikálható szemantikai állapotátmenetek: állítások, bizalmi határok és rögzített forrás karakterizációja

**CIR-04 · Munkakézirat v0.13 · 2026-12-14**  
**Kutatási állítás:** CIR-04-C001 — proposed  
**Biztonsági hatás:** nincs megállapítva  
**Review-státusz:** draft; szakmai lektorálás még nem történt

## Absztrakt

A tanulmány azt vizsgálja, hogy explicit bizalmi feltételek mellett egy verifikátor képes-e a szándék, állapot, döntés, végrehajtás és megfigyelés közötti kötéseket a végrehajtótól függetlenül ellenőrizni. Elkülöníti az artifact integritását, a végrehajtási láncolatot, az aláíró hitelességét, a jogosultságot, a végrehajtás igazságát és a megfigyelés igazságát. Egy digest vagy aláírás a megadott feltételek mellett igazolhatja a vállalt értékek konzisztenciáját, de önmagában nem bizonyítja, hogy a megfigyelés pontos vagy a művelet jogosult volt.

A kézirat a CIC-Relay rögzített, 42c1b2b510028ccc1e286071ff584c0ae639fa75 revíziójának adatstruktúráit ismerteti, és három végrehajtható, korlátozott karakterizációs vizsgálatot közöl a szerializálásról és gyökérképzésről. A kontrollok (1) NUL-elválasztású ProofTrace tuple-kódolási azonosságot találtak függvényszinten; (2) a tesztelt függvény által előállított verifikációs gyökér nem függött a manifest verziómezőjétől; (3) üres karakterlánc és a szó szerinti ∅ marker ugyanazt a runtime-input gyökeret adta. A pozitív kontrollok szerint szokásos, commitolt mezőváltozások megváltoztatták a megfelelő hash-t vagy gyökeret. Ezek rögzített függvényen tett megfigyelések, nem bizonyított sérülékenységek: az elfogadott objektumok elérhetőségét, a downstream fogyasztói viselkedést és az elfogadhatatlan biztonsági hatást nem igazoltuk. A CIR-04-C001 továbbra is proposed; megerősítő biztonsági eredmény nincs.

## 1. Bevezetés és kutatási kérdés

A szoftvervégrehajtás evidenciája csak akkor hasznos, ha állításai és bizalmi feltételei egyértelműek. A hash-lánc észlelhetővé teheti a vállalt bájtok változását, az aláírás pedig egy állítást kulcshoz és bizalmi gyökérhez köthet. Egyik sem bizonyítja önmagában az állítás szemantikai igazságát, a megfigyelési forrás megbízhatóságát vagy a művelet engedélyezettségét.

A CIR-04 jelenleg három szerializációs/gyökérképző függvényt karakterizál a CIC ProofTrace és verifikációs manifest implementációjában. A teljes szándék–állapot–döntés–végrehajtás–megfigyelés lánc hosszú távú kutatási motiváció, nem a mostani empirikus eredmény hatóköre. A korlátozott kérdés:

> A rögzített CIC-Relay-revízión milyen egyenlőségeket és mezőkötési viselkedést mutatnak a kiválasztott függvények kontrollált bemenetek mellett, és mely bizalmi vagy kontraktusfeltételeket nem vizsgáltuk?

A kérdés szándékosan tágabb annál, hogy újraszámolható-e egy digest vagy ellenőrizhető-e egy aláírás. Érdemi válaszhoz meg kell adni, mely objektumkapcsolatokat ellenőrizzük, mely kulcsokban és gyökerekben bízunk, mit kap az offline verifikátor, és mi marad a bizonyítás határán kívül.

A jelenlegi munka feltáró jellegű: egy rögzített revízió forrásvizsgálatát három, függvényszintű szerializációs kontrollal egészíti ki. Teljes fenyegetési modellt, a verifikátor teljességét vagy biztonsági hatást nem értékel.

## 2. Kapcsolódó munkák

A jelenlegi összevetés legközelebbi előzménye az [in-toto](https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias), amely szoftverellátási láncok workflow-lépéseit és anyagait rögzíti és ellenőrzi. Az aláírt layout deklarálja az elvárt lépéseket és végrehajtókat; az aláírt link-metaadatok rögzítik a végrehajtott lépéseket; a verifikátor pedig a linkeket a layouthoz és a kulcskiosztáshoz méri. Érdemi összevetéshez mindkét verifikátort ugyanazon artifact-előzményen és bizalmi feltételek mellett kellene futtatni, majd a hiányzó lépés, hibás végrehajtó, módosított anyag és érvénytelen aláírás észlelését összehasonlítani.

A CIC manifestje és ProofTrace-je implementációspecifikus objektumok: a manifest hat kategória build-evidenciát köt le, a ProofTrace rendezett végrehajtási lépéseket láncol. Ez a szerkezeti különbség nem bizonyítja, hogy a CIC helyettesíti vagy javítja az in-toto-t. Ehhez összehasonlító protokoll és végrehajtott kontrollok kellenek.

A korábbi draft a proof-carrying authorization és attestation formátumokat is összehasonlítási irányként jelöli. A DSSE-hez hasonló aláírt állításburkoló aláírásreprezentációval foglalkozik; a jelen munka ezt nem értékelte a CIC-kel szemben. Az irodalomjegyzék és a fenyegetési modell összevetése előzetes, szisztematikus szakirodalmi áttekintés nem készült.

### Az elszámoltathatóság, az attestáció és a hitelesített számítás bevett területek

Az evidencialáncra vonatkozó állítást olyan rendszerekhez kell viszonyítani, amelyek már összekapcsolják a műveleteket, szereplőket és rekordokat. A PeerReview manipulációt kimutató, csomópontonkénti naplókat és referencia-monitorra vonatkozó bizalmi feltételeket használ az elosztott rendszerek eltéréseinek felismerésére; garanciái determinisztikus műveletektől és megbízható megfigyelési feltételektől függenek (Haeberlen, Kouznetsov és Druschel, SOSP 2007, [DOI 10.1145/1294261.1294279](https://doi.org/10.1145/1294261.1294279); [teljes tanulmány](https://www.cs.cmu.edu/~dga/papers/peerreview-sosp2007.pdf)). Az in-toto engedélyezett ellátásilánc-lépéseket ír le, és aláírt metaadatok, valamint artifactkapcsolatok ellenőrzését végzi (Torres-Arias és mtsai, USENIX Security 2019, [tanulmány](https://www.usenix.org/system/files/sec19-torres-arias.pdf)). Ezek erős ellenpéldák az elszámoltatható, aláírt evidencialánc általános újdonságára.

Az RFC 9334 RATS-architektúrája külön kezeli az Attester által szolgáltatott Evidence-t, a Verifier szabályzat szerinti értékelését és a Relying Party döntését az Attestation Result alapján; kifejezetten rögzíti a bizalmi horgonyokra, verifierre és szabályzatra vonatkozó feltételezéseket (2023, 3., 6–7. §, [RFC 9334](https://www.rfc-editor.org/rfc/rfc9334)). A verifikálható számítás és a hitelesített adatszerkezetek szintén a CIC előtti területek: a Pantry kriptográfiai bizonyításokkal ellenőrzi az állapottartó számításokat (Braun és mtsai, SOSP 2013, [DOI 10.1145/2517349.2522733](https://doi.org/10.1145/2517349.2522733)); a hitelesített adatszerkezetek formális munkái explicit módon rögzítik a kollíziómentességi feltevéseket (Lochbihler és Marić, FMBC 2020, [DOI 10.4230/OASIcs.FMBC.2020.6](https://doi.org/10.4230/OASIcs.FMBC.2020.6)).

A lehetséges hozzájárulás tehát nem az elszámoltathatóság, attestáció, Merkle-evidencia vagy verifikálható végrehajtás feltalálása. Hanem egy korlátozott infrastruktúra-átmeneti kötési modell, amely külön megnevezi a szándékra, állapotra, döntésre, végrehajtásra és megfigyelésre vonatkozó állításokat, és minden kapcsolathoz rögzíti a verifier- és bizalmi feltételeket. A visszanyert WP4 acceptance artifact csak a tesztelt integrációs viselkedést igazolja a szintetikus bizalmi beállítás és a rögzített revíziók mellett; külső végrehajtási igazságot vagy független bizalmi tartományt nem bizonyít.


### Gap-closure megállapítás: a hitelesített számítás biztonságosságára és helyességére már léteznek géppel ellenőrzött bizonyítások

A formális előzmény erősebb, mint a hash-láncok puszta karakterizációja. Gregersen, Agarwal és Tassarotti Rocq/Iris rendszerben géppel ellenőrzött bizonyítást adnak egy olyan könyvtár biztonságosságára és helyességére, amely hitelesített adatszerkezeteket generál; az optimalizált implementációkat és a kézzel írt, illetve generált kód biztonságos összekapcsolását is vizsgálják (CCS 2025, [DOI 10.1145/3719027.3744801](https://doi.org/10.1145/3719027.3744801); [teljes cikk](https://simongregersen.com/papers/2025-authentikit.pdf)). A verifier garanciája ütközésálló hash-függvényeket és a cikk formális szemantikáját feltételezi; hitelesített műveletek bizonyítékának érvényességéről szól, nem arról, hogy egy külső infrastruktúra-művelet ténylegesen megtörtént-e, vagy a megfigyelés igaz-e. A PeerReview, az in-toto és az RATS eredményeivel együtt ez kizárja az általános, manipulációt jelző műveleti naplók, hitelesített átmenetek vagy aláírt evidencialáncok újdonságát. A fennmaradó, védhető hozzájárulás annak rögzített forrású karakterizációja, hogy a CIC Relay bizonyítékai mely állításokat támasztják alá explicit bizalmi feltételek mellett, és melyeket — különösen a végrehajtás és megfigyelés igazságát — nem képesek igazolni. Erősebb összehasonlító vagy végpontok közötti állításhoz külön verifier és illesztett fenyegetési modell szükséges.

## 3. Módszer és vizsgálati terv

### 3.1 Állítások és bizalmi határok

Az elemzés külön verifikációs állításként kezeli:

1. **Tartalmi integritás:** a megadott bájtok újra előállítják a deklarált digesteket és Merkle-gyökereket.
2. **Végrehajtási láncolat:** a rendezett trace a deklarált forrás/workflow-kontextust a lépésnevekkel, modulokkal és bemeneti/kimeneti digesteikkel köti össze.
3. **Aláíró hitelessége:** az aláírás érvényes egy függetlenül megadott bizalmi gyökér és a kulcsokra vonatkozó feltételezések mellett.
4. **Jogosultság:** az irányadó policy és döntés engedélyezi a műveletet.
5. **A végrehajtás igazsága:** a megnevezett végrehajtó ténylegesen végrehajtotta a reprezentált műveletet és előállította a jelzett kimenetet.
6. **A megfigyelés igazsága:** a rögzített megfigyelés pontosan reprezentálja a külső állapotot.

Az első kettő újraszámítással és ellenőrzött bájt-/mezőmutációkkal karakterizálható. Az aláíró hitelessége bizalmi gyökértől és kulcskezelési feltételezésektől is függ. A jogosultság, a végrehajtás igazsága és a megfigyelés igazsága a hash-konzisztencián túlmutató evidenciát kíván. Ezért a vizsgálat nem sűríti ezeket egyetlen „verified” eredménybe.

Ebben a tanulmányban **független verifikátor** alatt olyan külön implementált ellenőrzési útvonalat értünk, amely nem hívja a végrehajtó szerializációs vagy hash-segédjeit, önállóan szerzi be a pontos objektumbájtokat és a bizalmi gyökér bemeneteit, és külön kontrollált folyamatban fut. Az adminisztratív függetlenség — külön kezelők, hitelesítési adatok és infrastruktúra — ennél erősebb, külön tulajdonság. A jelen CI-overlay-ek e definíció szerint nem független verifikátorok: a vizsgált függvényt hívják ugyanabban a rögzített forrásfában. Független verifikációs eredményt nem állítunk.

### 3.2 Kontrollonkénti fenyegetési és bizalmi feltevések

| Kontroll | A tesztben támadó által vezérelt bemenet | Ami e karakterizációban megbízható | Amit nem vizsgáltunk |
|---|---|---|---|
| ProofTrace tuple-aliás | A két függvényargumentum, beágyazott NUL-bájtokkal | A rögzített függvényforrás, tesztharness, SHA-256 implementáció | Konstruktor/séma elfogadása, hitelesített objektumútvonal, fogyasztói hatás |
| Manifest-verzió kihagyása | A `Version` mező, a többi manifestmező rögzítése mellett | A rögzített gyökérképző forrása és a harness | Downstream verzióvalidáció, elfogadott aláírt manifest, policy-újraértelmezés |
| Üres/null-marker aliás | A runtime input sztringje (`""` vagy szó szerinti `∅`) | A rögzített leaf/root függvények és a harness | Sémabeli elfogadás, fogyasztói függés a különbségtől, végponttól végpontig hatás |

A tesztek felteszik, hogy a rögzített program és a harness a jelentettek szerint fut, és az SHA-256 a specifikációja szerint működik; kompromittált futtatót vagy kulcsot nem modelleznek. Mindhárom esetben a teszt közvetlenül előállíthatja a kétértelmű bemenetet, de ez nem bizonyítja, hogy külső szereplő ilyen értéket küldhet be elfogadott éles objektumba.

### 3.3 Korlátozott karakterizációs módszer

Három kontroll futott a CIC-Relay pontos forráspinről készített ideiglenes checkoutján. A workflow ellenőrizte a checkout SHA-t, három tesztforrást másolt ebbe az ideiglenes checkoutba, majd a meglévő package-tesztekkel futtatta őket. A bemásolt tesztek CI-only, nem követett overlay-k voltak; a CentralInfraCore/CIC_Relay repositoryban sem fájl, sem commit nem változott.

Minden karakterizációhoz pozitív kontroll tartozott: egy közönséges, kétértelműségtől mentes, commitolt érték megváltoztatása módosította a releváns hash-t vagy gyökeret. A tesztek függvényszintű viselkedést vizsgálnak. Nem adtak objektumot éles szolgáltatásnak, nem érintettek külső célt, és nem igazolták, hogy egy magasabb szintű kontraktus minden tesztértéket elfogadna.

### 3.4 Értelmezési szabály

Az azonos szerializálást vagy gyökeret kizárólag implementációs megfigyelésként jelentjük. Biztonsági következményhez azt is igazolni kellene, hogy az értékeket az objektumkontraktus elfogadja, eljutnak egy fogyasztóhoz, és elfogadhatatlan döntést vagy kimenetet okoznak. Ha ezt az útvonalat nem teszteltük, az elérhetőség és a hatás ismeretlen marad.

## 4. Implementáció és forrásalap

A rögzített 42c1b2b510028ccc1e286071ff584c0ae639fa75 revíziónál a [proof_trace.go](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/core/cabinet/proof_trace.go) olyan ProofTrace-t definiál, amely workflow-azonosítót, opcionális forrásdigestet, rendezett lépésneveket és modulazonosítókat, input/output hash-eket, lánchash-t és injektált időbélyeget tartalmaz. A ComputeChainHashV1 verzió-/domain-prefixet és nyers NUL-elválasztókat használ a forrásdigesthez, workflow-azonosítóhoz és a rendezett lépéstuple-ökhöz (név, modul, inputHash, outputHash). Az időbélyeget a hívó adja meg, és nem része ennek a lánchash-nek. A forrás request/response digestet tartalmazó actuation rekordot is definiál, törzstartalom nélkül; a Rust oldali rekordhash külön anchor.

Ugyanezen revízió [verifikációs manifestje](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/pkg/merkle/manifest.go) hat, rendezett Merkle-részfába csoportosítja a forrást, buildkörnyezetet, bemeneteket, artifactot, validációt és auditot. A névvel ellátott levelek megtartják a mezőhatárokat; a végső gyökér a körkörös aláírási függőség elkerülése érdekében a fán kívül kap aláírást. Az implementáció meghatározza a hiányzó mezők null-marker kezelését és a WASM-artifactok kanonikus hash-elését.

E forrásfájlok az adott revízió adatstruktúráit és hashlogikáját támasztják alá. Nem bizonyítják egy forráshivatkozás hitelességét, a végrehajtó kompromittálatlanságát, a rögzített kimenet igazságát vagy a művelet jogosultságát. Az aláírás kulcsához és bizalmi láncához köti az állítást; az állítás szemantikai tartalmát nem teszi igazsá.

## 5. Eredmények és evidencia

### 5.1 ProofTrace tuple-szerializáció

A ComputeChainHashV1 mezőket nyers NUL-elválasztókkal fűz össze; a vizsgált függvény nem validálja a bemeneteket. A karakterizáció két különböző argumentumtuple-t használt: source="source", workflow="flow\0step"; illetve source="source\0flow", workflow="step". Azonos szerializált bájtokat és azonos SHA-256 lánchash-t eredményeztek:

de1b1a33f79a43e829f5f690c3b57fa560969900e0fe7c03ea5439851a4ba5c5.

A teszt a rögzített elrendezés alapján kiszámította mindkét preimage bájtjait, és ellenőrizte, hogy az éles függvény e bájtok SHA-256 értékét adja. Ez azonos szerializálást igazol, nem SHA-256 ütközést. A szokásos workflow-változás kontrollja módosította a hash-t.

A kontrollban szereplő source-digest szándékosan nem volt érvényes Git SHA. Nem vizsgáltuk, hogy ezek az értékek bejuthatnak-e elfogadott ProofTrace-be a tényleges konstruktorokon vagy verifikátoron át. Az elfogadott objektumok elérhetősége és az, hogy a tuple-azonosság biztonsági jelentőségű-e a kontraktus szerint, ismeretlen.

### 5.2 A manifest verzióhoz kötése

A VerificationManifest.Version mező létezik, de a vizsgált BuildVerificationRoot függvény nem olvassa. Azonos source_ref mellett az egyébként azonos Version 1 és Version 2 manifest ugyanazt a gyökeret eredményezte:

1bcf248aa1766073bfd629d31545423acf7928fdb61fa15541d649f2a565e83c.

A source_ref módosítása megváltoztatta a gyökeret. Nem vizsgáltuk, hogy downstream fogyasztó külön validálja vagy köti-e a verziót, illetve hogy a verzióváltozás okozhat-e elfogadhatatlan szemantikai újraértelmezést.

### 5.3 Üres érték és szó szerinti null-marker

A rögzített LeafHash az üres karakterláncot NullMarker értékkel helyettesíti; a szó szerinti marker ugyanazt a bájtkódolást kapja. Az üres és a szó szerinti ∅ runtime-input érték ezért azonos gyökeret adott:

0cf4262e814fb33eed2532e7a54d4e56e7fc7d61c4210507371c43f9a89402e6.

Egy közönséges digestérték-kontroll módosította a gyökeret. Nem adjudikáltuk, hogy az elfogadott manifestkontraktus külön jelentést tulajdonít-e az üres értéknek és a szó szerinti markernek, illetve hogy fogyasztó támaszkodik-e a megkülönböztetésükre.

### 5.4 Végrehajtási rekord

A rögzített forrású workflow a [49168934482 futásban](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49168934482), [151254949073 jobban](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49168934482/job/151254949073) ellenőrizte a pontos Relay checkoutot, és sikeresen futtatta a meglévő ./core/cabinet, ./cmd/relay és ./pkg/merkle package-teszteket, valamint a három karakterizációs tesztet és pozitív kontrolljaikat. Ugyanezek a kontrollok a [49169179991 futásban](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49169179991) is átmentek.

A végleges evidencia-HEAD teljesítette a [49169365405 célzott rögzített kontrollfutást](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49169365405) és a [49169365421 Research integrity futást](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49169365421). A [49171983311 kéziratfutás](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49171983311) a megelőző kéziratverzió történeti ellenőrzése, nem a jelenlegi szöveg CI-eredménye.

A tesztparancsok bevezetése utáni első workflow-próbálkozást a [49168819534 futás](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49168819534) megszakította, miközben a parancsválasztókat javították. Nem adott teszteredményt, tehát sem bukásnak, sem sikernek nem számít. Egy korábbi lokális próbálkozás Go hiánya miatt el sem indult; a tényleges végrehajtási evidenciát a rögzített CI-futások adják.

A [CIR-04-SERIALIZATION-CHARACTERIZATION-001 evidenciarekord](https://github.com/CentralInfraResearch/verifiable-state-transitions/blob/77d652fd5fca7213377074b07926a74b0b83afaa/experiments/evidence/CIR-04-SERIALIZATION-CHARACTERIZATION-001.md) tartalmazza a pontos eljárást, megfigyeléseket, hash-eket, kontrollokat és értelmezési korlátokat.

## Történeti evidencia integrálása

A 2026. december 5-i megőrzött WP4 acceptance-rekord a Relay `c823610fde198107c350ee094e94859bb29671c7`, az Engine `109d3e2b57b7b21bef3c5e29e2f2335e422b9860` és az Oracle-modul `a59e0fc473dbc8073dba64c5ba7caf9bf48d69c3` revízióját a `47512320321` futáshoz és az `15929551250` artifacthoz köti. Az archív kimenet mind a 17 kötelező csomagnál PASS eredményt rögzít; a négy teljes elfogadási csomag két sémacsaládot fed le két verdicttel (`CONFORMANT` és `DRIFT`), emellett grammatika-integritási, hiányzó-evidencia- és végrehajtásazonossági negatív kontrollok szerepelnek. A harness minden `o1verify` ellenőrzést külön subprocess-hívásban indít, de valamennyi hívás ugyanazt a verifier-implementációt és futási környezetet használja; a folyamatkülönállás nem jelent független verifikációt. A bemenetek és bizalmi horgonyok szintetikusak vagy stuboltak. A WP4 workflow az objektum-, receipt- és elembizonyíték-bemeneteket Python-referenciával állította elő, majd bájtszinten összevetette a kapcsolódó Forms-kimenettel; ez nem jelenti azt, hogy a bemenetek kizárólag a teljes Forms plusz Go útvonalon keletkeztek. Az `ACCEPTED` azt jelenti, hogy a csomag teljesítette a meghatározott teljességi és konzisztencia-ellenőrzéseket; nem azt, hogy a `DRIFT` állapot megfelel, vagy hogy a végrehajtás és megfigyelés igazságát függetlenül bizonyították. Az aláírások, trust bundle-ök, mappingek és szolgáltatói válaszok részben szintetikusak; az eredmény négy leképezett mezőre korlátozódik, élő OCI és külső reprodukció nélkül. A milestone YAML `signature: null` értéket tartalmaz: a tulajdonosnak tulajdonított elfogadási állítás nincs külön kriptográfiailag hitelesítve.

A tételenkénti eredet, hatókör, kapcsolat, forrásrevízió, deduplikációs család és korlát a [történeti evidencia-dossziéban](../../artifacts/CIR-04-E001-dossier.json) található. A dosszié evidenciaindex, nem helyettesíti a rögzített upstream forrásokat. Az ebben a körben nem ellenőrzött nyers upstream SHA-256 értékek UNKNOWN státuszban maradnak.

## 6. Diszkusszió

A három kontroll azt mutatja, hogy forrásszintű hash- vagy szerializációs szabályok olyan viselkedést rejthetnek, amely nem látszik, ha a review csak a hash vagy verziómező meglétét ellenőrzi. Nem mutatják azonban, hogy a viselkedés kihasználható vagy sérti a fogyasztói kontraktust. A különbség fontos: azonos függvényszintű gyökerek a vizsgált függvényről szóló megfigyelések; sérülékenységhez elfogadott útvonal és káros következmény szükséges.

Az eredmények azt is tisztázzák, miért kell a „verifikációt” felbontani. Egy verifikátor helyesen megállapíthatja a bájtintegritást és a végrehajtási lépések láncolatát, miközben nem tudja igazolni, hogy a végrehajtó igazat mondott, a megfigyelési forrás megbízható volt, vagy a művelet jogosult. Egy kizárólag integritást ellenőrző komponensnél az, hogy egy hamis, de konzisztensen hash-elt megfigyelés átmegy, önmagában nem feltétlenül az ellenőrzés hibája. A kontraktusnak kell megmondania, mely réteg felelős ezért a következtetésért.

Az in-toto-val vagy más attestation-megoldásokkal végzett jövőbeli összevetésnek azonos artifact-előzményt, explicit bizalmi feltételeket és függetlenül meghatározott mutációkészletet kell használnia. Minden verifikátor következtetéseit állításdimenziónként kell jelenteni, nem egyetlen pass/fail eredményként.

## 7. Korlátok

A munka egy CIC-Relay-revízió forrásvizsgálatára és három korlátozott, függvényszintű karakterizációra terjed ki. Nem hajtottunk végre támadást, nem értékeltünk éles szolgáltatást, és nem igazoltuk a kétértelmű bemenetek végponttól végpontig tartó elérhetőségét elfogadott objektumokban. Nem vizsgáltuk a downstream verziókötést, az üres érték és marker megkülönböztetésére támaszkodó fogyasztókat, a kulcskompromittálást, replay-védelmet, frissességet, hiányos trace-eket vagy a megfigyelési forrás igazságát.

A tesztek nem igazolják a verifikátor teljességét egy meg nem adott fenyegetési modellel szemben. A bizalmi feltételeket, kulcsőrzést, elfogadott objektumkontraktusokat és jogosultsági evidenciát teljesebb fenyegetési modellben és független ellenőrzési stratégiában kell rögzíteni. A kapcsolódó irodalom áttekintése előzetes és nem szisztematikus. Az in-toto-val vagy más attestation/verifikációs rendszerrel nem készült azonos artifacton és azonos fenyegetési feltételek mellett végzett összehasonlítás. A korábbi lokális teszt Go hiánya miatt nem futott; a sikeres végrehajtási evidenciát a rögzített GitHub Actions-futások adják.

A három szerializációs hipotézis hatásvizsgálati kérdésként nyitva marad. Sérülékenységet, biztonsági hatást vagy biztonsági garanciát nem igazoltunk; a CIR-04-C001 státusza proposed. Megerősítő eredmény nincs.

## 8. Következtetés

A rögzített CIC-Relay-revízió hat kategóriájú Merkle verifikációs manifestet és külön láncolt ProofTrace-t tartalmaz. Három végrehajtható kontroll karakterizálta a NUL-elválasztású tuple-kódolást, a manifestverzió kihagyását a tesztelt gyökérfüggvényből, valamint az üres karakterlánc és a szó szerinti null-marker összemosását. A pozitív kontrollok megerősítették, hogy a közönséges commitolt mezőváltozások módosították a digestet vagy gyökeret.

E megfigyelések hasznos alapot adnak a következő, kontraktszintű tesztekhez, de nem igazolják az elfogadott objektumok elérhetőségét vagy a biztonsági hatást. A védhető következtetés korlátozott: a vizsgált függvények a megadott bemeneteken a jelentett szerializációs viselkedést mutatják. A tágabb kérdés — hogy ezek a viselkedések elfogadott kontraktusok és explicit bizalmi feltételek mellett befolyásolják-e a verifikátor döntését — nyitott.

## Reprodukálhatóság

Az integrált WP4 acceptance a Relay `c823610fde198107c350ee094e94859bb29671c7`, az Engine `109d3e2b57b7b21bef3c5e29e2f2335e422b9860`, az Oracle-modul `a59e0fc473dbc8073dba64c5ba7caf9bf48d69c3`, a `47512320321` futás és az `15929551250` artifact alapján van rögzítve. A visszanyert, 8 664 010 bájtos ZIP 607 bejegyzést tartalmaz; a belső `SHA256SUMS` által felsorolt mind a 606 fájl digestjét újraszámoltuk a ZIP-ből, és egyeztek. A külső nyers ZIP SHA-256 értékét is újraszámoltuk, és egyezett a szolgáltató által közölt `8421b9febc8bc83002ce4707b1c4225a4d09b0bf31b9d32cbc4f51397bf1ec0a` értékkel. Ezek az ellenőrzések a visszanyert bájtok integritását támasztják alá, nem a futás igazságát vagy független aláírást. A külön függvényszintű szerializációs kontrollok Relay-revíziója `42c1b2b510028ccc1e286071ff584c0ae639fa75`; ez nem a WP4 forrásrevíziója. A milestone `signature: null`, ezért a tulajdonosnak tulajdonított állítás nincs függetlenül hitelesítve.

A verifikátor külön offline folyamatként futott és a rendelkezésére bocsátott evidenciát ellenőrizte; nem futtatta újra függetlenül az evaluatort, és nem külön adminisztratív bizalmi tartományban működött. A tesztprovider determinisztikus stub volt, nem élő felhőszolgáltatás. Az acceptance kontrollok csak a rögzített integrációt és verifikátor-viselkedést támasztják alá a megadott kulcsok, szerződések és bemenetek mellett. Nem bizonyítják a végrehajtás vagy megfigyelés igazságát, a jogosultságot, a kulcskompromittálással szembeni ellenállást vagy a verifikátor általános teljességét.

## Kiegészítő artifactok

A visszanyert ZIP és a gépi [archívummanifest](../supplementary/CIR-04-WP4-acceptance-archive-manifest.json) tartalmazza a futás- és artifactazonosítókat, a három forráspint, a külső ZIP-digestet, a 607 bejegyzést és a 606/606 belső SHA-256 ellenőrzést. A bináris archívum nincs ebben a repositoryban, és nem állítunk külső, változtathatatlan letétet. Az archívum ellenőrzésekor nem futtattunk binárist.

## Hivatkozások

1. CIC-Relay, proof_trace.go, rögzített commit: 42c1b2b510028ccc1e286071ff584c0ae639fa75 — https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/core/cabinet/proof_trace.go
2. CIC-Relay, manifest.go, rögzített commit: 42c1b2b510028ccc1e286071ff584c0ae639fa75 — https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/pkg/merkle/manifest.go
3. Torres-Arias és mtsai. “in-toto: Providing farm-to-table guarantees for bits and bytes.” USENIX Security 2019 — https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias
4. in-toto specifikáció (rögzített verzió) — https://github.com/in-toto/specification/blob/v1.0/in-toto-spec.md
5. CIR-04-SERIALIZATION-CHARACTERIZATION-001, forrás-revízióhoz kötött evidencia a 77d652fd5fca7213377074b07926a74b0b83afaa evidencia-HEAD-en — https://github.com/CentralInfraResearch/verifiable-state-transitions/blob/77d652fd5fca7213377074b07926a74b0b83afaa/experiments/evidence/CIR-04-SERIALIZATION-CHARACTERIZATION-001.md
6. WP4 baseline README, a rögzített cic-factory `4c0f4763c92ec74353e8eaa75cf6883f7b2b6946` commiton — https://github.com/CentralInfraCore/cic-factory/blob/4c0f4763c92ec74353e8eaa75cf6883f7b2b6946/docs/poc-baseline-2026-12-05/README.md
7. WP4 futási provenance és CI artifact-index, ugyanazon rögzített baseline commiton — https://github.com/CentralInfraCore/cic-factory/tree/4c0f4763c92ec74353e8eaa75cf6883f7b2b6946/docs/poc-baseline-2026-12-05/evidence
8. Aláíratlan milestone-rekord (`signature: null`), ugyanazon rögzített commiton — https://github.com/CentralInfraCore/cic-factory/blob/4c0f4763c92ec74353e8eaa75cf6883f7b2b6946/docs/milestones/2026-12-05-full-acceptance.yaml

### További feldolgozott szakirodalom

- Torres-Arias, S., et al. (2019). in-toto: Providing farm-to-table guarantees for bits and bytes. *Proceedings of USENIX Security 2019*. https://www.usenix.org/system/files/sec19-torres-arias.pdf.

### További feldolgozott szakirodalom

- Haeberlen, A., Kouznetsov, P., & Druschel, P. (2007). PeerReview: Practical Accountability for Distributed Systems. *Proceedings of SOSP 2007*, 175–188. https://doi.org/10.1145/1294261.1294279.
- IETF RATS Working Group. (2023). Remote ATtestation procedureS (RATS) Architecture. RFC 9334. https://doi.org/10.17487/RFC9334.
- Braun, B., et al. (2013). Verifying computations with state. *Proceedings of SOSP 2013*, 341–357. https://doi.org/10.1145/2517349.2522733.
- Lochbihler, A., & Marić, F. (2020). Authenticated Data Structures as Functors in Isabelle/HOL. *FMBC 2020*, Article 6. https://doi.org/10.4230/OASIcs.FMBC.2020.6.
- Gregersen, S. O., Agarwal, C., & Tassarotti, J. (2025). Logical Relations for Formally Verified Authenticated Data Structures. *Proceedings of ACM CCS 2025*. https://doi.org/10.1145/3719027.3744801.

