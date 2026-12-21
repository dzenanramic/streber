# Ocjena pitanja — lokalna baza (Streber), drugi prolaz (v2)

Izvor: `ocjena-pitanja-lokalna-baza.md` (prva ocjena, v1) + lokalna PostgreSQL baza `streber-db-1` (samo čitanje radi provjere brojeva; baza nije mijenjana). Ovo je stroža ponovna ocjena istog skupa kartica — v1 se ne prepisuje, nego se svaki blok ponovo prosuđuje strožim kriterijem.

**Zašto drugi prolaz:** v1 je uglavnom hvatala grube greške (pogrešan odgovor, trivija, duplikat, dvodijelnost), a njene „ispravljene alternative" često su i dalje definicijske, dvodijelne ili odaju odgovor u samom pitanju. v2 zato ocjenjuje i kartice označene OKEJ u v1 i same alternative iz v1.

---

## 1. Brojevi i pokrivenost (provjereno u bazi)

- Baza: **286 kartica** (280 patologija + 6 farmakologija), ID raspon 2–292. (SELECT nad `flashcards`; bez ikakve izmjene baze.)
- ID-jevi **8, 250, 268, 277, 278, 287** nedostaju u rasponu; od toga **250 postoji u bazi**, ali je izostavljen iz v1 dokumenta (između #249 i #251 stoji samo zalutali naslov „batch 05"), a ostalih pet (8, 268, 277, 278, 287) u bazi ne postoji. Zato v1 zaglavlje navodi 286 kartica i 171 OKEJ / 115 NIJE OKEJ, dok se u samom fajlu nabraja 285 blokova (170 OKEJ / 115 NIJE OKEJ) — razlika je upravo #250, koja je u zbir očito uračunata, ali blok nije upisan. v2 je ocjenjuje u nastavku (UNAPRIJEDI OKEJ).
- Naslovi „batch" u v1 fajlu nepouzdani su kao ključ (batch_00, pa batch_02 od #95, batch_04 od #202, zalutali batch_05 kod #250): jedini stabilan ključ je ID kartice, i v2 ga dosljedno koristi.
- Pokrivenost v2: **286/286 kartica**, svaka s tačno jednom dispozicijom (odjeljak 4).

| v2 oznaka | broj | značenje |
|---|---:|---|
| ZADRŽI | 34 | Prolazi i stroži kriterij; kartica se ne mijenja (kod onih iz NIJE OKEJ to znači: v1 alternativa postaje kartica). |
| UNAPRIJEDI OKEJ | 152 | v1 OKEJ, ali po strožem kriteriju list/definicija/eponim/negacija — novo pitanje sidreno za nalaz, mehanizam ili diskriminaciju. |
| ISPRAVI ALTERNATIVU | 84 | v1 NIJE OKEJ i njena alternativa i dalje pada (dvodijelna, odaje odgovor, gubi gradivo ili preduga) — nova kartica od nule, uz cijepanje kad gradivo to traži. |
| SPOJI/OBRIŠI | 16 | Duplikat druge kartice; sadržaj je prenesen u zadržanu. |

Ukupno: 286. Unakrsni presjek v1 × v2:

| v1 \ v2 | ZADRŽI | UNAPRIJEDI | ISPRAVI ALTERNATIVU | SPOJI/OBRIŠI |
|---|---:|---:|---:|---:|
| OKEJ | 11 | 151 | 0 | 8 |
| NIJE OKEJ | 23 | 0 | 84 | 8 |
| — (izostavljena u v1) | 0 | 1 | 0 | 0 |

Najvažnija poruka brojeva: od v1 OKEJ kartica tek ih manji dio prolazi stroži kriterij nepromijenjen — većina je u v1 ocijenjena preblago jer su liste, definicije i eponimi prolazili kao „testira znanje". Po v2 kriteriju znanje se mora primijeniti na nalaz, uzrok ili razlikovanje od sličnog entiteta.

---

## 2. Kako v2 ocjenjuje (kriteriji)

**Namjera profesora (pretpostavka v1, zadržana):** jedno jasno pitanje studentu na ispitu — jedna tema, tačan postojeći odgovor, bez trivije, bez pretrpanih višedijelnih pitanja, bez duplikata, bez zbunjujuće negacije.

**v2 dodatno traži primjenu, ne reprodukciju.** Kartica prolazi samo ako ispunjava sve:

1. **Jedna tema, jedan diskriminator.** Jedno pitanje = jedna odluka: nalaz → dijagnoza, uzrok → posljedica, ili entitet A naspram entiteta B. Dva podpitanja („koji i zašto", „šta i kakav je tok") cijepaju se u zasebne kartice, a ne spajaju veznikom „i".
2. **Primjena, ne nabrajanje.** Čiste liste („navedi…", „koji su…"), golih definicija, eponima bez upotrebe i nabrajanja komplikacija/laboratorija treba sidriti za konkretan nalaz (mikroskop, snimak, krvna slika), mehanizam (zašto) ili diskriminaciju (naspram čega se razlikuje).
3. **Odgovor nije ispisan u pitanju.** Stem ne smije davati dijagnozu, gen, enzim, kriterij ili laboratorijsku vrijednost koja sama nosi odgovor (klasične greške v1 alternativi: dijabetičar imenovan u stem-u, PTHrP u nalazu, TNF ispisan u pitanju). Nalaz koji se *tumači* dozvoljen je; nalaz koji je *sam odgovor* nije.
4. **Bez negativnog oblika.** „Koji tumor NE nastaje…?" zamjenjuje se pozitivnom diskriminacijom (ekstraaksijalno uz duru naspram intraaksijalno).
5. **Gradivo se ne gubi tiho.** Kad v1 alternativa odbaci dio originalne teme (npr. Pancoast tumor kod #19, psorijazu kod #178), izgubljeni dio postaje zasebna kartica s oznakom pod-teme (npr. #19b), a ne nestaje.
6. **Dužina.** Pitanje v2 ciljano ≤35 riječi (kraće je bolje); odgovor počinje podebljanim ključnim pojmom, pa objašnjenjem od jedne-dvije rečenice.
7. **Činjenica se ne izmišlja.** Spore tačke označene su **PROVJERI ČINJENICU** i skupljene u registar (odjeljak 7) — uvozne kartice s tom oznakom valja provjeriti u udžbeniku prije upotrebe.

Oznake v2:

- **ZADRŽI** — prolazi stroži kriterij. Kod kartica koje su u v1 bile NIJE OKEJ to znači da v1 alternativa već zadovoljava v2 (njen tekst postaje kartica; popis u odjeljku 5.3).
- **UNAPRIJEDI OKEJ** — v1 OKEJ, ali čista reprodukcija; u odjeljku 5 je novo, sidreno pitanje.
- **ISPRAVI ALTERNATIVU** — v1 alternativa pada stroži kriterij; nova kartica je u odjeljku 5.
- **SPOJI/OBRIŠI** — duplikat; zadržana kartica i mapa spajanja u odjeljku 6.

> Segmentne radne verzije drugog prolaza sačuvane su u `ocjena-v2-dio1.md` … `ocjena-v2-dio6.md`; ovaj dokument je njihova integrisana i usklađena cjelina (uključujući lead spajanja kroz segmente, odjeljak 6).

---

## 3. Glavni obrasci iz drugog prolaza

### 3.1 Liste, definicije i eponimi prolazili su kao OKEJ

Najčešći nalaz v2: v1 OKEJ kartica koja traži nabrajanje („koje karakteristike ima…", "navedi komponente…"), golu definiciju termina ili eponim bez primjene („Koji sistem…?“, „Šta predstavlja znamenoviti znak…?“ i sl.). Takva pitanja provjeravaju pamćenje liste, a ne razumijevanje — zato se sidre za nalaz. Tipski primjeri: hipersegmentirani neutrofili (#41), „onion-skin" nalaz (#198/#267), osteoblastične metastaze prostate (#261), papilarni naspram zaravnljenog urotelnog karcinoma (#212). Napomena: kratko uzročno pitanje s jednim mehanizmom (npr. vWF u adheziji trombocita, #27; hipertrofija miokarda kod dugotrajne hipertenzije, #37) v2 ostavlja kao ZADRŽI — reprodukcija s jednim uzročnim korakom nije isto što i lista.

### 3.2 v1 alternative često odaju odgovor u stem-u

Najkarakterističnija greška „ispravljenih" alternativa iz v1: pitanje samo ispisuje ključni pojam — dijabetičar kao uzrok kod #22, PTHrP u nalazu kod #82, TNF u pitanju kod #76, kriterij u stem-u kod #75, nizak B12 kod #273, imenovanje bolesti kod #274, „širi likvorom" kod #285. Takva pitanja se rješavaju prepisivanjem stem-a, a ne znanjem. v2 takve stem-ove prepisuje tako da ostanu samo nalaz koji se tumači, bez ispisanog zaključka.

### 3.3 Dvodijelnost „šta i zašto"

Alternative oblika „koji tumor + zašto je opasan?", „šta raste + šta govori o hroničnosti?", „šta i kakav je tok?" formalno su jedno pitanje, ali se ocjenjuju kao dva. v2 ih cijepa: jedan diskriminator po kartici (npr. #9 samo hroničnost hemosiderinskih makrofaga; #18, #19 i #52 razdvojeni u po tri odnosno dvije pod-kartice).

### 3.4 Tiho gubljenje gradiva u alternativama

Više v1 alternativa „popravilo" je pitanje tako što je odbacilo dio originalne teme: Pancoast i bronhioalveolarni karcinom kod #19, uremijski perikarditis i metastaze kod #18, psorijazu kod #178, H. pylori i lokalizaciju kod #67, pleomorfni adenom kod #52, mezoteliom kod #279. v2 izgubljene dijelove eksplicitno vraća kao pod-kartice (oznake a/b/c), pa se ništa ne gubi bez odluke. Ukupno v2 čist set sadrži pod-kartice nastale cijepanjem — vidi brojanje kod odjeljka 5.

### 3.5 Duplikati veći nego što v1 bilježi

v1 duplikate bilježi tek djelimično (npr. #168/#204, #90/#88). Drugi prolaz, uključujući unakrsnu integraciju segmenata, pronalazi 16 spajanja (odjeljak 6), među njima parove za koje segmenti nisu mogli znati jedni za druge: bifazični tumori (#100/#227/#279), Ewingov sarkom (#136/#247), Gleason (#140/#188), hiperplastična arterioskleroza (#198/#267), hronični pijelonefritis (#183/#213), disekcija aorte (#153/#253) i Krukenberg (#67 pod-kartica vs #254).

### 3.6 Negacije i „izuzetak" pitanja

Pitanja oblika „koji tumor NE nastaje u mozgu", „koja promjena se NE javlja…" testiraju prepoznavanje jednog izuzetka među nabrojanim. v2 ih pretvara u pozitivnu diskriminaciju (npr. #250: meningiom ekstraaksijalno uz duru naspram glioma u parenhimu).

### 3.7 Demografija i epidemiologija kao slaba alternativa

Alternative tipa „koja dobna/spolna grupa je najčešća" (#212, #234) slabije su od mehanizma ili histološkog diskriminatora pa su zamijenjene (gradus kod #212; homogen tumor bez AFP-a kod #234). Izuzetak: dob je legitiman diskriminator kad je vezana za nalaz (trogodišnjak s abdominalnom masom kod Wilmsova tumora, #52; prepubertetski naspram postpubertetskog teratoma testisa, #231 vs #292 — komplementaran par, obje kartice se zadržavaju).

### 3.8 Računske kartice #6/#7 nisu usklađene

#6 (penicilin, 2 godine, 12 kg) u v1 ima dva različita odgovora u istom odgovoru (formula za uzrast ≈228.571 IJ naspram Clarkove ≈274.286 IJ) bez kriterija kad se koja koristi — zato je NIJE OKEJ. #7 (paracetamol) je isti tip zadatka, s jednom formulom, i v2 ga zadržava (ZADRŽI). Rješenje iz v2: #6 se cijepa na formulu za uzrast i Clarkovu formulu kao zasebne kartice, čime se uklanja dvosmislenost; #7 ostaje samostalna računska vježba. (Napomena za nastavnika: Youngova formula za uzrast danas se rijetko koristi u kliničkoj praksi — ako se zadržava, neka bude kao vježba, ne kao preporuka.)

### 3.9 Farmakologija: uzor #3 djelimično prolazi, recept-format ne

Svih 6 farmakoloških kartica (#2–#7) u v1 su NIJE OKEJ osim #7 (vidi 3.8). Uzor iz v1 — zašto se lidokainu dodaje adrenalin (#3) — po v2 kriteriju prolazi samo djelimično: pitanje „koji tip injekcije" ne slijedi iz adrenalina, pa se sužava na mehanizam (vazokonstrikcija → duže djelovanje, manje krvarenja). Ostale farmakološke kartice pate od istog problema kao patološke liste: memorisanje receptnog obrasca za jedan preparat (#2, #4, #5) umjesto principa (originalno pakovanje se ne dijeli; oficinalni naspram gotovog rastvora). Sekcijske ocjene po segmentu 1 (#2–#52) daju nove, principijelne verzije.

---

## 4. Dispozicija po kartici (svih 286)

Kolone: ID · oblast · v1 ocjena · v2 oznaka · zašto (v2). Za #250 v1 ocjena ne postoji jer blok nije upisan u v1 fajlu (vidi odjeljak 1).

| ID | Oblast | v1 | v2 | Zašto (v2) |
|---:|---|---|---|---|
| #2 | farmakologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je dvodijelna (kako označiti + zašto) i u stem-u daje „originalnom pakovanju od 5 ampula", pa gotovo izriče traženi subscriptio. Ispravljena verzija ostavlja jedan diskriminator: zatvoreno fabričko pakovanje naspram dijeljenja na ampule. |
| #3 | farmakologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa spaja dva pitanja — zašto se dodaje adrenalin i koji tip injekcije se koristi — a infiltracioni pristup moguć je i bez adrenalina, pa se veza muti. Razlog vazokonstrikcije je jedan diskriminator; tip injekcije, ako se želi, ide u zasebnu karticu. |
| #4 | farmakologija | NIJE OKEJ | ZADRŽI | Alternativa jednim poredećim pitanjem testira razlikovanje oficinalnog od gotovog rastvora, što je jedan diskriminator (Da ad vitrum sterilisetur naspram originalne boce), bez nabrajanja cijelog recepta; pojašnjenje pojma u zagradi ne odaje subscriptio. |
| #5 | farmakologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa hintom „pazeći koji lijek tačno pišete" odaje zamku glukoza/fruktoza, a stem riječima „iz originalnog pakovanja" odaje Da lagenam originalem; traži i cijeli recept napamet. Ispravljena verzija uklanja hintove i traži kratki recept kao jednu vještinu. |
| #6 | farmakologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa ispravno sužava na formulu za uzrast, ali tiho izbacuje Clarkovu formulu iz originalnog odgovora, pa gradivo treba razdvojiti u dvije kartice. PROVJERI ČINJENICU: u udžbeniku provjeriti varijantu Clarkove formule (kg/70 ≈ 274.286 IJ naspram lb/150), jer izračuni nisu identični. |
| #7 | farmakologija | OKEJ | ZADRŽI | Računska primjena formule za uzrast sa zadanim brojevima ima jedan tačan izlaz i testira postupak, ne definiciju; dužina i diskriminator su u granicama. |
| #9 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa postavlja dva pitanja (zašto nastaju + šta govori o hroničnosti), pa se ocjenjivanje lomi. Jedan diskriminator je vremenska veza: hemosiderin u makrofagima nastaje tek nakon dužeg izlijevanja eritrocita u zastoju. |
| #10 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je dvodijelna (dijagnoza + zašto nije papilom ni fibrom), preduga i tiho odbacuje adenokarcinom, sarkom uopće i definicije papiloma/fibroma iz originala. Potrebno razdvajanje: leiomiosarkom kao nalazna kartica, ostali pojmovi kao zasebne kartice s jednim diskriminatorom svaka (papilom već pokriva #29, ne duplicirati). |
| #11 | patologija | OKEJ | ZADRŽI | Stem već sidri činjenicu u anafilaktički šok, a traži jedan mehanistički učinak (periferna vazodilatacija) koji objašnjava pad pritiska; nije lista ni definicija zasebnog termina. |
| #12 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original traži nabrajanje uloga dva medijatora (histamin + serotonin × efekti) bez nalaza za razlikovanje; histamin izdvaja jedna vinjeta uboda insekta, a serotonin — ako ga udžbenik insistira — razdvojiti u zasebnu karticu. PROVJERI ČINJENICU: ulogu serotonina u humanoj anafilaksiji provjeriti u udžbeniku — histamin je glavni medijator vazodilatacije i propustljivosti kod čovjeka. |
| #13 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa i dalje traži listu tipova + po primjer (višedijelno), a tiho odbacuje HPV-bradavice, regeneraciju jetre kao ne-patološku i srčanu hipertrofiju kod pritiska iz originala. Razdvojiti u četiri kartice s jednim primjerom/diskriminatorom svaka. |
| #14 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je dvodijelna (šta se mijenja + zašto rana jača) i ponavlja odgovor u formi dvaju pitanja. Ispravljena verzija traži samo dominantan proces u završnoj fazi. |
| #15 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je čista lista mehanizama povećane propustljivosti („šta sve dovodi..."). Sidrenje na nalaz akutne upale bez oštećenja endotela izdvaja kontraktilni mehanizam; preostale mehanizme (leukocitno oštećenje, trauma/opekotina) razdvojiti u zasebne kartice da se gradivo ne izgubi. |
| #16 | patologija | OKEJ | UNAPRIJEDI OKEJ | Pitanje traži listu efekata dvaju zračenja u jednom odgovoru, bez nalaza koji ih razlikuje. Razdvojiti UV i jonizujuće zračenje u dvije kartice, svaka s vlastitom DNK-lezijom kao diskriminatorom. |
| #17 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je definiciona lista dvaju prognostičkih faktora („kod kakvih tumora... loša prognoza") bez bolesnika. Vinjeta s očitim faktorima traži primjenu tog pravila na prognozu. |
| #18 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je dvodijelna (koji tumor + zašto opasan) i tiho odbacuje dvije ostale teme originala (uremijski perikarditis i metastatske tumore srca kao najčešće), pa gradivo ide u tri zasebne kartice. PROVJERI ČINJENICU: uremija je uzrok uremijskog perikarditisa, ne „najčešći poremećaj perikarda" općenito — formulaciju uskladiti s udžbenikom. |
| #19 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je dvodijelna (koja antitijela + zašto pluća i bubreg) i odbacuje Pancoast tumor i bronhioalveolarni karcinom iz originala, pa gradivo ide u tri zasebne kartice. PROVJERI ČINJENICU: termin „bronhioalveolarni karcinom" savremeni udžbenici često zamjenjuju lepidnim adenokarcinomom/in situ odrednicom — provjeriti nazivlje. |
| #20 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je čista eponimska asocijacija (sindrom → „akutna") bez kliničkog nalaza. Vinjeta fulminantne meningokokne sepse s hemoragijskim nadbubrežnim žlijezdama sidri tip insuficijencije za nalaz. |
| #21 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je superlativna činjenična asocijacija bez diskriminatora; Whippleova trijada sidri insulinom za nalaz hipoglikemije natašte. PROVJERI ČINJENICU: „najčešći" precizirati kao najčešći funkcionalni tumor endokrinog pankreasa prema udžbeniku. |
| #22 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa u stem-u izriče da je bolesnik dugogodišnji dijabetičar, pa pitanje „zašto je eferentna karakteristična za dijabetes" postaje kružno i odaje diskriminator. Ispravljena verzija iz patološkog nalaza (obje arteriole + KW nodulusi) jednim pitanjem traži razlikovanje od hipertenzivne nefroskleroze. |
| #23 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa traži dva odgovora (poremećaj migracije + posljedica za korteks) i u odgovoru ne imenuje dijagnozu jasno. Jedno pitanje imenuje poremećaj iz nalaza glatkog mozga. |
| #24 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original traži histološku listu napamet („koje promjene karakterišu..."). Nalaz s Munroovim mikroapscesima i gubitkom granuloznog sloja pretvara listu u dijagnostički diskriminator. |
| #25 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original traži makro- i mikroskopsku listu u jednom odgovoru bez kliničkog sidra. Vinjeta s tremorom i nalazom bljeđe supstancije nigre spaja karakteristike u jedan dijagnostički diskriminator. |
| #26 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je čista histološka lista („koje su karakteristike glioblastoma"). Nalaz pseudopalisada oko nekroze i mikrovaskularne proliferacije pretvara listu u dijagnozu visokog gradusa. |
| #27 | patologija | OKEJ | ZADRŽI | Pitanje testira jedan mehanistički posrednik (vWF) u adheziji trombocita na matriks — to je uzročno-posljedični diskriminator, ne nabrajanje ni definicija praznog termina. |
| #28 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original traži listu sistemskih obilježja bez sidra, a navod keratokonjuktivitisa nije specifičan za SLE. PROVJERI ČINJENICU: keratokonjuktivitis/sicca provjeriti — češće pripada pridruženom Sjögrenovom sindromu nego SLE-u samom. |
| #29 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa pitanjem „zašto je benigna, a ne maligna" daje klasifikaciju unaprijed i nikad ne traži dijagnozu papiloma. Ispravljena verzija traži dijagnozu iz HPV nalaza; preklapanje s #10 rješava se tako da ova kartica bude papilomska kartica iz tog seta, bez dupliciranja (v. Sumnje na duplikate). |
| #30 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original traži listu „osobina apoptoze" napamet. Kontrast s nekrozom (oticanje + upala) iz istog nalaza čini obilježja diskriminatorom jednog procesa. |
| #31 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je čista definicija termina („šta su epiteloidne ćelije") bez tkivnog konteksta. Nalaz granuloma veže termin za podrijetlo ćelija koje liče na epitel. |
| #32 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa postavlja dva „zašto" pitanja (zašto nastaje + zašto je važna), pa se točka dijeli. Jedno pitanje imenuje proces iz Barrettova nalaza, a klinički značaj ostaje u jednoj rečenici odgovora. |
| #33 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je dvodijelna (koji medijatori + po čemu se razlikuje od pothranjenosti) i u odgovoru traži listu citokina. Jedan diskriminator je gubitak mase unatoč ishrani, što izdvaja kaheksiju. |
| #34 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa u stem-u bukvalno navodi mehanizme („skraćivanje telomera i nakupljanje inhibitora poput p16") i time odaje odgovor. Ispravljena verzija pita samo inhibitor koji zaustavlja ćeliju u G1; telomerno skraćivanje je gradivo #43/zasebne kartice o senescenciji. |
| #35 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa spaja uzročnika i tok bolesti u jedno pitanje („koji je uzročnik i kakav je tok"). Tok ostaje u odgovoru, a diskriminator pitanja je samo Bartonella izloženost mački + zvjezdasti mikroapscesi. |
| #36 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je dvodijelna („šta su lezije i zašto nastaju"). Jedno pitanje imenuje lezije iz nalaza holesterolom opterećenih makrofaga kod porodične hiperholesterolemije. |
| #37 | patologija | OKEJ | ZADRŽI | Stem daje uzrok (godinama netretirana hipertenzija) i traži jednu posljedicu na miokard (hipertrofija) — kardiomiociti rastu, ne dijele se; to je uzročno-posljedični diskriminator, ne lista. |
| #38 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa vremenski brka „2 dana prije menstruacije ima krvarenje" (krvarenje već jeste početak menstruacije) i u odgovoru gomila tri događaja bez jasnog okidača. Ispravljena verzija sidri okidač na pad progesterona na kraju ciklusa. |
| #39 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original traži definicionu karakterizaciju („šta karakteriše fibrinoidnu nekrozu") bez tkivnog nalaza. Nalaz nekrotičnog zida s fibrinom i imunskim kompleksima pretvara definiciju u prepoznavanje tipa nekroze. |
| #40 | patologija | NIJE OKEJ | SPOJI/OBRIŠI | Sadržajno je duplikat #9: traži iste „ćelije srčane mane" i istu vinjetu mitralne stenoze, a alternativni nalaz (pluća zahvaćena, jetra normalna) isti je diskriminator insuficijencije lijeve polovine srca. Spaja se u #9, čiji odgovor zadržava suprotnost prema zastojnoj hepatomegaliji desne strane (ispravak originalne greške), bez zasebne kartice. |
| #41 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original pitanjem „koje karakteristike" traži listu, a odgovor zapravo brani jednu činjenicu (najraniji periferni znak). Krvna slika s hipersegmentiranim neutrofilima sidri tu činjenicu za laboratorijski nalaz. |
| #42 | patologija | OKEJ | ZADRŽI | Zadatak je razvrstavanje, ne nabrajanje definicija: diskriminator je funkcionalni tip gena (stimulativni HER2/PDGF naspram supresorskog Rb), a lista u stem-u su upravo distraktori koji se moraju razlikovati. PROVJERI ČINJENICU: TGF-β je kontekstno zavisan (supresor rano, promoter kasnije) — u osnovnoj shemi nije onkogen, provjeriti udžbenik. |
| #43 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je čista superlativna činjenična asocijacija (puna telomeraza → germinativne ćelije) bez mehanizma održavanja dužine. Kontrast somatskih ćelija koje telomere skraćuju sidri činjenicu za diobeni mehanizam. |
| #44 | patologija | NIJE OKEJ | ZADRŽI | Alternativa je jedna dijagnostička cjelina (izloženost vinil-hloridu → angiosarkom jetre, jedan pojam tumor+organ u odgovoru) s jasnim ekspozicijskim diskriminatorom i kratkim odgovorom; dvije imenice u pitanju ne čine dva odvojena podpitanja jer je odgovor jedna fraza. |
| #45 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je tipološka asocijacija napamet (primarna → AL) bez prekursora amiloida kao sidra. Nalaz lakih lanaca kod plazma-ćelijske diskrazije čini tip diskriminatorom podrijetla proteina. |
| #46 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je čisti eponimski par napamet („panus" → RA) bez nalaza. Hronični erozivni artritis s invazivnim sinovijumom sidri termin za bolesnika. |
| #47 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je lista sadržaja granula bez funkcije, a odgovor je nepotpun. PROVJERI ČINJENICU: perforin/granzime nose i NK ćelije, ne samo CD8 limfociti — nepotpunost originalnog odgovora provjeriti u udžbeniku. |
| #48 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa metapitanjem („kako primijeniti razliku — šta je abnormalno i šta normalno") zbunjuje i opis teratoma svodi na neprecizno „neoplastično/ekstraembrionalno". Jedno dijagnostičko pitanje iz nalaza normalnog pankreasa u zidu želuca jasnije testira horistom naspram teratoma. |
| #49 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je epidemiološka lista tumora kod AIDS-a bez diskriminatora po tumoru. Svaki AIDS-definitivni tumor razdvojiti u karticu sidrenu virusom/nalazom, bez gubitka triju entiteta iz originalne liste. |
| #50 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original traži histološku listu sistemske sklerodermije bez bolesnika. Biopsijski nalaz zadebljanog kolagena i arteriola uz kliničku sliku pretvara listu u dijagnostički diskriminator. |
| #51 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je klasifikaciona lista dvaju oboljenja bez mehanizma antitijela po bolesti. Dvije vinjete razdvajaju Gravesovu bolest (stimulirajuće anti-TSHR) i mijasteniju gravis (blokirajuće anti-AChR) kao zasebne diskriminatore. |
| #52 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je dvodijelna (zašto mješovit + koji tumor), a odgovorov navod „mišićna komponenta" neprecizno opisuje klasičnu trofaznu građu Wilmsova tumora te tiho odbacuje pleomorfni adenom iz originala, koji ide u zasebnu karticu. PROVJERI ČINJENICU: status fibroadenoma dojke kao „mješovitog" tumora provjeriti u udžbeniku (bifazni epitelno-stromalni, ali nije klasičan primjer poput pleomorfnog adenoma). |
| #53 | patologija | OKEJ | UNAPRIJEDI OKEJ | Činjenično tačna lista tri hronična stanja, ali pitanje je čisto nabrajanje bez konteksta. Sidrim listu za nadzor i zajednički mehanizam hronične upale s pojačanom regeneracijom. |
| #54 | patologija | OKEJ | UNAPRIJEDI OKEJ | Odgovor „hiperplazija i metaplazija“ je gola lista procesa bez primjera. Barretov jednjak pokazuje zašto metaplazija nije neutralna zamjena tkiva. |
| #55 | patologija | OKEJ | UNAPRIJEDI OKEJ | Izvorno pitanje traži pobrojane morfološke znake nekroze kao listu. Novi oblik ih veže za infarkt i diskriminator prema apoptozi (bubrenje i raspad membrane nasuprot skupljanju ćelije). |
| #56 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original spaja dvije tvrdnje u jednoj rečenici bez kontrasta koji ih čini zapamtljivim. Kontrast solidni organ nasuprot mozgu je pravi diskriminator. |
| #57 | patologija | OKEJ | UNAPRIJEDI OKEJ | Pitanje je čista lista naziva bojenja. Razumijevanje zašto rutinski parafinski rez gubi mast daje primjenu. |
| #58 | patologija | OKEJ | UNAPRIJEDI OKEJ | Definicija je tačna, ali bez diskriminatora prema distrofičnoj kalcifikaciji ostaje napamet. Hiperkalcemija s kalcifikacijom zdravog tkiva je ključni nalazni obrazac. |
| #59 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa iz prve ocjene je klinička, ali postavlja dva pitanja (koja anomalija i zašto hipertrofija desne komore). Sužavam na jedan diskriminator: anomaliju koja je nedostajala i omogućava miješanje krvi. |
| #60 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa dobro sidri Gaucherovu bolest, ali tiho odbacuje mukopolisaharidoze iz originala. Raspadom u dvije kartice obje nastavne tačke ostaju ispitane, svaka s jednim diskriminatorom. |
| #61 | patologija | OKEJ | UNAPRIJEDI OKEJ | „Koja pojava je nakupljanje pigmenta?“ je eponimsko pogađanje bez konteksta. Rudar uglja i crni pigment daju nalazni diskriminator prema hemosiderinu. |
| #62 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original traži uloge dva proteina kao dvije definicije. Vinjeta u kojoj p53 signal ne provede apoptozu testira odnos pro- i antiapoptotskih proteina. |
| #63 | patologija | OKEJ | UNAPRIJEDI OKEJ | „Dobro diferencirane“ je čista definicija bez histološkog konteksta. Uniformne ćelije nalik matičnom tkivu nasuprot anaplaziji daju diskriminator. |
| #64 | patologija | OKEJ | UNAPRIJEDI OKEJ | Odgovor je pojednostavljen na jednu osobinu endotela. Oštećenje endotela kao okidač tromboze pokazuje zašto je očuvana površina antitrombotska. |
| #65 | patologija | OKEJ | UNAPRIJEDI OKEJ | Definicija regeneracije bez kontrasta je napamet. Jetra nasuprot srčanom ožiljku odmah pokazuje diskriminator: isto tkivo i arhitektura nasuprot fibrozi. |
| #66 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa u samom pitanju objašnjava kontrast s tromboembolijom (odaje diskriminator) i traži listu procesa slabljenja zida. Laplaceov zakon jedan mehanistički diskriminator — zašto promjer aneurizme dominira rizikom rupture. |
| #67 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa zadržava samo Krukenbergov tumor i odbacuje dvije trećine originala (H. pylori i lokalizaciju), uz neprecizan prijenos „translimfatična/peritonealna“. Cijepanje u tri kartice čuva sve nastavne tačke. |
| #68 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa spaja dva bolesnika i dva pitanja u jedno, a odbacuje HLA-DRB vezu ulceroznog kolitisa. Cijepanje na tri kartice daje svakom entitetu jedan diskriminator: distribucija za Crohnovu bolest, hamartomski polip za Peutz-Jeghers, genska predispozicija za HLA. |
| #69 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa pita „zašto rijetko pogrešno procijenjena“ i kakva je prognoza — nejasno i dvodijelno, a izostavlja rijetkost. Želatinozna masa bogata sluzi sama je diskriminator. |
| #70 | patologija | OKEJ | UNAPRIJEDI OKEJ | Činjenica je ključna, ali bez vinjete se uči napamet. Benignan histološki izgled s metastazama u kosti i jetri testira upravo pravilo da histologija tu ne odlučuje. |
| #71 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista tri žlijezde bez sindromskog konteksta je nabrajanje. Porodična trijada je jedan prepoznatljiv obrazac s jednim diskriminatorom. |
| #72 | patologija | OKEJ | UNAPRIJEDI OKEJ | Originalna lista miješa bolesti i mehanizme bez uzročne veze. Celijakija s malapsorpcijom kalcija i vitamina D daje uzrok→posljedicu za kost. |
| #73 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista lokalizacija bez konteksta je napamet, a navedeni pelvis/femur/humerus treba provjeriti prema udžbeniku iz kojeg je kartica rađena. Pagetova bolest kao prethodna koštana lezija sidri sekundarni (a ne primarni adolescentni) osteosarkom. |
| #74 | patologija | OKEJ | UNAPRIJEDI OKEJ | Definicija dermatofibroma bez nalaza je opis napamet. Dimeple znak (uvlačenje pri štipkanju) je jedan klinički diskriminator. |
| #75 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa u pitanju sama navodi diskriminator („uz atipiju i poremećaj sazrijevanja“), pa odaje odgovor, i prelazi cilj dužine. Uklanjanjem kriterija iz stema ostaje klasifikacijski zadatak. |
| #76 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa u stemu imenuje TNF-alfa („navala TNF-alfa prije IL-6“) — odgovor je doslovno ispisan u pitanju. Uklanjanjem imena citokina ostaje kauzalni zadatak. |
| #77 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista organa bez mehanizma je napamet, a izvorni odgovor izostavlja miokard, koji se u standardnim udžbenicima također navodi kao sjedište bijelog infarkta. Oblik infarkta i izostanak kolateralnog priliva to objašnjavaju. |
| #78 | patologija | OKEJ | UNAPRIJEDI OKEJ | Definicija infiltracije bez kontrasta je generička. Proboj bazalne membrane nasuprot karcinomu in situ je jedan histološki diskriminator. |
| #79 | patologija | NIJE OKEJ | ZADRŽI | Alternativa iz prve ocjene već zadovoljava stroži kriterij: jedan mehanizam (pretvaranje trombina u antikoagulans), bez imenovanja odgovora u pitanju. Dovoljna je prepravka odgovora u bold format. |
| #80 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista faktora rasta bez funkcije u rani je napamet. Makrofagni PDGF/TGF-beta na fibroblaste veže faktore za sintezu kolagena u zarastanju. |
| #81 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista sastojaka intersticijuma bez funkcije je nabrajanje, a izvorni popis izostavlja kolagena vlakna dok elastin nije univerzalan — opseg provjeriti prema udžbeniku. Funkcija gela (otpor kompresiji, difuzija) je sidro. |
| #82 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa u nalazima ispise „povišen PTHrP“, pa mehanizam nije zadatak nego prepisivanje. Uklanjanjem imena hormona iz stema ostaje zaključivanje iz niskih vrijednosti PTH i histologije. |
| #83 | patologija | OKEJ | UNAPRIJEDI OKEJ | Veza „zvjezdasti apscesi = bolest mačjeg ogreba“ je eponimsko pogađanje. Ogrebotina, regionalna limfadenopatija i granulom sa supurativnim središtem čine klinički obrazac. |
| #84 | patologija | OKEJ | UNAPRIJEDI OKEJ | MAGE i BAGE kao gola lista antigena je trivija. Vakcinska meta u tumoru uz izostanak u zdravim tkivima objašnjava zašto su ti antigeni uopće zanimljivi. |
| #85 | patologija | NIJE OKEJ | ZADRŽI | Alternativa već testira smjer uzročne promjene (gubitak represije → količina proteina) u jednom kauzalnom lancu, bez dvije neovisne teme. Potrebna je samo bold preparacija odgovora. |
| #86 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista BH3-only proteina bez funkcije je nabrajanje, a izvorni popis (PUMA, BAD, BID) nije iscrpan u odnosu na savremene klasifikacije (npr. BIM, NOXA). Neutralizacija BCL2 i otvaranje mitohondrijske pore daju mehanističko sidro. |
| #87 | patologija | NIJE OKEJ | ZADRŽI | Alternativa već zadovoljava stroži kriterij: jedan lokus, jedan inhibitor i jedna blokada (CDK4/6→G1/S prijelaz), bez ispisanog imena gena u pitanju. |
| #88 | patologija | OKEJ | UNAPRIJEDI OKEJ | Dva uzroka aneurizme kao lista ne razlikuju intimu od medije. Kontrast stariji aterosklerotski bolesnik nasuprot mladom Marfanovu bolesniku sidri oba uzroka za dob i sloj zida. |
| #89 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista nekrotizirajućih vaskulitisa je klasifikacija napamet. PAN-obrazac (srednje arterije, koža i živci, bez pluća i ANCA) je diskriminator prema granulomatozi s poliangiitisom i mikroskopskom poliangiitisu. |
| #90 | patologija | NIJE OKEJ | SPOJI/OBRIŠI | Isto pitanje i isti odgovor kao #88, uz pravopisnu grešku „aneurizne“. Marfanov diskriminator iz alternative prve ocjene prenesen je u #88, pa zasebna kartica nije potrebna. |
| #91 | patologija | NIJE OKEJ | SPOJI/OBRIŠI | Praktično isto pitanje kao #89, samo s užom listom. PAN-vinjeta iz alternative prve ocjene prenesena je u #89, pa duplikat treba obrisati kao zasebnu karticu. |
| #92 | patologija | NIJE OKEJ | ZADRŽI | Alternativa već povezuje tri lezije u jedan sindromski obrazac i pita za genetski mehanizam (HIF/VEGF), bez ispisanog imena gena. Ispravlja i izvorni pojam „kapilarni hemangiomi“ u hemangioblastomi. |
| #93 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista znakova desnostrane slabosti bez kontrasta prema ljestranom zatajenju je nabrajanje. Sistemska kongestija bez plućnog edema je diskriminator. |
| #94 | patologija | NIJE OKEJ | SPOJI/OBRIŠI | Anatomski dio duplicira #59, a fiziološki dio (desno-lijevo skretanje ovisno o otporu) duplicira #103. Obrisati kao zasebnu karticu; dinamički mehanizam ostaje u #103. |
| #95 | patologija | OKEJ | UNAPRIJEDI OKEJ | Klasifikacija pseudomembranoznog zapaljenja bez nalaza je definicija. Fibrinska ploča na sluznici nakon antibiotika sidri tip zapaljenja za izgled. |
| #96 | patologija | OKEJ | UNAPRIJEDI OKEJ | „Lipom i liposarkom“ je lista tumora iz jednog tkiva bez razlikovanja. Duboka masa s atipijom nasuprot mekanoj potkožnoj masi je diskriminator. |
| #97 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista organa bez zajedničkog mehanizma je nabrajanje. Pneumonije, steatoreja i mekonijski ileus ističu jedan defekt — gust sekret zbog CFTR-a. |
| #98 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa dobro razlikuje aktivnu hiperemiju od pasivne kongestije, ali odbacuje treći dio originala — ishod dugotrajne pasivne hiperemije. Cijepanje u dvije kartice čuva i kontrast i fibrozu. |
| #99 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista bolesti posredovanih T-limfocitima bez mehanizma je nabrajanje. Odgođeni ekcem s T-infiltratnom bez antitijela testira tip IV preosjetljivosti. |
| #100 | patologija | OKEJ | SPOJI/OBRIŠI | treća bifazična kartica u nizu (#100, #227, #279). Zadržava se razrađeni par kod #279 (sinovijalni sarkom uz koljeno + mezoteliom uz azbest), pa #100 odlazi u spajanje — sadržaj nije izgubljen jer su oba tumora iz originalnog odgovora (#100) sada sidrene kartice. |
| #101 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista buloznih bolesti bez morfologije je nabrajanje. Distribucija, svrab i granularni IgA u papilama razlikuju dermatitis herpetiformis od pemfigusa. |
| #102 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista vaskularnih tumora bez ijednog kliničkog sidra je nabrajanje. Kapošijev sarkom kod HIV-a (HHV-8, vretenaste endotelne ćelije) sidri porodicu, a ostali se razlikuju u odgovoru. |
| #103 | patologija | NIJE OKEJ | ZADRŽI | Alternativa već ima jedan uzročni diskriminator (stenoza izlaznog trakta → desno-lijevo skretanje) vezan za tet-spell, bez ispisanog odgovora u pitanju. |
| #104 | patologija | OKEJ | UNAPRIJEDI OKEJ | Originalni odgovor opisuje ciklus bez G1 faze i bez kontrolne tačke, pa je nepotpun kao definicija. (Lead usklađivanje: jedno pitanje — kontrolna tačka; redoslijed faza ide u odgovor, ne u drugi stem.) |
| #105 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista permanentnih tkiva bez kontrasta je nabrajanje, a obim (uključuje li udžbenik i skeletni mišić uz srčani i neurone) treba provjeriti. Kontrast jetra–srce/mozak sidri pojam za regenerativni kapacitet. |
| #106 | patologija | OKEJ | UNAPRIJEDI OKEJ | Čista lista unutrašnjih faktora bez bolesnika i faze zarastanja; dijabetes i glukokortikoidi navedeni su bez mehanizma ometanja reparacije. |
| #107 | patologija | OKEJ | ZADRŽI | Pitanje već ima vinjetu s uzrokom (multipli prelomi dugih kostiju) i posljedicom (respiratorni simptomi), uz jedan diskriminator — masnu emboliju; odgovor je tačan i kratak. |
| #108 | patologija | OKEJ | UNAPRIJEDI OKEJ | Nabrajane su komponente bazalne membrane bez funkcije barijere i bez lezije koja ih sidri; gradivo se zadržava kroz anti-GBM glomerulonefritis. |
| #109 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista tri bolesti za isti mehanizam navedena je bez bolesnika s niskim albuminima i bez isključenja srčanog uzroka edema. |
| #110 | patologija | OKEJ | UNAPRIJEDI OKEJ | Pitanje u zagradi nabraja angiogenezu, proliferaciju fibroblasta i produkciju kolagena, pa „fibroblasti“ postaju jednako plauzibilan odgovor kao makrofagi; nedostaje faza prelaska iz inflamacije u proliferaciju. |
| #111 | patologija | OKEJ | ZADRŽI | Pitanje već testira korak ekstravazacije (čvrsto vezivanje naspram kotrljanja) nadležnim molekulama, uz jedan diskriminator i tačan kratak odgovor. |
| #112 | patologija | OKEJ | ZADRŽI | Pitanje je sidreno za tuberkulom i traži jedan medijator mehanizma aktivacije makrofaga; bez liste i bez drugog diskriminatora. |
| #113 | patologija | NIJE OKEJ | SPOJI/OBRIŠI | Duplikat pitanja #104 (ista tema ćelijskog ciklusa i gotovo identičan odgovor), a alternativa je i dvodijelna (faza + šta mora uslijediti); zadržati jednu primijenjenu karticu uz #104. |
| #114 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista eponimskih bolesti tipa II bez mehanizma vezivanja antitijela za vlastitu ćeliju/membranu i bez suprotnosti imunim kompleksima. |
| #115 | patologija | OKEJ | UNAPRIJEDI OKEJ | Definicija hamartoma bez diskriminatora prema horistomu (normalno tkivo na pogrešnom mjestu) i prema pravoj neoplazmi. |
| #116 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista tri efekta p53 bez ćelijskog konteksta oštećenja DNK; nova vinjeta sidri sva tri odgovora za isti gen. |
| #117 | patologija | NIJE OKEJ | ZADRŽI | Alternativa je nalazna vinjeta s jednim diskriminatorom (rozete oko centralnog lumena s cilijama naspram klupka neurona bez lumena) i ispravlja pogrešnu tvrdnju o Homer-Wrightovim rozetama. |
| #118 | patologija | OKEJ | UNAPRIJEDI OKEJ | Rang-lista benignih tumora dječije dobi bez dobi i morfologije lezije; nova vinjeta sidri vaskularnu prirodu oba tumora. |
| #119 | patologija | OKEJ | ZADRŽI | Kombinacija jetrenog i crijevnog nalaza već je diskriminator proteinsko-malnutricijskog sindroma; jedan kratak tačan odgovor bez liste u pitanju. |
| #120 | patologija | OKEJ | UNAPRIJEDI OKEJ | Klasifikacijska trivija („varijanta koje vrste“) bez lezije koja pokazuje gubitak arhitekture i sirasti izgled. |
| #121 | patologija | OKEJ | UNAPRIJEDI OKEJ | Pobrojana svojstva postmortalnog koaguluma bez autoptičkog diskriminatora prema antemortalnom trombu (Zahn linije, adhezija). |
| #122 | patologija | OKEJ | UNAPRIJEDI OKEJ | Odgovor „lipida“ je preopćenit i netačan kao diskriminator; **PROVJERI ČINJENICU:** precizirati da se radi o glukocerebrozidu, a ne o lipidima općenito. |
| #123 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je definicijsko suprotstavljanje po dvije ose (reverzibilnost i izgled) bez nalaza, a odgovor dodaje inflamaciju koju pitanje nije tražilo; sidriti na jedan nalaz u infarktu. |
| #124 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista znakova arterijske mnogokrvnosti bez suprotnog nalaza venske kongestije (hladnoća, cijanoza). |
| #125 | patologija | OKEJ | UNAPRIJEDI OKEJ | Uslovi za crveni infarkt nabrojani su apstraktno, bez diskriminatora hemoragičnog plućnog naspram blijedog miokardnog infarkta. |
| #126 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista grupa medijatora bez vremenske faze reakcije tipa I; anafilaktička vinjeta sidri ranu fazu degranulacije mastocita. |
| #127 | patologija | OKEJ | UNAPRIJEDI OKEJ | Morfološka lista bez mjesta taloženja imunih kompleksa u zidu suda; serumska bolest sidri tip III mehanizam. |
| #128 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista srčanih lezija SLE navedena je bez kliničkog/histološkog sidra sterilnih vegetacija koje diskvalificira infektivni endokarditis. |
| #129 | patologija | OKEJ | UNAPRIJEDI OKEJ | Eponimski nalaz bez suprotnog kazeoznog granuloma tuberkuloze; reumatoidni čvor s palisadom histiocita sidri diskriminator. |
| #130 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista maligniteta povezanih s AIDS-om bez sidra imunodeficijencije/onkogenih virusa. |
| #131 | patologija | OKEJ | UNAPRIJEDI OKEJ | Definicija amiloidoze bez bojenja/depozita diskriminatora (Congo crveno, zelena birefringencija). |
| #132 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa pita dvodijelno (koji polip nosi veći potencijal i zašto); mehanizam pripada odgovoru, a ne drugoj klauzuli pitanja. |
| #133 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista osobina difuznog karcinoma bez bolesnika, signet-ring ćelije i gubitka adhezije kao mehanizma. |
| #134 | patologija | OKEJ | UNAPRIJEDI OKEJ | Porijeklo od C ćelija pitano je bez markera kalcitonina, amiloidne strome i MEN2 konteksta. |
| #135 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa pita i fazu i zašto nema neovaskularizacije (negacijska druga klauzula); faza je jedan diskriminator, a mehanizam pripada odgovoru. |
| #136 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Dvodijelno „kako razlikovati i koji nalaz potvrđuje“ uvodi dva kriterija; jedan genetički diskriminator dovoljan je i precizniji. |
| #137 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista glijalnih tumora bez ćelijskog porijekla; histogeneza po astrocitnoj/oligodendrocitnoj/ependimnoj diferencijaciji sidri sva tri naziva. |
| #138 | patologija | OKEJ | UNAPRIJEDI OKEJ | Definicija kriptorhizma bez nalaza praznog skrotuma i bez posljedica koje zahtijevaju praćenje. |
| #139 | patologija | OKEJ | UNAPRIJEDI OKEJ | Eponim=tumor bez opisa perivaskularnih papila kao nalaza; germinalni tumor testisa s tim nalazom sidri diskriminator. |
| #140 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa pita i šta skor govori i zašto je važniji od dijagnoze (dva pitanja); interpretacija diferencijacije skora 8 je jedan diskriminator. |
| #141 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa postavlja dva pitanja (porijeklo + zašto je jajnik sekundarno zahvaćen); jedan diskriminator porijekla želeastog mucina dovoljan je. |
| #142 | patologija | OKEJ | UNAPRIJEDI OKEJ | Jedna rečenica o fibroznoj stromi bez kliničke tvrdoće/retrakcije koja razlikuje skirozno drvenastu masu od mekanog fibroadenoma. |
| #143 | patologija | OKEJ | UNAPRIJEDI OKEJ | Samo histološki znak povezan s tumorom, bez nuklearnih diskriminatora papilarnog karcinoma štitnjače. |
| #144 | patologija | OKEJ | UNAPRIJEDI OKEJ | Eponim=bolest bez OA naspram RA diskriminatora (DIP čvorovi naspram MCP/PIP sinovitisa). |
| #145 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Jedno pitanje traži dva mehanizma (anemiju i krvarenje), a amenoreja iz izvornog spiska je izgubljena; razdvojiti po deficijentu u zasebne kartice; **PROVJERI ČINJENICU:** precizan mehanizam amenoreje prema izvornom gradivu. |
| #146 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista osobina Kronove bolesti bez suprotnosti ulceroznom kolitisu (kontinuirano, samo sluznica, samo kolon). |
| #147 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lokalizacija MALT-a bez Helicobacter mehanizma; regresija eradikacijom sidri želudac i stečeno MALT tkivo. |
| #148 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa pita kako portna hipertenzija uzrokuje svaku od tri pojave; svaki nalaz je zaseban diskriminator i mora biti zasebna kartica. |
| #149 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista histoloških nalaza bez citopatskog sidra hepatocita; biopsijska vinjeta zadržava sva tri nalaza uz jedan proces. |
| #150 | patologija | OKEJ | UNAPRIJEDI OKEJ | Kratki histološki spis bez egzokrinog gubitka funkcije koji razlikuje hronični od akutnog pankreatitisa. |
| #151 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa postavlja dva pitanja (zašto recidivira i razlika od pravih cista), a drugi dio nije diskriminator pleomorfnog adenoma; jedan mehanizam recidiva dovoljan je. |
| #152 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista bolesti hijaline arterioskleroze bez nalaza zadebljanog hijalinog zida arteriole sa suženim lumenom. |
| #153 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa imenuje Marfanov habitus (odaje fibrilin), koristi nejasno „fundalni nalaz“ i gubi drugodijelno pitanje nastaje li disekcija uvijek uz dilataciju; razdvojiti u dvije kartice. |
| #154 | patologija | OKEJ | UNAPRIJEDI OKEJ | Definicijska fraza o „oživljavanju vazdušnih puteva“ bez kliničkog sidra pušenja, hiperinflacije i gubitka elastičnog povratka. |
| #155 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je lista medijatora za dvije teme (kasna faza i remodeliranje) bez bolesnika i faze reakcije; sidriti na kasnu eozinofilnu reakciju. |
| #156 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa pita za eponim, a u stem već definiše Pancoastov tumor; bez bolesnika s bolom, Hornerovim znacima i destrukcijom rebara invažija apeksa nije testirana. |
| #157 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa dobro pita zašto, ali gubi genetički dio trodijelnog originala; razdvojiti endokrinu poštedu od nasljedne predispozicije; **PROVJERI ČINJENICU:** spisak gena (PRSS1/SPINK1/CFTR) prema kurikulumu. |
| #158 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je dvodijelna (razlika prema svijetloćelijskom karcinomu + zašto praćenje veličine) i fokusira samo angiomiolipom, gubeći fibrom i lipom iz izvornog spiska; jedan CT diskriminator makroskopske masti dovoljan je. |
| #159 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista Virhovljeve trijade bez bolesnika u kojem se pojedini faktori mogu prepoznati (imobilizacija, operacija/endotel). |
| #160 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa razlikuje šokove, ali kardiogeni šok opisuje kao „topao periferni otpor uz lošu pumpu“, što je netačno/zamršeno (kompenzacijski je vazokonstrikcija, koža hladna), i nema sidrenog diskriminatora — venski pritisak/pluća. |
| #161 | patologija | NIJE OKEJ | ZADRŽI | Alternativa već valja po strožem kriteriju: nalaz biopsije (atipija cijelom debljinom, bez invazije) mora se razlikovati od benigne hiperplazije, dakle testira primjenu, ne definiciju. |
| #162 | patologija | OKEJ | UNAPRIJEDI OKEJ | Činjenice o oštećenju membrane stoje, ali je to čista lista mehanizama bez uzroka/konteksta (ishemija, ATP). |
| #163 | patologija | OKEJ | UNAPRIJEDI OKEJ | „Koji pigment dokazuje prusko plavo“ je čista asocijacija bojenje→pigment; treba sidriti nalaz i porijeklo pigmenta. |
| #164 | patologija | OKEJ | UNAPRIJEDI OKEJ | Definicija gnojnog eksudata bez situacije u kojoj se razlikuje od seroznog/fibrinoznog eksudata. |
| #165 | patologija | OKEJ | UNAPRIJEDI OKEJ | Čista lista tri obrasca, a i nepotpuna prema savremenoj WHO klasifikaciji (nedostaju lepidicni i mikropapilarni). |
| #166 | patologija | OKEJ | UNAPRIJEDI OKEJ | Pitanje traži pobrojavanje tri tipa bez razlikovnog nalaza; EBV-povezanost i keratinizacija su pravi diskriminatori. |
| #167 | patologija | OKEJ | UNAPRIJEDI OKEJ | Opis je lista histoloških osobina bez nalaza koji ih sidri i bez mehanizma (lobulacija nastaje proliferacijom/interpozicijom). |
| #168 | patologija | OKEJ | SPOJI/OBRIŠI | Istovjetan duplikat pitanja #204 (isti tumor bubrega i renalna vena, isti odgovor) — zadržati jednu, poboljšanu verziju pod #204. |
| #169 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista metastatskih mjesta bez rute širenja; Firhovljev čvor i Krukenbergovi tumori jajnika imaju tačnu anatomsku logiku koju pitanje treba testirati. |
| #170 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista uzroka bez kliničkog sidra; pojam „glavni mehanički uzroci“ treba razdvojiti po mehanizmu (kompresija izvana / uvijanje / uvlačenje). |
| #171 | patologija | OKEJ | UNAPRIJEDI OKEJ | Makroskopske osobine kao lista bez razlikovanja od Crohnove bolesti, a to (kontinuirana, samo sluznica) je diskriminator. |
| #172 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista metastatskih organa bez anatomskog uzroka; portalna drenaža objašnjava zašto je jetra prva stanica. |
| #173 | patologija | OKEJ | UNAPRIJEDI OKEJ | Odlike navedene kao lista uz tumor; „zvjezdano nebo“, MYC i brzina rasta čine diskriminator Burkittovog limfoma. |
| #174 | patologija | OKEJ | UNAPRIJEDI OKEJ | Tri osobine ARDS-a kao lista; uzrok→posljedica (difuzno alveolarno oštećenje → kapilarni leak → hijaline membrane) tek treba testirati. |
| #175 | patologija | OKEJ | UNAPRIJEDI OKEJ | Karakteristike sindroma kao lista; linearno taloženje antitijela diskriminator je prema imunskom kompleksnom GN. |
| #176 | patologija | OKEJ | UNAPRIJEDI OKEJ | Heterogena lista bolesti za isti nalaz; bez dobi/laboratorija ne može se razlikovati mijelom od metastaza ni Langerhansove histiocitoze. |
| #177 | patologija | OKEJ | UNAPRIJEDI OKEJ | Dvije osobine tipa II bez razlikovanja od tipa I; očuvan C-peptid i izostanak autoantitijela klinički diskriminatori su. |
| #178 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa zadržava samo lichen planus i tiho gubi psorijazu — original su dvije nepovezane bolesti, pa ih treba razdvojiti u zasebne kartice, kako je i naloženo za višedijelne originale. |
| #179 | patologija | NIJE OKEJ | ZADRŽI | Alternativa već valja: suho crno stopalo s demarkacijom mora se mehanizmom razlikovati od vlažne gangrene (ishemija/dehidracija naspram putrefakcije), a gradivo (pojam gangrene) nije izgubljeno. |
| #180 | patologija | NIJE OKEJ | ZADRŽI | Alternativa već valja: duralni „rep“, ekspanzivan rast bez edema i tvrda ovojnica diskriminišu primarni meningiom od metastaze, uz ≤35 riječi u stem-u. |
| #181 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista tri promjene bez konteksta; slijed metaplazija→displazija (Barrett) je pravi diskriminator prekanceroznog puta. |
| #182 | patologija | OKEJ | UNAPRIJEDI OKEJ | Simptomi kao lista; proteinurija/hipoalbuminemija/edem treba se razlikovati od nefritičkog sindroma (hematurija, hipertenzija). |
| #183 | patologija | OKEJ | UNAPRIJEDI OKEJ | Morfologija kao lista; ožiljci čašica uz distorziju i limfoplazmocitni infiltrat sidre hroničnost prema akutnom (neutrofilnom) pijelonefritisu. |
| #184 | patologija | NIJE OKEJ | ZADRŽI | Alternativa već valja: bilateralne ciste bubrega, svijetloćelijski karcinom, hemangioblastom i feokromocitom moraju se objasniti jednim gubitkom (VHL→HIF), dakle primjena, ne lista familijarnih sindroma. |
| #185 | patologija | OKEJ | ZADRŽI | Pitanje već testira uzrok→posljedicu: simptomi nastaju kompresijom i povišenjem intrakranijalnog pritiska, a ne invazijom parenhima — nije čista lista. |
| #186 | patologija | OKEJ | UNAPRIJEDI OKEJ | Asocijacija tumor→histologija bez nalaza; nezreli somatski elementi imaju smisla tek uz pluripotentne klica-ćelije i više klicnih listova. |
| #187 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je preduga (>35 riječi) i dvodijelna („koja komplikacija i po čemu se razlikuje“); kontrast s kompletnom molom treba svesti na jedan diskriminator — prodor u miometrij. |
| #188 | patologija | OKEJ | SPOJI/OBRIŠI | duplikat #140 (Gleasonov sistem za karcinom prostate). #188 pita samo naziv sistema (eponim; u izvornom odgovoru i pravopisna greška „Gleison“), a #140 testira primjenu skora — zadržava se #140, #188 se briše kao zasebna kartica. |
| #189 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista dvije bolesti bez razlikovanja; kontinuirano zahvaćanje od rektuma naspram skip/transmuralne Crohnove slike je diskriminator. |
| #190 | patologija | OKEJ | UNAPRIJEDI OKEJ | Čisti termin iz definicije („zastojna ciroza“) bez mehanizma; desnostrana srčana insuficijencija i „orašasti“ izgled jetre su sidro. |
| #191 | patologija | NIJE OKEJ | ZADRŽI | Alternativa već valja po strožem kriteriju: zelena tečnost i hemijski peritonitis nakon traume moraju se objasniti rupturom i iritacijom žučnim kiselinama; opskurni termin ispravno je napušten jer je gradivo mehanizam, ne riječ. |
| #192 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista tri karcinoma bez diskriminatora; keratinizacija u pušača s unilateralnom nazalnom masom sidri najčešći epitelni tumor. |
| #193 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista komplikacija bez slike; trismus, slinjenje i devijacija uvule diskriminišu peritonzilarni apsces od difuzne flegmone. |
| #194 | patologija | NIJE OKEJ | SPOJI/OBRIŠI | Duplikat pitanja #154 (emfizem), kako je već zabilježeno u izvornoj ocjeni — iako je predložena alternativa primjenljiva, gradivo već postoji pod #154, pa karticu brisati/spojiti tamo. |
| #195 | patologija | OKEJ | UNAPRIJEDI OKEJ | Izvor embolije kao puka lista; postoperativna oteklina lista→nagla dispneja testira lanac tromboza→embolizacija→pluće. |
| #196 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je preduga i dvodijelna (proces + „može li se spriječiti“), a stem odaje dosta odgovora; jedan diskriminator (restenoza bez tromba) dovoljan je. |
| #197 | patologija | NIJE OKEJ | ZADRŽI | Alternativa već valja: žute linearne lezije bez suženja lumena u adolescentu moraju se po mehanizmu (pjenušavi makrofazi, bez fibroze/kalcifikacije) razlikovati od ateroma odraslih. |
| #198 | patologija | OKEJ | SPOJI/OBRIŠI | duplikat #267 (hiperplastična arterioskleroza u malignoj hipertenziji, slojeviti „onion-skin“ zid). Zadržava se #267, čija zadržana alternativa već veže nalaz za malignu hipertenziju nasuprot hijalinoj arteriosklerozi benigne; #198 se spaja u nju. |
| #199 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je dvodijelna („koji proces slabi zid i zašto praćenje“) i precjenjuje aterosklerozu kao uzrok; pravi diskriminator je degeneracija medije/elastina i rast rupture s promjerom. |
| #200 | patologija | OKEJ | UNAPRIJEDI OKEJ | Dvije osobine kao lista; segmentalna nekroza srednjih arterija uz pošteđena pluća i mikroaneurizme je diskriminator poli arteritisa. |
| #201 | patologija | OKEJ | UNAPRIJEDI OKEJ | Morfologija kao lista bez pritiska koji je uzrokuje; maligna hipertenzija povezuje fibrinoidnu nekrozu i kortikalno krvarenje u jednu sliku. |
| #202 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa („koji gen je mutiran? PKHD1“) je čista definicija/eponim-asocijacija i ne testira primjenu; izgubljeni su asocijacija s jetrom i morfologija bubrega. |
| #203 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa pita „vodeću histološku promjenu“ — to je i dalje puka lista bez nalaza; nefrotski sindrom sa „spikes“ i subepitelnim depozitima je diskriminator prema membranoproliferativnom GN. |
| #204 | patologija | OKEJ | UNAPRIJEDI OKEJ | Zadržana (spojena) verzija pitanja #168: tumorski tromb u renalnoj veni je nalaz koji se mora vezati za tumor i put širenja, ne uzgredna asocijacija. |
| #205 | patologija | OKEJ | UNAPRIJEDI OKEJ | Čist sinonim/eponim („bolest gustih depozita“) bez nalaza; elektronskomikroskopski vrpčasti depoziti i komplementni profil su pravi diskriminatori. |
| #206 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista razvojnih poremećaja bez sidra; izostanak mekonijuma i aganglionični segment diskriminišu Hirschsprungovu bolest od atrezije i malrotacije. |
| #207 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je i dalje čista lista komplikacija bez primjene; nagla klinička slika mora diskriminisati jednu komplikaciju, uz očuvanje ostalih u odgovoru. |
| #208 | patologija | NIJE OKEJ | ZADRŽI | Alternativa već valja: ruptura torakalnog voda → mliječni ascites bogat trigliceridima je uzrok→nalaz primjena u ≤35 riječi, a opskurni termin ispravno je zamijenjen nalazom. |
| #209 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista uzroka mehaničkog ileusa; intraluminalna opturacija (žučni kamenac, Riglerova trijada) je bolji diskriminator od nabrajanja. |
| #210 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa („šta uzrokuje Budd-Chiari?“) je definicija bez nalaza; trombofilija, bolna hepatomegalija i ascites sidre opstrukciju izlaza jetrene cirkulacije. |
| #211 | patologija | OKEJ | UNAPRIJEDI OKEJ | Dva oblika oštećenja kao lista; linearno naspram granularnog imunofluorescentnog nalaza je diskriminator koji pitanje treba testirati. |
| #212 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa ("najčešća demografska karakteristika") je čista epidemiološka trivija i gubi jedinu vrijednu diskriminaciju iz originala — gradus/ponašanje (papilarni neinvazivni naspram zaravnjeni invazivni urotelni karcinom). |
| #213 | patologija | OKEJ | SPOJI/OBRIŠI | duplikat #183 (hronični pijelonefritis: ožiljne čašice, fibroza intersticijuma, limfoplazmocitni infiltrat poslije rekurentnih infekcija). Dva segmenta nezavisno su predložila gotovo istovjetnu vinjetu; zadržava se #183, #213 se spaja u nju. |
| #214 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa traži samo naziv komplikacije ("glavna komplikacija/posljedica"), bez mehanizma, i dvosmislena je koso razdvojenim epigomama. Mora pitati zašto ventilacija nedonoščeta vodi u BPD. |
| #215 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa zadržava samo planocelularni karcinom kao definicijski recall (keratinizacija) i gubi najkorisniju diskriminaciju SCC naspram BCC. |
| #216 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | "Šta mikroskopski karakteriše osteosarkom?" je definicijski recall bez vinjete, a originalne tri teme (osteohondrom, gigantocelularni tumor, osteosarkom) treba razdvojiti, ne baciti dvije. |
| #217 | patologija | OKEJ | UNAPRIJEDI OKEJ | Čista klasifikacijska lista (astrocitom, oligodendrogliom, meduloblastom). Sidriti za dob/lokalizaciju i diskriminaciju od meningealnih/metastatskih tumora. |
| #218 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa ("najčešća klinička manifestacija") i dalje je gole faktografsko nabrajanje bez slučaja. Diskriminaciju (bezbolna tvrda kvržica naspram bola/sekrecije) treba dati kroz vinjetu. |
| #219 | patologija | OKEJ | UNAPRIJEDI OKEJ | Samo koračni recall Correa kaskade. Usidriti za nalaz biopsije i H. pylori gastritis s progresijom. |
| #220 | patologija | OKEJ | SPOJI/OBRIŠI | Duplikat #212: isti diskriminator papilarni/zaravnjeni i invazivnost po gradusu. Zadržati jednu (ispravljenu #212) karticu. |
| #221 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa ("najčešći uzročnik") je gole epidemiološka činjenica i gubi dvije kliničke teme iz originala (organizacija eksudata i oportunističke gljivice kod imunokompromitovanih). |
| #222 | patologija | OKEJ | UNAPRIJEDI OKEJ | Klasifikacijski recall bez konteksta. Sidriti za mladog muškarca s tumorskom masom testisa i AFP/hCG profilom. |
| #223 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je dvodijelna s kosim odgovorom ("adhezije / ektopična trudnoća") — dva različita ishoda u jednoj kartici, bez mehanizma. |
| #224 | patologija | NIJE OKEJ | ZADRŽI | Alternativa je ispravna i diskriminatorna: bezbolna makroskopska hematurija (urotelni karcinom) naspram bolne hematurije s kolikom kod nefrolitijaze. Ne treba nova kartica. |
| #225 | patologija | OKEJ | UNAPRIJEDI OKEJ | Histološka lista bez kliničkog sidra. Povezati biotireoiditis nalaz s hipotireozom i anti-TPO antitijelima. |
| #226 | patologija | OKEJ | UNAPRIJEDI OKEJ | Eponimski pattern-recall ("zvjezdano nebo") bez dobi/lokalizacije. Sidriti za dijete s brzorastućom masom čeljusti. |
| #227 | patologija | OKEJ | SPOJI/OBRIŠI | tačan duplikat (#100/#279): bifazična diferencijacija = sinovijalni sarkom i mezoteliom. Spaja se u zadržani par kod #279; zaseban unos bio bi čisto ponavljanje iste liste. |
| #228 | patologija | OKEJ | ZADRŽI | Pitanje već testira mehanizam patogeneze (proteazno/antiproteazni disbalans), tj. uzrok→posljedica, što prolazi stroži kriterij. Ne treba nova kartica. |
| #229 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | "Najčešći maligni tumor u dječijem uzrastu" je gole epidemiološki recall. Sidriti na malu djeciju abdominalnu masu s trifazičnom histologijom. |
| #230 | patologija | OKEJ | UNAPRIJEDI OKEJ | Negativno ekskluzijsko pitanje. Preformulisati u diskriminaciju lupusnog nefritisa naspram poststreptokoknog GN-a po komplementu i depozicijama. |
| #231 | patologija | OKEJ | UNAPRIJEDI OKEJ | Samo benigno/maligno etiketiranje bez konteksta dobi i histologije. Sidriti na prepubertetski testis sa zrelim tkivima sva tri zametna lista. |
| #232 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista stanja bez mehanizma; navedeni "generalizovana ateroskleroza" je upitna kao vodeći uzrok. PROVJERI ČINJENICU (klasični uzroci: dijabetes, analgetička nefropatija, srpasta anemija, opstrukcija/iscjemiija papile). Sidriti za dijabetičara s odbačenom papilom. |
| #233 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je višestruka lista epitelnih tumora jajnika (četiri podtipa u jednom odgovoru) — faktografsko nabrajanje, a gubi diskriminaciju prema Krukenberg metastazi. |
| #234 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | "Najčešći kod mladih odraslih" je epidemiološka trivija i volumenom se preklapa s #231/#260. Sidriti na slikovnu/histološku diskriminaciju seminoma (homogen, bez AFP-a). |
| #235 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | "Najčešći maligni tumor štitaste žlijezde" je gole epidemiologija. Sidriti na histologiju (psamomska tijela, "Orphan Annie" jedra) i dob/prognozu. |
| #236 | patologija | OKEJ | UNAPRIJEDI OKEJ | Čista definicija ("ograničeno proširenje lumena") — klasična definicijska kartica. Sidriti na imaging/diskriminaciju aneurizme (dilatacija svih slojeva, rizik rupture po Laplaceu) naspram ektazije/disekcije. |
| #237 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je dvosmislena ("aritmije / kardiogeni šok") — dva odgovora, a "najčešća rana" je upitna tvrdnja. Odabrati jedan diskriminator: ranu smrtonosnu aritmiju u ishemičnoj fazi. |
| #238 | patologija | OKEJ | UNAPRIJEDI OKEJ | Gola molekularna činjenica bez nalaza ili terapijske implikacije. Sidriti na CD117-pozitivni spindle-ćelijski GI tumor i imatinib. |
| #239 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je i dalje dvodijelna (nasljeđivanje + mjesto nakupljanja bakra) naspram petodijelnog originala. Razdvojiti u dvije zasebne kartice. |
| #240 | patologija | OKEJ | UNAPRIJEDI OKEJ | Eponimski recall dvaju nalaza bez dobi/konteksta. Sidriti za dijete nakon varičele s povraćanjem, encefalopatijom i hipoglikemijom. |
| #241 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je i dalje histološka fraza-recall ("tram-track") bez diskriminacije, i konceptualno se sukobljava s #203. Sidriti na mehanizam double-contour i asociaciju niskog komplementa. |
| #242 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa samo zamjenjuje trijas eponimom (Hutchinsonovi zubi) — i dalje čista eponimna trivija bez kliničkog konteksta. |
| #243 | patologija | NIJE OKEJ | SPOJI/OBRIŠI | Duplikat #254 u istom segmentu (ista definicija Krukenbergovog tumora). Zadržati jednu, ispravljenu karticu pod #254. |
| #244 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | "Važna komplikacija prednjeg IM-a" je generički recall; veza apikalna akinezija → staza → muralni tromb → embolija nije testirana. |
| #245 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je obrnuta definicija ("transudat = srčana insuficijencija / hidrotoraks") s kosim odgovorom. Testirati diskriminaciju transudata naspram eksudata po mehanizmu (Starling). |
| #246 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista promjena bez mehanizma i bez diskriminacije prema proliferativnoj retinopatiji. Sidriti na mikroaneurizme/dot-blot krvarenja i pericitni gubitak. |
| #247 | patologija | OKEJ | SPOJI/OBRIŠI | duplikat #136 (Ewingov sarkom, male plave ćelije, t(11;22)). Originalni odgovor #247 pogrešno navodi Homer-Wrightove rozete uz Ewinga — one pripadaju neuroblastomu, što ispravljena #136 eksplicitno razdvaja; stem v2 kod #247 čak sadrži t(11;22), pa bi pitanje davalo odgovor. Spaja se u #136, uz diskriminator prema osteosarkomu. |
| #248 | patologija | OKEJ | UNAPRIJEDI OKEJ | Samo hormonski recall ("luči kateholamine"). Sidriti na paroksizmalnu hipertenziju/glavobolju/znojenje i diskriminaciju feohromocitoma. |
| #249 | patologija | NIJE OKEJ | ZADRŽI | Alternativa je dobra vinjeta koja testira mehanizam: vazospazam arteriola prstiju → ishemijsko bijeljenje → cijanoza → reaktivna hiperemija/crvenilo. Prolazi stroži kriterij. |
| #250 | patologija | — (izostavljena u v1) | UNAPRIJEDI OKEJ | kartica postoji u bazi (286 redova; provjereno SELECT-om), ali je nema među blokovima prve ocjene — zato se v1 zbir u zaglavlju (171 OKEJ) ne slaže s nabrojanim blokovima (170). Original je negativna lista („koji tumor NE nastaje u mozgu…“) s pet imenica: testira izuzetak napamet. V2 sidri isti diskriminator za sliku — ekstraaksijalna masa uz duru (meningiom) naspram intraaksijalnih glioma. |
| #251 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Sadržajno dobra mehanistička diskriminacija (likvefaktivna naspram koagulacione nekroze), ali preduga — pitanje i odgovor prelaze ciljanih ≤35 riječi. Skratiti uz zadržan diskriminator. |
| #252 | patologija | OKEJ | UNAPRIJEDI OKEJ | Čista lista bolesti bez mehanizma. Sidriti na hroničnu hipoksiju/plućnu hipertenziju → hipertrofiju desne komore, s diskriminacijom od lijeve srčane insuficijencije. |
| #253 | patologija | NIJE OKEJ | SPOJI/OBRIŠI | duplikat druge polovine #153 (disekcija aorte bez dilatacije, lažni lumen pri normalnom promjeru). Cijepanje #153 već pokriva oba diskriminatora (fibrilin-1; disekcija bez aneurizme), pa se #253 spaja u #153B i briše kao zaseban unos. |
| #254 | patologija | OKEJ | UNAPRIJEDI OKEJ | Definicijska eponimska kartica, a postojeći odgovor ("metastaza mucinoznog tumora GI trakta") je neprecizan. PROVJERI ČINJENICU: Krukenberg je metastatski karcinom pečastih (signet-ring) ćelija, tipično iz želuca, u bilateralne jajnike — ne "mucinozni tumor" per se. Ovdje se spaja i #243. Sidriti na bilateralnost + želučani primarni. |
| #255 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista komplikacija bez razlikovanja (apsces naspram empijema naspram gangrene). Sidriti na jednu diskriminaciju — neizlječivu pneumoniju s lokuliranim gnojnim izljevom. |
| #256 | patologija | NIJE OKEJ | ZADRŽI | Alternativa testira diskriminaciju primarne i sekundarne tuberkuloze po mehanizmu (kaverna tek nakon razvijenog ćelijskog imuniteta/preosjetljivosti i izbacivanja kazeoznog sadržaja kroz bronh). Prolazi stroži kriterij. |
| #257 | patologija | NIJE OKEJ | ZADRŽI | Alternativa (mutan izljev, pH <7,2, niska glukoza, neutrofili/bakterije → obavezna drenaža) testira primjenu i uzrok→posljedica (lokulacije, organizacija, fibrothoraks). Prolazi stroži kriterij. |
| #258 | patologija | NIJE OKEJ | ZADRŽI | Alternativa sidri SLE na proteinuriju, aktivni sediment, snižen komplement i wire-loop biopsiju (masivne subendotelne depozicije imunih kompleksa, difuzni proliferativni lupusni nefritis klase IV) — diskriminacija nalaza po mehanizmu. Prolazi stroži kriterij. |
| #259 | patologija | OKEJ | UNAPRIJEDI OKEJ | Lista morfoloških promjena bez uzroka. Sidriti na autodigestiju lipazama/proteazama pankreasa (alkohol/kamenac) i saponifikaciju masti. |
| #260 | patologija | NIJE OKEJ | ZADRŽI | Alternativa testira pravu diskriminaciju (povišen AFP isključuje čisti seminom jer AFP proizvode neseminomski elementi žumanjčane vrećice/embrionalni karcinom, dok seminom/disgerminom dijele histologiju). Prolazi stroži kriterij. |
| #261 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original spaja tri nepovezane činjenice u listi (adenokarcinom, Gleason, osteoblastične metastaze) bez vinjete i bez diskriminatora. Nova kartica testira jedan mehanizam — zašto koštane metastaze izgledaju sklerozno. |
| #262 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je čista definicija adenomioze („šta karakteriše“). Vinjeta s uvećanom mekom matericom i nalazom u miometrijumu testira razlikovanje od kapsuliranog leiomioma. |
| #263 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je lista tri činjenice (psamomatozna tjelešca, najčešći maligni tumor, lošija prognoza mikropapilarne varijante) bez primjene. Nova kartica bira jedan diskriminator: papilarni serozni nalaz naspram mucinoznog karcinoma. |
| #264 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa ima dvije završne radnje (zašto ne metastazira i kako se razlikuje od filoidnog), a filoidni tumor sužava samo na maligni oblik iako postoji benigni–borderline–maligni spektar. Originalni intraduktalni papilom i karcinom dojke gube se, pa original treba razdvojiti na zasebne kartice. |
| #265 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa pita i zašto amiloid i iz kojih ćelija tumor nastaje, a kalcitonin od 800 pg/ml u stemu direktno odaje medularni karcinom; papilarni i anaplastični karcinom iz originala izgubljeni su. Tri tipa treba razdvojiti na tri kartice. |
| #266 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa u stemu imenuje nedostatak galaktocerebrozidaze (odaje dijagnozu), pita šta će se naći i zašto dolazi do demijelinizacije, a objašnjenje „oligodendrociti ne mogu stvarati mijelin“ je površno. Adrenoleukodistrofija iz originala izgubljena je. |
| #267 | patologija | NIJE OKEJ | ZADRŽI | Alternativa veže morfologiju za uzrok (maligna hipertenzija) i testira jedan diskriminator — slojeviti „onion-skin“ zid naspram hijaline arterioskleroze benigne hipertenzije. Nalaz u stemu je morfologija koja se interpretira mehanizmom, a ne naziv dijagnoze, pa prolazi i stroži kriterij. |
| #269 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je čisti superlativ-trivija („najčešća kongenitalna malformacija“). Vinjeta s holosistoličkim šumom testira mehanizam gradijenta tlaka, a ne prisjećanje liste. |
| #270 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa ima dva „zašto“ (tromb na puknutom plaku i važnost stenoze >70%). PROVJERI ČINJENICU: tvrdnja o >70% je zavaravajuća — ruptura se često dešava i na plakovima <70%, a okluziju određuje tromboza, ne samo stepen stenoze. Erozija plaka iz originala također je izgubljena. |
| #271 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je definicijsko preslikavanje „sistolna disfunkcija = dilataciona kardiomiopatija“ bez slučaja. Vinjeta s uvećanom tankozidnom komorom i niskom EF testira razlikovanje od krutog zida restriktivnih bolesti. |
| #272 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je čista eponim-asocijacija (Malloryjeva tjelešca = alkoholni hepatitis). Vinjeta s baloniranim hepatocitima testira mehanizam agregacije keratinskih filamenata. |
| #273 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa u stemu navodi nizak B12 (odaje uzrok), pita dvostruko (B12 neurološki simptomi i suprotan nalaz kod nedostatka željeza), a folat iz originala gubi. Ključni diskriminator u gradivu jeste B12 naspram folata, ne B12 naspram željeza. |
| #274 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa u stemu imenuje Parkinsonovu bolest i Lewyjeva tjelešca (odaje dijagnozu i patološki nalaz), a pita dvije stvari — motorne simptome i djelovanje levodope. Jedan diskriminator (nigrostrijatalni gubitak dopamina) dovoljan je za karticu. |
| #275 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je čista lokalizacijska trivija („MALT najčešće u želucu“). Vinjeta s H. pylori gastritisom testira mehanizam stečenog limfoidnog tkiva. |
| #276 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je nejasna asocijacija („poremećaj metabolizma željeza“) bez mehanizma i bez diskriminatora. Vinjeta s bronzanom kožom, dijabetesom i cirozom testira zašto se željezo taloži u više organa. |
| #279 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa je kružna („bifazična jer ima epiteln i vretenastu komponentu“), a mezoteliom iz originalnog odgovora potpuno je izgubljen. Dva tumora s bifazičnom građom treba razdvojiti na dvije kartice. |
| #280 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je lista morfoloških obilježja bez uzroka i bez diskriminatora. Vinjeta s lobularnim hipercelularnim glomerulima i niskim C3 testira zašto proliferativni obrazac izdvaja MPGN od neproliferativnih bolesti. |
| #281 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa pita dvostruko (kako se razlikuje od tuberkuloze i zašto je odsustvo nekroze važno) i uz to se sudara s granicom od 35 riječi. PROVJERI ČINJENICU: negativan AFB ne dokazuje sarkoidozu, a apsolutno „bez nekroze“ treba nijansu jer sarkoidni granulomi mogu imati malu fibrinoidnu nekrozu. |
| #282 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa pita i zašto je tumor češći kod muškaraca i kako se razlikuje od adenokarcinoma; pušenje, alkohol i biopsija u stemu odaju skvamozni karcinom, a karcinom bubrega iz originala izgubljen je. Spolna raspodjela je epidemiološka trivija, pa je treba zamijeniti diskriminatorima lokalizacije i mehanizma. |
| #283 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je lista faktora rizika (HPV, partneri, rani odnos, pušenje) bez mehanizma. Vinjeta s perzistentnom HPV16 infekcijom testira zašto perzistencija i E6/E7 dovode do progresije, a ne spisak izloženosti. |
| #284 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa tvrdi leziju „bez neoplastičnih ćelija“ kao reaktivni pseudotumor. PROVJERI ČINJENICU: većina nodularnih fasciitisa nosi USP6 preuređenja i danas se smatra prolaznom benignom neoplazmom, pa apsolutna negacija neoplastičnosti nije sigurna; miozitis osifikans iz originala također je izgubljen. |
| #285 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa u stemu već kaže da se tumor „širi likvorom“ i da ćelije leže oko krvnih sudova, pa pitanje samo prepričava stem. Uklonjene su obe odaje; ostaje primjena — zašto tumor IV komore daje likvorske implantate. |
| #286 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je kružan: pitanje već spominje „produženu stimulaciju“, a odgovor samo imenuje estrogen. Vinjeta s PCOS-om i anovulacijom testira mehanizam neoponiranog estrogena. |
| #288 | patologija | NIJE OKEJ | ZADRŽI | Alternativa testira jedan diskriminator — osmotička demijelinizacija ponsa nakon brze korekcije natrijuma naspram autoimune multiple skleroze s perivenoznim plakovima. Brza korekcija u stemu je klinička izloženost koja se interpretira mehanizmom, ne naziv dijagnoze, pa kartica prolazi stroži kriterij. |
| #289 | patologija | NIJE OKEJ | ISPRAVI ALTERNATIVU | Alternativa pita dvostruko (zašto promjena nastaje i koji je njen značaj za karcinom), a „salmon“ sluznica i intestinalna metaplazija u stemu gotovo odaju Barrettov jednjak; Mallory-Weiss ubacivanje u odgovoru nije postavljeno pitanje. Jedan diskriminator dovoljan je: refluksna intestinalna metaplazija kao prekanceroza. |
| #290 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original u jednoj rečenici spaja način rasta, oblike masa i porijeklo iz polipa — čista lista. Nova kartica testira jedan uzročno-posljedični lanac: dugogodišnji adenom nakuplja mutacije i postaje invazivni karcinom. |
| #291 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je kratka asocijacija („intestinalna metaplazija = hronični gastritis“) bez konteksta i mehanizma. Biopsijski nalaz vrčastih ćelija u atrofičnoj sluznici testira hroničnu ozljedu kao uzrok zamjene fenotipa. |
| #292 | patologija | OKEJ | UNAPRIJEDI OKEJ | Original je lista sadržaja teratoma, a formulacija o „većoj količini nezrelog tkiva“ bez dobi bolesnika neprecizna je za testis. PROVJERI ČINJENICU: postpubertalni teratom je maligni germinalni tumor i kad je histološki zreo, dok je prepubertalni obično benigan — diskriminator je dob i maligni potencijal, ne masno tkivo. |

---

## 5. Čist v2 set za kartice koje se mijenjaju

Za svaku karticu označenu UNAPRIJEDI OKEJ ili ISPRAVI ALTERNATIVU u nastavku je gotovo novo pitanje/odgovor (bez obrazloženja) — spremno za unos. Pod-kartice (a/b/c) nastale cijepanjem višedijelnih originala ili alternativa broje se kao zasebne kartice u uvozu.

**236 kartica** s novim tekstom, plus **19 pod-kartica** iz cijepanja. ZADRŽI kartice ostaju kakve jesu u bazi (osim onih iz 5.3, kod kojih v1 alternativa postaje kartica).

### #2 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Ljekar ordinaira zatvoreno fabričko pakovanje od pet ampula, bez dijeljenja na pojedinačne doze. Kako glasi subscriptio?
**Odgovor v2:** **Da scatulam originalem (a 5 ampullas) No I.** Oznaka originalem znači da farmacija izdaje fabričko pakovanje u cjelini, a ne pojedinačne ampule.

### #3 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Tokom lokalne anestezije lidokainu se dodaje adrenalin. Koji je glavni razlog?
**Odgovor v2:** **Vazokonstrikcija koja produžava djelovanje lidokaina i smanjuje krvarenje.** Lokalno suženje krvnih sudova usporava odnošenje lijeka i sistemsku apsorpciju.

### #5 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Ordiniran je gotov 10% infuzioni rastvor glukoze, 500 mL, u fabričkoj flaši. Kako glasi recept?
**Odgovor v2:** **Rp. Glukoza infuzioni rastvor 10% 500,0; Da lagenam originalem No I (unam); S. Ad manum medici.** Glukoza (ne fruktoza) iz fabričke boce izdaje se kao gotov proizvod u originalnom pakovanju.

### #6 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Izračunajte dozu penicilina za dijete od 2 godine po formuli za uzrast ako je doza za odraslu osobu 1.600.000 IJ.
**Odgovor v2:** **≈228.571 IJ.** Formula je 1.600.000 × 2/(2+12).
**Dodatna kartica (Clark):** Pitanje v2: Izračunajte dozu penicilina po Clarkovoj formuli za dijete teško 12 kg ako je doza za odraslu osobu 1.600.000 IJ. Odgovor v2: **≈274.286 IJ po izvornoj udžbeničkoj varijanti.** Težinska formula dijeli masu djeteta standardnom masom odrasle osobe (varijantu provjeriti u udžbeniku).

### #9 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Kod dugotrajne mitralne stenoze u plućima se vide makrofagi opterećeni hemosiderinom. Šta njihov nalaz pokazuje o trajanju bolesti?
**Odgovor v2:** **Hroničnu plućnu kongestiju (ćelije srčane mane).** Dugotrajno povišen pritisak u lijevoj pretkomori izlijeva eritrocite čije ostatke, kao hemosiderin, fagocitiraju alveolarni makrofazi — znak hronične insuficijencije lijeve polovine srca.

### #10 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Histološki nalaz: tumor glatkog mišića s izrazitom atipijom i mitotskom aktivnošću, brzo raste i metastazira. Koja je dijagnoza?
**Odgovor v2:** **Leiomiosarkom.** To je maligni tumor glatkog mišića, za razliku od benignih papiloma i fibroma bez atipije i metastaza.
**Dodatna kartica (adenokarcinom):** Pitanje v2: Tumor žljezdanog epitela invadira stromu i metastazira limfogeno. Koji je tip malignog epitelnog tumora? Odgovor v2: **Adenokarcinom.** Maligni epitelni tumor žljezdanog podrijetla koji invadira stromu i metastazira.
**Dodatna kartica (sarkom):** Pitanje v2: Maligni tumor mezenhimalnog podrijetla ne pokazuje epitelnu diferencijaciju. Koja je opća skupina tumora? Odgovor v2: **Sarkom.** Maligni tumor vezivnog, odnosno mezenhimalnog tkiva bez epitelnih karakteristika.
**Dodatna kartica (fibrom):** Pitanje v2: Benigni tumor vezivnog tkiva bez atipije i invazije raste na koži. Koja je dijagnoza? Odgovor v2: **Fibrom.** Benigna proliferacija fibroblasta i kolagena bez atipije, invazije i metastaza.

### #12 — UNAPRIJEDI OKEJ

**Pitanje v2:** Nakon uboda insekta javljaju se crvenilo, otok i svrbež. Koji medijator najčešće uzrokuje vazodilataciju i povećanu propustljivost?
**Odgovor v2:** **Histamin.** On širi postkapilarne venule i otvara spojeve endotela, pa plazma izlazi u tkivo.

### #13 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Nakon resekcije dijela jetre preostalo tkivo naraste do prvobitne mase. Koji tip fiziološke hiperplazije je u pitanju?
**Odgovor v2:** **Kompenzatorna hiperplazija.** Tkivo nadoknađuje izgubljenu masu pojačanom proliferacijom preostalih ćelija.
**Dodatna kartica (hormonska):** Pitanje v2: Pod uticajem estrogena endometrijum ciklično proliferira prije ovulacije. Koji tip fiziološke hiperplazije je u pitanju? Odgovor v2: **Hormonska hiperplazija.** Hormonski podražaj fiziološki povećava broj ćelijskih dioba u ciljnom tkivu.
**Dodatna kartica (HPV):** Pitanje v2: Na prstu raste bradavica s proliferacijom pločastoslojevitog epitela i koilocitima. Koji je najčešći uzročnik? Odgovor v2: **Humani papiloma virus (HPV).** Citopatski učinak HPV-a u keratinocitima uzrokuje hiperplaziju pločastoslojevitog epitela bradavice.
**Dodatna kartica (srce):** Pitanje v2: Kod dugogodišnje hipertenzije kardiomiociti se povećavaju, ali se ne dijele. Koji adaptivni proces nastaje? Odgovor v2: **Hipertrofija.** Postmitotski kardiomiociti rastu u volumenu pod povećanim pritiskom, a ne hiperplazijom.

### #14 — ISPRAVI ALTERNATIVU

**Pitanje v2:** U kasnoj fazi cijeljenja ožiljak sve više jača, a razgradnja matriksa MMP-ovima slabi. Koji proces tada dominira?
**Odgovor v2:** **Sinteza i ukrštanje kolagena nadmašuju njegovu razgradnju.** Stabilizovana kolagena vlakna povećavaju zateznu čvrstoću ožiljka.

### #15 — UNAPRIJEDI OKEJ

**Pitanje v2:** Kod akutne upale proteini plazme izlaze kroz razmaknute spojeve venula, a endotel nije oštećen. Koji mehanizam povećava propustljivost?
**Odgovor v2:** **Kontrakcija endotelnih ćelija postkapilarnih venula.** Retrakcija ćelija otvara interendotelne spojeve i propušta plazmatske proteine.
**Dodatne kartice (naslovi):** (1) trauma/opekotina — direktno oštećenje endotela; (2) leukocitima posredovano oštećenje endotela kod teške upale.

### #16 — UNAPRIJEDI OKEJ

**Pitanje v2:** Tumor kože nastao nakon dugog izlaganja suncu nosi mutacije tipične za pirimidinske dimere u DNK. Koje zračenje ih uzrokuje?
**Odgovor v2:** **Ultraljubičasto (UV) zračenje.** Ono stvara pirimidinske (timinske) dimere koji bez popravke postaju tačkaste mutacije.
**Dodatna kartica (jonizujuće):** Pitanje v2: Radioterapija je kod bolesnika prethodila leukemiji s translokacijama u tumorskim ćelijama. Koje zračenje uzrokuje ovakve prekide i preuređenja DNK? Odgovor v2: **Jonizujuće zračenje.** Izaziva dvolančane prekide, delecije i translokacije hromozoma.

### #17 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik ima slabo diferentovan tumor s udaljenim metastazama u trenutku dijagnoze. Kakvu prognozu očekujete?
**Odgovor v2:** **Lošu prognozu.** Slaba diferencijacija i uznapredovali stadijum povezani su s bržim rastom, metastazama i kraćim preživljenjem.

### #18 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Dijete ima tumor srca; ćelije su bogate glikogenom i imaju produžetke poput paukove mreže. Koji tumor je u pitanju?
**Odgovor v2:** **Rabdomiom.** Benigni tumor poprečnoprugastog mišića koji u srcu može izazvati opstrukciju i aritmije bez metastaza.
**Dodatna kartica (perikard):** Pitanje v2: Bolesnik u terminalnoj bubrežnoj insuficijenciji ima fibrinozni izliv i trenje perikarda. Koji uzrok najvjerovatnije objašnjava perikarditis? Odgovor v2: **Uremija.** Nakupljanje uremijskih toksina uzrokuje fibrinozni uremijski perikarditis.
**Dodatna kartica (metastaze):** Pitanje v2: Bolesnik s uznapredovalim karcinomom pluća ima višestruke mase u perikardu. Koji je najčešći tip tumora srca? Odgovor v2: **Metastatski tumori.** Srce češće zahvataju metastaze nego primarni tumori.

### #19 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Mladić iskašljava krv i ima brzo progresivni glomerulonefritis; IgG je linearno vezan za glomerulnu bazalnu membranu. Koja antitijela su odgovorna?
**Odgovor v2:** **Anti-GBM antitijela na kolagen IV.** Isti kolagen u alveolarnoj i glomerulnoj bazalnoj membrani objašnjava istovremeno zahvatanje pluća i bubrega.
**Dodatna kartica (Pancoast):** Pitanje v2: Tumor vrha pluća razara rebra i izaziva Hornerov sindrom. Koji je eponimski naziv ovog tumora? Odgovor v2: **Pancoastov (superiorni sulkus) tumor.** Apikalna lokalizacija objašnjava bol u ramenu i Hornerov sindrom.
**Dodatna kartica (lepidni):** Pitanje v2: Tumor pluća raste uz alveolarske zidove, a da ne invadira stromu. Koji tip rasta je u pitanju? Odgovor v2: **Lepidni (ranije bronhioalveolarni) karcinom.** Tumorske ćelije oblažu alveole bez invazije strome, što ga razlikuje od invazivnog adenokarcinoma.

### #20 — UNAPRIJEDI OKEJ

**Pitanje v2:** U fulminantnoj meningokoknoj sepsi s DIC-om nastaje obostrano hemoragično razaranje kore nadbubrega. Kakva insuficijencija nastaje?
**Odgovor v2:** **Akutna insuficijencija kore nadbubrega.** Nagla destrukcija žlijezda u Waterhouse-Friderichsenovom sindromu uzrokuje adrenalnu krizu i šok.

### #21 — UNAPRIJEDI OKEJ

**Pitanje v2:** Natašte se javlja znojenje i konfuzija, a tegobe nestaju uzimanjem glukoze; inzulin je neprimjereno povišen. Koja je najvjerovatnija dijagnoza?
**Odgovor v2:** **Insulinom.** To je najčešći funkcionalni neuroendokrini tumor pankreasa i uzrokuje hipoglikemiju natašte autonomnim lučenjem inzulina.

### #22 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Biopsija bubrega pokazuje hijalino zadebljanje aferentne i eferentne arteriole i nodularnu glomerulosklerozu. Koja bolest se tako razlikuje od hipertenzivne nefroskleroze?
**Odgovor v2:** **Dijabetesna nefropatija.** Hijalina arterioloskleroza zahvata obje arteriole, a nodulusi su Kimmelstiel-Wilsonovi.

### #23 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Dijete ima tešku intelektualnu ometenost i epilepsiju; snimak pokazuje gladak mozak bez vijuga. Koji poremećaj neuronske migracije je u pitanju?
**Odgovor v2:** **Lizencefalija.** Izostanak neuronske migracije i girifikacije ostavlja zadebljan, loše organizovan korteks.

### #24 — UNAPRIJEDI OKEJ

**Pitanje v2:** Biopsija ljuskave erupcije pokazuje neutrofilne mikroapsese u rožnatom sloju (Munro) i gubitak granuloznog sloja. Koja je dijagnoza?
**Odgovor v2:** **Psorijaza.** Uz Munroove mikroapsese nalaze se i Kogojove pustule u stratum spinosum, uz izostanak granuloznog sloja.

### #25 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik ima tremor u mirovanju, rigidnost i bradikineziju; obdukcijom se vidi bljeđa supstancija nigra. Koje oboljenje objašnjava nalaz?
**Odgovor v2:** **Parkinsonova bolest.** Dopaminski neuroni supstancije nigre propadaju, a Lewyjeva tjelešca se nakupljaju u preživjelim ćelijama.

### #26 — UNAPRIJEDI OKEJ

**Pitanje v2:** Histologija tumora mozga pokazuje nekrozu s pseudopalisadama jedara i proliferaciju endotela malih krvnih sudova. Koja je dijagnoza?
**Odgovor v2:** **Glioblastom (gradus IV).** Nekroza s pseudopalisadizacijom i mikrovaskularna proliferacija razlikuju ga od astrocitoma nižeg gradusa.

### #28 — UNAPRIJEDI OKEJ

**Pitanje v2:** Žena ima malarni osip, artritis, proteinuriju i sterilne verrukozne vegetacije na mitralnom zalistku. Koja je dijagnoza?
**Odgovor v2:** **Sistemski lupus eritematodes.** Libman-Saksov sterilni endokarditis uz multisistemski autoimuni nalaz razlikuje ga od infektivnog endokarditisa.

### #29 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Na prstu bradavica s proliferacijom skvamoznog epitela nad fibrovasularnom drškom i koilocitima nakon HPV inokulacije. Koja je dijagnoza?
**Odgovor v2:** **Papilom (bradavica).** Uredna diferencijacija bez invazije i atipije, uz HPV koilocitozu, označava benignu epitelnu proliferaciju.

### #30 — UNAPRIJEDI OKEJ

**Pitanje v2:** Ćelija se skuplja, citoplazma je intenzivno acidofilna, jedro fragmentira, a upale nema. Koji tip ćelijske smrti je u pitanju?
**Odgovor v2:** **Apoptoza.** Kondenzacija i fragmentacija jedra uz apoptotska tjelešca odvijaju se bez upalnog odgovora, za razliku od nekroze.

### #31 — UNAPRIJEDI OKEJ

**Pitanje v2:** U granulomu ćelije obilne eozinofilne citoplazme liče na epitel, a nisu epitelne. Odakle potiču?
**Odgovor v2:** **Aktivirani makrofazi.** U granulomu makrofazi poprimaju epiteloidni izgled aktivacijom, bez pravog epitelnog podrijetla.

### #32 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Kod hroničnog GERB-a donji jednjak oblaže cilindrični žljezdani umjesto pločastoslojevitog epitela. Koji adaptivni proces je u pitanju?
**Odgovor v2:** **Metaplazija (Barrettov jednjak).** Otporniji cilindrični epitel zamjenjuje skvamozni zbog kiselog refluksa, ali je prekancerozan za adenokarcinom.

### #33 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Bolesnik s uznapredovalim karcinomom pankreasa gubi mišićnu masu i apetit uprkos ishrani. Koji sindrom to objašnjava?
**Odgovor v2:** **Kaheksija posredovana citokinima (TNF, IL-1, IL-6).** Citokini pokreću katabolizam mišića i masti koji se ne može popraviti samom ishranom, za razliku od gladovanja.

### #34 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Starije hematopoetske matične ćelije sve slabije se obnavljaju, a ćelije su u senescenciji. Koji inhibitor ciklusa nakupljanjem zaustavlja ćeliju u G1?
**Odgovor v2:** **p16 (INK4a).** Inhibicijom CDK4/6 on sprečava fosforilaciju Rb-a i drži ćeliju u G1 senescenciji.

### #35 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Sedmicama nakon ogreba mačke dijete ima bolan aksilarni limfni čvor; biopsija pokazuje zvjezdaste mikroapscese. Koji je uzročnik?
**Odgovor v2:** **Bartonella henselae.** Limfadenitis mačjeg ogreba obično je samoograničavajući i prolazi bez liječenja.

### #36 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Kod porodične hiperholesterolemije na tetivama šake nastaju žućkasti čvorići puni holesterolom opterećenih makrofaga. Šta su te lezije?
**Odgovor v2:** **Ksantomi.** Makrofazi kože i tetiva deponuju LDL-holesterol iz povišene plazmatske koncentracije.

### #38 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Na kraju lutealne faze progesteron naglo pada i neposredno nakon toga nastupa menstrualno krvarenje. Koji događaj u endometrijumu pokreće ljuštenje?
**Odgovor v2:** **Kontrakcija spiralnih arterija s ishemijom i nekrozom funkcionalnog sloja.** Ishemija funkcionalnog sloja dovodi do njegovog ljuštenja i krvarenja.

### #39 — UNAPRIJEDI OKEJ

**Pitanje v2:** Zid arterije kod vaskulitisa pokazuje nekrotični materijal s fibrinom i depozitima imunskih kompleksa. Koji tip nekroze je u pitanju?
**Odgovor v2:** **Fibrinoidna nekroza.** Fibrin i imunski kompleksi u zidu krvne žile daju homogeno eozinofilni, fibrinoidni izgled.

### #41 — UNAPRIJEDI OKEJ

**Pitanje v2:** Krvna slika bolesnika s makrocitnom anemijom pokazuje hipersegmentirane neutrofile. Koja anemija je u pitanju?
**Odgovor v2:** **Megaloblastna anemija (nedostatak B12/folata).** Hipersegmentirani neutrofili najraniji su periferni hematološki znak poremećene sinteze DNK.

### #43 — UNAPRIJEDI OKEJ

**Pitanje v2:** Somatske ćelije telomere skraćuju pri svakoj diobi, ali jedna loza dužinu telomera potpuno obnavlja kroz generacije. Koje su to ćelije?
**Odgovor v2:** **Germinativne (zametne) ćelije.** Puna aktivnost telomeraze u njima u potpunosti obnavlja telomere svake generacije.

### #45 — UNAPRIJEDI OKEJ

**Pitanje v2:** Kod klonalne plazma-ćelijske bolesti amiloid se taloži od lakih lanaca imunoglobulina. Koji tip amiloida je u pitanju?
**Odgovor v2:** **AL amiloid.** Za razliku od ATTR-a, AL amiloid nastaje od monoklonskih lakih lanaca plazma-ćelija.

### #46 — UNAPRIJEDI OKEJ

**Pitanje v2:** Kod hroničnog simetričnog artritisa hipertrofični sinovijum invadira hrskavicu i erodira kost. Koje oboljenje uzrokuje ovaj panus?
**Odgovor v2:** **Reumatoidni artritis.** Panus je hiperplastični upaljeni sinovijum koji razara zglobnu hrskavicu i subhondralnu kost.

### #47 — UNAPRIJEDI OKEJ

**Pitanje v2:** Citotoksična ćelija perforinom stvara pore u ciljnoj ćeliji i granzimima pokreće apoptozu. Koje efektorske ćelije nose ove granule?
**Odgovor v2:** **CD8 citotoksični T limfociti i NK ćelije.** Perforin stvara pore kroz koje granzimi ulaze i aktiviraju kaspaze u ciljnoj ćeliji.

### #48 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Novorođenče: u zidu želuca nađeno je normalno tkivo pankreasa, bez neoplazije i bez simptoma. Koja je anomalija u pitanju?
**Odgovor v2:** **Horistom.** Tkivo je normalno, a abnormalna je samo lokacija, za razliku od teratoma s tkivima više klicinih listova stranim tom mjestu.

### #49 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik s uznapredovalim HIV-om ima ljubičaste kožne i oralne lezije od vaskularne proliferacije potvrđene HHV-8. Koji tumor je u pitanju?
**Odgovor v2:** **Kapošijev sarkom.** HHV-8 pokreće vaskularnu proliferaciju vretenastih ćelija koja probija kožu i sluznice kod teške imunosupresije.
**Dodatna kartica (NHL):** Pitanje v2: HIV bolesnik ima brzorastući EBV-pozitivan B-limfom CNS-a. Koji AIDS-povezani tumor je u pitanju? Odgovor v2: **Non-Hodgkinov limfom.** EBV-povezani B-limfom nastaje u uslovima teške imunosupresije kod HIV-a.
**Dodatna kartica (cervikalni):** Pitanje v2: HIV bolesnica ima invazivni karcinom grlića materice uz HPV. Koja AIDS-definitivna malignost je u pitanju? Odgovor v2: **Invazivni karcinom grlića materice.** Perzistentna HPV infekcija uz imunosupresiju ubrzava cervikalnu kancerogenezu.

### #50 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnica sa zadebljalom kožom i Raynaudom ima biopsijski zbijen kolagen dermisa, gubitak adneksa i zadebljane dermalne arteriole. Koja je dijagnoza?
**Odgovor v2:** **Sistemska skleroza (sklerodermija).** Fibroza dermisa uz atrofiju adneksa i zadebljanje stijenki malih sudova histološki je korelat bolesti.

### #51 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnica ima gušavost, protruziju očiju i gubitak težine; antitijela stimuliraju TSH receptor. Koja je dijagnoza?
**Odgovor v2:** **Gravesova bolest.** Stimulirajuća antitijela na TSH receptor neprekidno aktiviraju štitnjaču i dovode do hipertireoze i orbitopatije.
**Dodatna kartica (mijastenija):** Pitanje v2: Bolesnik ima ptozu i slabost koja se pojačava umorom; antitijela blokiraju acetilholinske receptore. Koja je dijagnoza? Odgovor v2: **Mijastenija gravis.** Antitijela na AChR oštećuju neuromišićni spoj i uzrokuju zamorljivu slabost.

### #52 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Dijete od 3 godine ima abdominalnu masu i hematuriju; tumor sadrži blastem, epitelne tubule i stromu. Koji tumor je u pitanju?
**Odgovor v2:** **Wilmsov tumor (nefroblastom).** To je embrionalni mješoviti tumor bubrega s blastemalnom, epitelnom i stromalnom komponentom.
**Dodatna kartica (pleomorfni adenom):** Pitanje v2: Bezbolna masa parotidne žlijezde dvofazne građe: epitel i hondromiksoidna stroma. Koji je klasični mješoviti tumor? Odgovor v2: **Pleomorfni adenom.** Histološki miješa epitelne otočiće s hondromiksoidnom stromom, po čemu je klasičan mješoviti tumor pljuvačnih žlijezda.

### #53 — UNAPRIJEDI OKEJ

**Pitanje v2:** Pacijentima s hroničnim atrofičnim gastritisom, ulceroznim kolitisom i cirozom jetre planira se nadzor. Zašto sva tri stanja nose rizik karcinoma?
**Odgovor v2:** **Hronični atrofični gastritis, ulcerozni kolitis i ciroza jetre** — dugotrajna upala i regenerativni ciklusi povećavaju šansu mutacija.

### #54 — UNAPRIJEDI OKEJ

**Pitanje v2:** GERB uzrokuje zamjenu skvamoznog epitela jednjaka cilindričnim. Zašto ova metaplazija povećava rizik adenokarcinoma?
**Odgovor v2:** **Metaplazija, uz hiperplaziju** — povećava proliferacijski bazen u tkivu izloženom hroničnoj iritaciji.

### #55 — UNAPRIJEDI OKEJ

**Pitanje v2:** U infarktu miokarda vide se bubrenje ćelija, prekid membrane i fragmentirana jedra. Koji tip ćelijske smrti je prisutan i zašto nije apoptoza?
**Odgovor v2:** **Nekroza** — bubrenje, prekid membrane te piknoza, karioreksa i karioliza odražavaju ireverzibilno oštećenje.

### #56 — UNAPRIJEDI OKEJ

**Pitanje v2:** Blijedi infarkt slezene danima zadržava obris tkiva, a moždani postaje tečan. Koja nekroza objašnjava razliku?
**Odgovor v2:** **Koagulaciona nekroza u solidnim organima osim mozga** — denaturisani proteini čuvaju tkivnu arhitektoniku nekoliko dana.

### #57 — UNAPRIJEDI OKEJ

**Pitanje v2:** U parafinskom rezu lipid se ispira tokom obrade, pa rutinsko bojenje podbacuje. Koja bojenja na smrznutom rezu prikazuju mast?
**Odgovor v2:** **Oil Red O i Sudan IV** — na smrznutom rezu lipid ostaje očuvan u kapljicama.

### #58 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik s hiperparatireoidizmom ima kalcifikate u plućima i želucu, iako tkivo nije oštećeno. Koji tip kalcifikacije i zašto nastaje?
**Odgovor v2:** **Metastatska kalcifikacija** — hiperkalcemija (npr. intoksikacija vitaminom D) taloži kalcij u normalnim tkivima.

### #59 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Novorođenče s cijanozom ima VSD i stenozu plućne arterije, a srce je oblika čizme. Koja anomalija leži nad VSD-om i prima krv iz obje komore?
**Odgovor v2:** **Prejahana aorta** — sjedi nad VSD-om pa prima i desnokomornu, deoksigenisanu krv.

### #60 — ISPRAVI ALTERNATIVU

**Pitanje v2:**
1. Odrasla osoba ima hepatosplenomegaliju, anemiju, koštane bolove i makrofage s naboranom citoplazmom punom glukocerebrozida. Nedostatak kojeg enzima uzrokuje nalaz?
2. Dijete ima grube crte lica, hepatosplenomegaliju i koštane deformitete zbog nakupljanja glikozaminoglikana. Koja je bolest lizozomskog nakupljanja i koji se supstrat nakuplja?
**Odgovor v2:**
1. **Beta-glukocerebrozidaza — Gaucherova bolest** — nakupljeni glukocerebrozid puni makrofage „izgužvane“ citoplazme.
2. **Mukopolisaharidoza** — manjak enzima za razgradnju glikozaminoglikana (heparan- i dermatan-sulfat kod Hurlerovog tipa).

### #61 — UNAPRIJEDI OKEJ

**Pitanje v2:** Rudar uglja ima crna pluća s makrofagima punim crnog pigmenta. Koji pigment se nakuplja i po čemu se razlikuje od hemosiderina?
**Odgovor v2:** **Ugljena prašina — antrakoza** — egzogeni crni pigment u alveolarnim makrofagima, za razliku od endogenog željeza.

### #62 — UNAPRIJEDI OKEJ

**Pitanje v2:** Nakon oštećenja DNK ćelija pojača p53, ali apoptoza izostaje zbog visokog BCL2. Zašto BCL2 nadjača signal?
**Odgovor v2:** **BCL2 blokira mitohondrijsku permeabilizaciju** — p53 je proapoptotski, ali višak BCL2 sprječava izlazak citokroma c.

### #63 — UNAPRIJEDI OKEJ

**Pitanje v2:** Biopsija pokazuje oštro ograničen tumor uniformnih ćelija nalik žlijezdi porijekla, bez pleomorfizma i invazije. Kakva je diferencijacija?
**Odgovor v2:** **Dobro diferencirane tumorske ćelije** — nalik matičnom tkivu, bez anaplazije.

### #64 — UNAPRIJEDI OKEJ

**Pitanje v2:** Netaknut endotel sprječava trombozu, a ogoljen zid odmah privlači trombocite. Koji učinak endotela na trombocite izostane nakon oštećenja?
**Odgovor v2:** **Inhibicija agregacije trombocita** — endotelni NO i prostaciklin koče aktivaciju trombocita na intaktnoj površini.

### #65 — UNAPRIJEDI OKEJ

**Pitanje v2:** Nakon resekcije jetra nadoknadi masu istim hepatocitima, a srce nakon infarkta ožiljak. Šta je regeneracija nasuprot reparaciji ožiljkom?
**Odgovor v2:** **Regeneracija** — oštećeno tkivo zamjenjuje isto tkivo i obnavlja arhitekturu, a ne ožiljak.

### #66 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Kod aneurizme trbušne aorte promjer brzo raste, a zid sve tanji. Zašto rizik rupture raste više od porasta krvnog pritiska?
**Odgovor v2:** **Napetost zida po Laplaceovu zakonu** — raste s promjerom i pritiskom, a zid istovremeno tanji.

### #67 — ISPRAVI ALTERNATIVU

**Pitanje v2:**
1. Muškarac s dugotrajnim gastritisom ima atrofične žlijezde i intestinalnu metaplaziju. Koji uzročnik povećava rizik adenokarcinoma i kako?
2. Tumor želuca najčešće nastaje u njegovom distalnom dijelu. Koja lokalizacija se navodi kao najčešća?
**Odgovor v2:**
1. **H. pylori** — hronični gastritis s atrofijom i intestinalnom metaplazijom vodi u adenokarcinom.
2. **Antrum i pilorus** — distalni dio želuca je najčešće sjedište karcinoma.
(Lead integracija: Krukenbergova pod-kartica izbačena kao zaseban unos — isti diskriminator, bilateralni tumori jajnika s ćelijama pečatnog prstena iz želuca, zadržan je i ispravljen kod #254; ruta širenja je PROVJERI ČINJENICU, pa se ne testira kao utvrđena činjenica.)

### #68 — ISPRAVI ALTERNATIVU

**Pitanje v2:**
1. Bolesnik ima „popločanu“ sluznicu od usta do anusa, fistule i gubitak težine. Koja bolest i koji obrazac zahvata je razlikuje?
2. Bolesnik ima pigmentaciju usana i polipe s hamartomskim, arborizirajućim vezivom i glatkom muskulaturom. Koji sindrom i zašto polip nije adenom?
3. U porodici s ulceroznim kolitisom traži se genska predispozicija iz izvorne kartice. S kojom HLA grupom je povezana?
**Odgovor v2:**
1. **Crohnova bolest** — transmuralna, segmentalna, bilo gdje u probavnoj cijevi.
2. **Peutz-Jeghersov sindrom** — polipi su hamartomski (arborizirajuća glatka muskulatura), a ne neoplastični adenomi.
3. **HLA-DRB1** — genska predispozicija za ulcerozni kolitis, ne dijagnostički marker.

### #69 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Žena od 65 godina ima sporo rastuću, dobro ograničenu, želatinoznu masu dojke bogatu sluzi. Koji karcinom oponaša fibroadenom?
**Odgovor v2:** **Koloidni (mucinozni) karcinom** — rijedak tip s jezerima sluzi i relativno dobrom prognozom.

### #70 — UNAPRIJEDI OKEJ

**Pitanje v2:** Feohromocitom izgleda benigno, bez invazije, ali stvara metastaze u kosti i jetri. Zašto se proglašava malignim?
**Odgovor v2:** **Prisutnost metastaza** — histologija ne razlikuje benigni od malignog feohromocitoma.

### #71 — UNAPRIJEDI OKEJ

**Pitanje v2:** Porodica ima medularni karcinom štitaste žlijezde, feohromocitom i hiperparatireoidizam. Koji sindrom povezuje ove tumore?
**Odgovor v2:** **MEN 2** — štitasta žlijezda (medularni karcinom), medula nadbubrežne i paratireoidea kao posljedica aktivirajuće RET mutacije.

### #72 — UNAPRIJEDI OKEJ

**Pitanje v2:** Odrasla osoba s celijakijom ima steatoreju, nizak vitamin D i generalizovanu osteopeniju. Koji gastrointestinalni mehanizam gubi kost?
**Odgovor v2:** **Malapsorpcija kalcija i vitamina D** — uz sekundarni hiperparatireoidizam; malnutricija i insuficijencija jetre djeluju istim korijenom.

### #73 — UNAPRIJEDI OKEJ

**Pitanje v2:** Stariji bolesnik s Pagetovom bolešću dobije destruktivnu leziju karlice i bol. Koji sekundarni tumor je vjerojatan i gdje se često javlja?
**Odgovor v2:** **Sekundarni osteosarkom — pelvis, femur i humerus** — nastaje na prethodno promijenjenoj kosti (Paget, zračenje), a ne u metafizama adolescenata. Provjeriti listu lokalizacija prema izvornom udžbeniku.

### #74 — UNAPRIJEDI OKEJ

**Pitanje v2:** Na potkoljenici je čvrst kožni čvorić koji se pri štipkanju uvlači (dimple znak). Koja benigna lezija i kako se uklanja?
**Odgovor v2:** **Dermatofibrom** — dobro ograničen benigni fibrohistiocitni čvorić dermisa; simptomatska lezija se liječi ekscizijom.

### #75 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Biopsija A pokazuje izolovane diskeratozne ćelije bez atipije; biopsija B dodatno poremećeno sazrijevanje i atipiju. Šta razlikuje beningnu od preinvazivne lezije?
**Odgovor v2:** **Izolovana diskeratoza bez atipije je benigna** — uz poremećeno sazrijevanje i atipiju dio je intraepitelne neoplazije (CIS).

### #76 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Sat nakon gram-negativne sepse nastupa hipotenzija prije porasta IL-6. Koji citokin prvi pokreće vazodilataciju i permeabilnost?
**Odgovor v2:** **TNF-alfa** — aktivira endotel i iNOS te povećava permeabilnost, pa je rani medijator septičnog šoka.

### #77 — UNAPRIJEDI OKEJ

**Pitanje v2:** Embolus začepi arteriju slezene ili bubrega i nastane blijedi, klinasti infarkt. Zašto je infarkt bijeli, a ne hemoragičan?
**Odgovor v2:** **Bijeli infarkti slezene, bubrega i miokarda** — gusto tkivo s end-arterijom i bez kolateralnog priliva krvi. Provjeriti uključuje li izvorni udžbenik i miokard.

### #78 — UNAPRIJEDI OKEJ

**Pitanje v2:** Karcinom je probio bazalnu membranu i ćelije se šire u stromu i limfne sudove. Koji pojam opisuje ovaj rast?
**Odgovor v2:** **Infiltracija (invazija) tumora** — proboj u dublje strukture i okolne organe, za razliku od in situ lezije ograničene bazalnom membranom.

### #80 — UNAPRIJEDI OKEJ

**Pitanje v2:** Makrofagi u rani luče PDGF i TGF-beta na fibroblaste. Koji učinak na kolagen pokreće zarastanje?
**Odgovor v2:** **PDGF i TGF-beta** — stimuliraju proliferaciju fibroblasta i sintezu kolagena u granulacijskom tkivu.

### #81 — UNAPRIJEDI OKEJ

**Pitanje v2:** Gel intersticijuma pruža otpor kompresiji i omogućuje difuziju. Koje komponente grade ovaj matriks?
**Odgovor v2:** **Proteoglikani, elastin i hijaluronan** — gelasta osnovna supstanca intersticijuma. Provjeriti navodi li udžbenik i kolagen kao obavezan sastojak.

### #82 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Pacijent sa skvamoznim karcinomom pluća ima hiperkalcemiju i nizak PTH, bez koštanih metastaza. Koji mehanizam uzrokuje hiperkalcemiju?
**Odgovor v2:** **Humoralna hiperkalcemija od PTHrP** — tumor luči PTHrP koji oponaša PTH u kostima i bubregu.

### #83 — UNAPRIJEDI OKEJ

**Pitanje v2:** Dijete nakon ogreba mačke dobije uvećan limfni čvor; biopsija pokazuje granulom sa zvjezdastim supurativnim središtem. Koja bolest i uzročnik?
**Odgovor v2:** **Bolest mačjeg ogreba — Bartonella henselae** — granulomi sa zvjezdastim (stelatnim) apscesima u limfnom čvoru.

### #84 — UNAPRIJEDI OKEJ

**Pitanje v2:** Vakcina za melanom gađa antigene izražene u tumoru i testisu, ali ne u zdravim tkivima. Koji sopstveni antigeni i zašto su privlačni?
**Odgovor v2:** **MAGE i BAGE (cancer-testis antigeni)** — izraženi u tumoru i imunološki privilegovanom testisu, pa su pogodne mete imunoterapije.

### #86 — UNAPRIJEDI OKEJ

**Pitanje v2:** Stres ćelije aktivira BH3-only proteine koji neutraliziraju BCL2 i otvaraju mitohondrijsku poru. Koji se članovi navode u gradivu?
**Odgovor v2:** **PUMA, BAD i BID (primjeri iz porodice)** — vežu antiapoptotske BCL2 proteine. Provjeriti očekuje li udžbenik iscrpnu listu ili primjere.

### #88 — UNAPRIJEDI OKEJ

**Pitanje v2:** Stariji muškarac ima aterosklerotsku aneurizmu trbušne aorte; mladić s Marfanom uzlaznu aortu. Koji poremećaji zida uzrokuju aneurizme?
**Odgovor v2:** **Ateroskleroza i cistična degeneracija medije** — ateroskleroza razara intimu i mediju, a fibrilinski defekt kod Marfana slabi samu mediju.

### #89 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik ima kožne čvorove, mononeuritis multipleks i mikroaneurizme bubrežnih arterija, bez pluća i ANCA. Koji nekrotizirajući vaskulitis, uz dvije druge grupe?
**Odgovor v2:** **Poliarteritis nodoza** — zahvata srednje arterije bez pluća i glomerula; druge dvije grupe su granulomatoza s poliangiitisom i mikroskopski poliangiitis.

### #93 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik s desnom srčanom slabosti ima edeme, ascites i bolnu jetru bez plućnog edema. Koji znaci sistemske kongestije se očekuju?
**Odgovor v2:** **Zastoj u sistemskoj venskoj cirkulaciji** — muškatna jetra i zastojna splenomegalija uz ascites i edeme.

### #95 — UNAPRIJEDI OKEJ

**Pitanje v2:** Krupne žućkaste ploče pokrivaju upaljenu sluznicu debelog crijeva nakon antibiotika i sadrže fibrin. Koja vrsta zapaljenja?
**Odgovor v2:** **Fibrinozno (pseudomembranozno) zapaljenje** — fibrinska mreža s nekrotičnim detritusom gradi pseudomembranu.

### #96 — UNAPRIJEDI OKEJ

**Pitanje v2:** Duboka masa natkoljenice ima atipične adipocite i lipoblaste; potkožna masa je meka i uvećana. Koji benigni i maligni tumori masti se razlikuju?
**Odgovor v2:** **Lipom i liposarkom** — lipom je meka, uvećana benigna masa zrelog masnog tkiva; liposarkom je duboka, atipična maligna masa s lipoblastima.

### #97 — UNAPRIJEDI OKEJ

**Pitanje v2:** Dijete ima rekurentne pneumonije, steatoreju i mekonijski ileus zbog gustog sekreta. Koji protein je oštećen i koji organi pate?
**Odgovor v2:** **CFTR hloridni kanal** — gust sekret pogađa pluća, pankreas i debelo crijevo.

### #98 — ISPRAVI ALTERNATIVU

**Pitanje v2:**
1. Crvena topla bolna noga kod celulitisa nasuprot hladnoj cijanotičnoj otečenoj nozi kod srčane slabosti: koji proces je kod koje i zašto?
2. Kod dugotrajne venske kongestije noga postaje smeđa, tvrda i fibrozna. Šta se razvija i zašto?
**Odgovor v2:**
1. **Hiperemija kod celulitisa; kongestija kod srčane slabosti** — arterijski priliv nasuprot poremećenoj venskoj drenaži.
2. **Fibroza zahvaćenog tkiva** — dugotrajna pasivna hiperemija/kongestija završava hroničnim oštećenjem i vlaknastom zamjenom.

### #99 — UNAPRIJEDI OKEJ

**Pitanje v2:** Ekcem nastaje 48 sati nakon kontakta s niklom, bez antitijela, uz T-ćelijski infiltrat. Koji tip preosjetljivosti i koja druga bolest iz gradiva?
**Odgovor v2:** **Tip IV, posredovan T-limfocitima** — kontaktni dermatitis i dijabetes tipa 1 oba su bolesti T-ćelijskog imuniteta.

### #101 — UNAPRIJEDI OKEJ

**Pitanje v2:** Simetrični svrabni plikovi na laktovima i koljenima, granularni IgA u papilama i celijakija. Koja bulozna bolest i po čemu se razlikuje od pemfigusa?
**Odgovor v2:** **Dermatitis herpetiformis** — grupirani, ekskorirani plikovi na ekstenzornim stranama; pemfigus daje mlohave plikove i oralne lezije.

### #102 — UNAPRIJEDI OKEJ

**Pitanje v2:** HIV bolesnik ima ljubičaste vaskularne plakove građene od vretenastih endotelnih ćelija. Koji vaskularni tumor i koje druge iz gradiva poznajete?
**Odgovor v2:** **Kapošijev sarkom** — HHV-8 vaskularni tumor; u istoj porodici su glomus tumor (bolna subungvalna lezija) i hemangioendoteliom.

### #104 — UNAPRIJEDI OKEJ

**Pitanje v2:** Ćelija je izašla iz mitoze i mora udvostručiti DNK prije sljedeće diobe. Koja kontrolna tačka provjerava spremnost prije replikacije?
**Odgovor v2:** **G1 kontrolna tačka (Rb)** — redoslijed ciklusa je G1 → S → G2 → M; G1 tačka provjerava rast i oštećenje DNK prije S faze i replikacije.

### #105 — UNAPRIJEDI OKEJ

**Pitanje v2:** Jetra nakon resekcije regenerira, a srce i mozak nakon infarkta jedva. Koja tkiva su permanentna i zašto ne regeneriraju?
**Odgovor v2:** **Srčano mišićno tkivo i neuroni** — terminalno diferencirane ćelije s ograničenom diobom zamjenjuje ožiljak. Provjeriti uvrštava li udžbenik i skeletni mišić u ovu grupu.

### #106 — UNAPRIJEDI OKEJ

**Pitanje v2:** Dijabetičar na dugotrajnim glukokortikoidima ima ranu koja sporo granulira i lako se otvara — koji unutrašnji faktori ometaju reparaciju?
**Odgovor v2:** **Šećerna bolest i glukokortikoidi** — hiperglikemija oštećuje makrofage i sintezu kolagena, a glukokortikoidi suzbijaju inflamaciju i fibroblastnu proliferaciju.

### #108 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik s anti-GBM antitijelima ima glomerulonefritis i poremećenu glomerularnu filtraciju — koje dvije komponente bazalne membrane održavaju njen skelet i adheziju?
**Odgovor v2:** **Kolagen tip IV i laminin** — mreža kolagena IV daje čvrstoću, a laminin veže ćelije na membranu i održava selektivnu barijeru.

### #109 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik ima periferne edeme i snižene albumine bez srčane insuficijencije — koji mehanizam i koje tri bolesti dovode do edema niskog onkotskog pritiska?
**Odgovor v2:** **Snižen albumin / onkotski pritisak** — gubitak proteina kod nefrotskog sindroma, smanjena sinteza kod difuzne bolesti jetre i nedostatak proteina kod malnutricije ostavljaju tečnost u intersticiju.

### #110 — UNAPRIJEDI OKEJ

**Pitanje v2:** Rana četvrtog dana ima manje neutrofila, uklanja se nekrotični debris i počinju angiogeneza i fibroblasti — koja ćelija koordinira taj prelazak?
**Odgovor v2:** **Makrofagi** — fagocitoziraju debris i luče faktore rasta koji stimulišu endotel, fibroblaste i sintezu kolagena.

### #114 — UNAPRIJEDI OKEJ

**Pitanje v2:** Antitijela se vežu za vlastiti antigen na membrani ili ćelijskoj površini i oštećuju cilj bez taloženja imunih kompleksa — koje bolesti pripadaju tipu II?
**Odgovor v2:** **Goodpastureov sindrom, mijastenija gravis i perniciozna anemija** — IgG protiv bazalne membrane, acetilholinskih receptora ili parijetalnih ćelija/intrinsik faktora oštećuje cilj.

### #115 — UNAPRIJEDI OKEJ

**Pitanje v2:** Dijete ima čvor u plućima građen od zrelog, neorganizovanog tkiva normalnog za to mjesto — šta je ova benigna malformacija, za razliku od horistoma?
**Odgovor v2:** **Hamartom** — zreo autohtoni tkivni sastav je dezorganizovan na mjestu gdje pripada, dok horistom znači normalno tkivo na pogrešnom mjestu.

### #116 — UNAPRIJEDI OKEJ

**Pitanje v2:** Ozračena ćelija s neoštećenim p53 zaustavlja diobu radi popravke DNK, a ako je popravak nemoguć trajno se isključuje ili umire — koji gen izvodi sva tri odgovora?
**Odgovor v2:** **p53** — privremeno zaustavlja ciklus za popravku, trajno vodi u senescenciju i pokreće apoptozu kad je oštećenje nepovratno.

### #118 — UNAPRIJEDI OKEJ

**Pitanje v2:** Dojenče ima meku crvenu vaskularnu prominenciju kože, a drugo bezbolnu cističnu limfnu leziju vrata — koji benigni tumori dominiraju u dječijoj dobi?
**Odgovor v2:** **Hemangiom i limfangiom** — oba su benigni vaskularni tumori dojenčadi, jedan krvnih sudova, drugi limfnih prostora.

### #120 — UNAPRIJEDI OKEJ

**Pitanje v2:** U limfnom čvoru kod tuberkuloze nalazi se amorfna, zrnasta, „sirasta“ centralna masa bez očuvane stanične građe — kojoj vrsti nekroze pripada?
**Odgovor v2:** **Koagulaciona nekroza (kazeozna varijanta)** — pod mikroskopom arhitektura nestaje, a makroskopski izgleda poput sira.

### #121 — UNAPRIJEDI OKEJ

**Pitanje v2:** Na obdukciji je u srcu gladak, staklast, rastegljiv ugrušak koji se ne lijepi za zid i nije trošan — kako zaključuješ da nije nastao prije smrti?
**Odgovor v2:** **Postmortalni koagulum** — nastaje sedimentacijom i koagulacijom bez protoka, pa nema Zahn linija niti adhezije za zid suda.

### #122 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik s hepatosplenomegalijom i koštanom boli ima makrofage s naboranom citoplazmom prepunom glukocerebrozida — koja bolest skladištenja je u pitanju?
**Odgovor v2:** **Gaucherova bolest** — nedostatak glukocerebrozidaze uzrokuje nakupljanje glukocerebrozida u makrofagima retikuloendotelnog sistema.

### #123 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Koja vrsta ćelijske smrti objašnjava bubrenje ćelije, rupturu membrane i inflamaciju okolnog tkiva u infarktu?
**Odgovor v2:** **Nekroza** — ireverzibilno oštećenje s bubrenjem i rupturom oslobađa sadržaj i izaziva inflamaciju, za razliku od apoptotskih tjelešaca bez inflamacije.

### #124 — UNAPRIJEDI OKEJ

**Pitanje v2:** Upaljeni organ je crven, topao, zategnutih kapsula i pojačanog vaskularnog crteža — koji poremećaj perfuzije objašnjava ovaj nalaz, za razliku od venske kongestije?
**Odgovor v2:** **Arterijska hiperemija (mnogokrvnost)** — povećan arterijski dotok širi kapilare i daje toplinu i crvenilo, dok kongestija daje cijanozu i hladnoću.

### #125 — UNAPRIJEDI OKEJ

**Pitanje v2:** Kod plućne embolije infarkt je hemoragičan, a kod miokardnog obično blijed — koji uslovi favorizuju crveni infarkt u plućima?
**Odgovor v2:** **Venska okluzija, dvostruka cirkulacija i prethodna kongestija** — krv iz kolaterala i prethodno kongestiranog tkiva puni nekrotično područje.

### #126 — UNAPRIJEDI OKEJ

**Pitanje v2:** Minutama nakon unosa kikirikija bolesnik dobije urtikariju, bronhospazam i hipotenziju zbog degranulacije mastocita — koje grupe medijatora djeluju u ranoj fazi?
**Odgovor v2:** **Vazoaktivni amini, novonastali lipidni medijatori i citokini** — histamin i leukotrijeni/prostaglandini iz mastocita brzo šire sudove i stežu bronhe.

### #127 — UNAPRIJEDI OKEJ

**Pitanje v2:** U serumskoj bolesti biopsija kože pokazuje fibrinoidnu nekrozu malih sudova, mikrotrombe i ishemiju — čime je uzrokovano ovo oštećenje?
**Odgovor v2:** **Tip III preosjetljivost / taloženje imunih kompleksa** — imunski kompleksi u zidu suda aktiviraju komplement i uzrokuju nekrotizirajući vaskulitis s mikrotrombima.

### #128 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnica sa SLE ima trenje perikarda, šum na srcu i sterilne fibrinske vegetacije na valvulama — koje srčane lezije lupus može dati?
**Odgovor v2:** **Miokarditis, Libman-Sacksov endokarditis i fibrinoidni perikarditis** — imunski kompleksi daju nespecifični mononuklearni infiltrat, sterilne valvularne vegetacije bez bakterija i fibrinozno zapaljenje perikarda.

### #129 — UNAPRIJEDI OKEJ

**Pitanje v2:** Kod reumatoidnog artritisa potkožni čvor na laktu u centru ima nekrozu okruženu palisadnim histiocitima — koja vrsta nekroze je u centru?
**Odgovor v2:** **Fibrinoidna nekroza** — za razliku od kazeozne nekroze tuberkuluma, reumatoidni čvor ima centralnu fibrinoidnu zonu s palisadom makrofaga.

### #130 — UNAPRIJEDI OKEJ

**Pitanje v2:** HIV bolesnik s niskim CD4 razvija ljubičaste kožne lezije i agresivni limfom — koji tumori najčešće prate AIDS?
**Odgovor v2:** **Kapošijev sarkom, Ne-Hočkinov limfom i karcinom grlića materice** — imunodeficijencija dozvoljava onkogene viruse HHV-8, EBV i HPV.

### #131 — UNAPRIJEDI OKEJ

**Pitanje v2:** Biopsija bubrega pokazuje ekstracelularne depozite koji se boje Congo crveno i zelene birefringencije — koja bolest taloži fibrilarne proteine?
**Odgovor v2:** **Amiloidoza** — pogrešno savijeni fibrilarni proteini talože se ekstracelularno sistemski ili lokalizovano i oštećuju više organa.

### #132 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Kolonoskopija pokazuje pedunkularni tubularni adenom i veliki sesilni vilozni adenom — koji polip nosi veći maligni potencijal?
**Odgovor v2:** **Vilozni adenom** — veća površina displastičnog epitela i obično veća veličina povećavaju rizik maligne alteracije.

### #133 — UNAPRIJEDI OKEJ

**Pitanje v2:** Mlad bolesnik ima difuzno zadebljan, rigidan želudac („linitis plastica“) i signet-ring ćelije infiltrativnog rasta — koji karcinom želudca objašnjava sliku?
**Odgovor v2:** **Difuzni karcinom želudca** — gubitak E-kadherina (CDH1) razdvaja ćelije u signet-ring fenotip i omogućava difuznu infiltraciju bez jasne mase.

### #134 — UNAPRIJEDI OKEJ

**Pitanje v2:** Tumor štitnjače luči kalcitonin, ima amiloidnu stromu i javlja se uz MEN2 — od kojih ćelija potiče?
**Odgovor v2:** **Medularni karcinom od parafolikularnih C ćelija** — C ćelije luče kalcitonin, pa tumor daje povišen kalcitonin i amiloidnu stromu.

### #135 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Dugogodišnji dijabetičar na fundusu ima mikroaneurizme, tačkasta krvarenja i tvrde eksudate bez novih sudova — u kojoj je fazi dijabetesne retinopatije?
**Odgovor v2:** **Neproliferativna retinopatija** — zadebljanje bazalne membrane i gubitak pericita stvaraju mikroaneurizme i curenje, dok ishemija tek kasnije podstiče VEGF i neovaskularizaciju.

### #136 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Adolescent s bolnim otokom femura ima biopsiju malih plavih okruglih ćelija — koji genetički nalaz potvrđuje Ewingov sarkom, a ne neuroblastom?
**Odgovor v2:** **Translokacija t(11;22) EWS-FLI1** — fuzija EWSR1-FLI1 definiše Ewingov sarkom, dok neuroblastom tipično nema ovu translokaciju i može imati Homer-Wrightove rozete. Onion-skin periostalna reakcija i odsustvo osteoida dodatno ga razdvajaju od osteosarkoma (sadržaj spojen iz #247).

### #137 — UNAPRIJEDI OKEJ

**Pitanje v2:** Tumor mozga diferenciran prema astrocitima, oligodendrocitima ili ependimnim ćelijama pripada glijalnim tumorima — koji su tipični oblici?
**Odgovor v2:** **Fibrilarni astrocitom, oligodendrogliom i ependimom** — svaki odražava astrocitnu, oligodendrocitnu ili ependimnu diferencijaciju.

### #138 — UNAPRIJEDI OKEJ

**Pitanje v2:** Novorođenče ima prazan skrotum, a testis se palpira u ingvinalnom kanalu — koji poremećaj spuštanja testisa je u pitanju?
**Odgovor v2:** **Kriptorhizam** — testis zaostaje na putu spuštanja, što oštećuje spermatogenezu i povećava rizik tumora testisa.

### #139 — UNAPRIJEDI OKEJ

**Pitanje v2:** U testisu mladića nalazi se tumor s perivaskularnim papilama i Schiller-Duvalovim tijelima — koji germinalni tumor je u pitanju?
**Odgovor v2:** **Tumor žumanjčane kese (endodermalni sinusni tumor)** — Schiller-Duvalova tijela su glomeruloidne perivaskularne papile i obično prate povišen AFP.

### #140 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Biopsija prostate daje Gleasonov skor 8 (4+4) — šta ovaj skor označava o diferencijaciji i agresivnosti karcinoma?
**Odgovor v2:** **Slabo diferenciran, agresivniji karcinom** — Gleason zbraja dva dominantna histološka obrasca, pa 4+4 vodi liječenje i prognozu.

### #141 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Pacijent ima progresivnu distenziju trbuha i veliku količinu želeastog mucina u peritoneumu — odakle najvjerovatnije potiče pseudomiksom peritoneuma?
**Odgovor v2:** **Mucinozna neoplazma/adenokarcinom slijepog crijeva** — ruptura sije mucin po peritoneumu (jajnici često bivaju sekundarno zahvaćeni), pa pseudomiksom nastaje i bez primarnog tumora jajnika.

### #142 — UNAPRIJEDI OKEJ

**Pitanje v2:** Žena ima tvrdu, „drvenastu“ masu dojke s uvlačenjem kože i bradavice — koji karcinom dojke ima obilnu fibroznu stromu?
**Odgovor v2:** **Skirozni karcinom dojke** — obilna desmoplastična fibrozna stroma daje tvrdoću i retrakciju, za razliku od mekanog fibroadenoma.

### #143 — UNAPRIJEDI OKEJ

**Pitanje v2:** Biopsija štitnjače pokazuje papile, „Orphan Annie“ jedra i lamelarne kalcifikacije — u kojem karcinomu štitnjače se vide psamomska tjelašca?
**Odgovor v2:** **Papilarni karcinom štitnjače** — psamomska tjelašca su lamelarne kalcifikacije u papilama uz nuklearne brazde i optički čista jedra.

### #144 — UNAPRIJEDI OKEJ

**Pitanje v2:** Starija žena ima koštane čvoriće na distalnim interfalangealnim zglobovima, bol u bazi palca i bez sinovitisa malih zglobova šake — koja bolest?
**Odgovor v2:** **Osteoartritis** — Heberdenovi čvorovi su DIP osteofiti OA, dok RA štedi DIP i bazu palca te daje simetrični sinovitis MCP/PIP zglobova.

### #145 — ISPRAVI ALTERNATIVU

**Pitanje v2-A:** Bolesnik s bolešću tankog crijeva razvija anemiju — koji nedostajući nutrijenti u malapsorpciji objašnjavaju anemiju?
**Odgovor v2-A:** **Smanjena apsorpcija željeza, folata i vitamina B12** — bez ovih nutrijenata nema normalne eritropoeze ni sazrijevanja crvenih krvnih ćelija.
**Pitanje v2-B:** Bolesnik s malapsorpcijom masti krvari iz desni i ima produženo protrombinsko vrijeme — zašto dolazi do krvarenja?
**Odgovor v2-B:** **Malapsorpcija vitamina K** — bez vitamina K jetra ne aktivira faktore II, VII, IX i X, pa koagulacija kasni.
**Pitanje v2-C:** Žena s teškom malapsorpcijom gubi težinu i dobije amenoreju — koji sistemski deficit objašnjava izostanak menstruacije?
**Odgovor v2-C:** **Energetski/proteinski deficit** — pothranost suprimira hipotalamusno-hipofizno-ovarijalnu osu i menstruaciju.

### #146 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik ima segmentna „skip“ područja tankog crijeva, transmuralno zapaljenje, fisure i fistule — koja upalna bolest crijeva, za razliku od ulceroznog kolitisa?
**Odgovor v2:** **Kronova bolest** — transmuralno zapaljenje bilo kojeg dijela probavnog trakta daje skip lezije, fisure i fistule, dok ulcerozni kolitis zahvata samo sluznicu kolona kontinuirano.

### #147 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik s dugogodišnjim Helicobacter gastritisom razvije niskostepeni B-limfom koji regredira eradikacijom — gdje u probavnom traktu MALT najčešće nastaje?
**Odgovor v2:** **Želudac** — hronični Helicobacter gastritis stvara stečeno MALT tkivo, pa antigenom stimulirani limfom regresira uklanjanjem infekcije.

### #148 — ISPRAVI ALTERNATIVU

**Pitanje v2-A:** Cirotičar povraća svježu krv iz ezofagealnih varica — kako portna hipertenzija dovodi do krvarenja?
**Odgovor v2-A:** **Kolateralne ezofagealne varice** — povišen portalni pritisak otvara kolaterale čiji tanki zidovi pucaju i krvare.
**Pitanje v2-B:** Cirotičar ima uvećanu slezenu i trombocitopeniju bez druge bolesti slezene — kako portna hipertenzija uzrokuje splenomegaliju?
**Odgovor v2-B:** **Kongestivna splenomegalija** — zastoj portalne krvi puni venozne sinusoide slezene i sekvestrira trombocite.
**Pitanje v2-C:** Cirotičar s portnom hipertenzijom i hipoalbuminemijom nakuplja ascites — kako portalna hipertenzija doprinosi ascitesu?
**Odgovor v2-C:** **Retencija natrija i vode uz hipoalbuminemiju** — snižen onkotski pritisak i portalna kongestija tjeraju tečnost u peritonealnu šupljinu.

### #149 — UNAPRIJEDI OKEJ

**Pitanje v2:** Biopsija jetre pokazuje balonsku degeneraciju hepatocita, holestazu i „pjeskovita“ jedra — koji hepatitis objašnjava ovu histologiju?
**Odgovor v2:** **Virusni hepatitis** — virusna infekcija i imunski odgovor oštećuju hepatocite, pa nastaju balonska degeneracija i holestaza uz promjene jedara.

### #150 — UNAPRIJEDI OKEJ

**Pitanje v2:** Alkoholičar s hroničnim bolom u epigastriju ima steatoreju, a biopsija pankreasa fibrozu i mononuklearno zapaljenje — koji pankreatitis je u pitanju?
**Odgovor v2:** **Hronični pankreatitis** — ponavljano oštećenje acinusa zamjenjuje fibrozom i hroničnim inflamatornim infiltratom, pa nastaje egzokrina insuficijencija.

### #151 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Sporo rastuća bezbolna masa parotidne žlijezde recidivira nakon enukleacije čvora — zašto je enukleacija bila nedovoljna?
**Odgovor v2:** **Pleomorfni adenom s pseudopodijima kroz nepotpunu čahuru** — tumor mješovite epitelne i mezenhimalne građe u miksokondroidnom matriksu ostavlja produžetke u okolini.

### #152 — UNAPRIJEDI OKEJ

**Pitanje v2:** Biopsija bubrega kod hronične hipertenzije i dijabetesa pokazuje zadebljale, hijaline arteriole sa suženim lumenom — gdje se nalazi hijalina arterioskleroza?
**Odgovor v2:** **Benigna nefroskleroza, dijabetesna mikroangiopatija i hronična hipertenzija** — taloženje plazmatskih proteina i matriksa u stijenci arteriole zateže zid i sužava lumen.

### #153 — ISPRAVI ALTERNATIVU

**Pitanje v2-A:** Visok mladić dugih prstiju ima dilatiranu ascendentnu aortu — koji protein medije slabi i predisponira aneurizmu ili disekciju?
**Odgovor v2-A:** **Fibrilin-1** — defekt fibrilina-1 dovodi do cistične medijalne degeneracije i slabljenja aortnog zida.
**Pitanje v2-B:** CT pokazuje intimalni flap i hematom medije aorte uz normalan promjer lumena — mora li disekcija uvijek pratiti dilataciju aorte?
**Odgovor v2-B:** **Ne mora** — intimalna suza može nastati u arteriji normalnog promjera, a hematom razdvaja mediju bez prethodne aneurizme.

### #154 — UNAPRIJEDI OKEJ

**Pitanje v2:** Pušeč s dispnejom ima hiperinflaciju i bačvast grudni koš — koja bolest razara alveolarne zidove i gubi elastični povratak?
**Odgovor v2:** **Emfizem** — trajni gubitak alveolarnih pregrada i elastičnosti uzrokuje proširenje i hiperinflaciju vazdušnih prostora distalno od terminalnih bronhiola.

### #155 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Alergijska astma se 6–8 sati nakon ekspozicije pogoršava s eozinofilnim infiltratom, sluzi i hiperreaktivnošću — koji Th2 medijatori dominiraju kasnom fazom?
**Odgovor v2:** **IL-4, IL-5 i IL-13 (uz TGF-β u remodeliranju)** — IL-5 privlači eozinofile, IL-4/IL-13 podstiču IgE i sluz, a TGF-β gradi fibrozu zida.

### #156 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Pušeč ima bol u ramenu i ulnarnoj strani ruke, ptozu i miozu te destrukciju prvih rebara uz masu apeksa pluća — koji sindrom nastaje?
**Odgovor v2:** **Pancoastov sindrom** — tumor apeksa invadira donji brahijalni pleksus, simpatički lanac i rebra/pršljenove.

### #157 — ISPRAVI ALTERNATIVU

**Pitanje v2-A:** Kod hroničnog pankreatitisa steatoreja i maldigestija nastaju prije dijabetesa — zašto je endokrina funkcija duže očuvana?
**Odgovor v2-A:** **Langerhansova ostrvca su relativno pošteđena** — acinusi propadaju uz fibrozu, dok endokrina ostrvca duže preživljavaju pa insulin kasnije nestaje.
**Pitanje v2-B:** Mladić s ponavljanim pankreatitisom bez alkohola i opstrukcije ima oboljelog oca — šta može biti nasljedna osnova bolesti?
**Odgovor v2-B:** **Nasljedne mutacije predispozicije (PRSS1/SPINK1/CFTR)** — mutacije mijenjaju aktivaciju ili inhibiciju tripsina odnosno duktalnu sekreciju, pa acinus sam sebe probavlja.

### #158 — ISPRAVI ALTERNATIVU

**Pitanje v2:** CT bubrega pokazuje oštro ograničenu masu s makroskopskom mašću, bez kalcijuma — koji benigni mezenhimalni tumor bubrega je najvjerovatniji?
**Odgovor v2:** **Angiomiolipom** — trijada krvnih sudova, glatkih mišića i masti razlikuje ga od svijetloćelijskog karcinoma, fibrom i lipom su rjeđi benigni oblici bez nje, a veće lezije nose rizik krvarenja.

### #159 — UNAPRIJEDI OKEJ

**Pitanje v2:** Nakon operacije i ležanja u bolnici bolesnik razvija trombozu dubokih vena noge — koje Virhovljeve faktore možemo prepoznati u ovom slučaju?
**Odgovor v2:** **Staza/turbulencija, hiperkoagulabilnost i oštećenje endotela** — imobilizacija usporava tok, operacija oštećuje endotel i pokreće koagulaciju.

### #160 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Dva hipotenzivna pacijenta: jedan s distendiranim vratnim venama i edemom pluća, drugi s kolabiranim venama i suhim sluznicama. Koji mehanizam šoka ima svaki?
**Odgovor v2:** **Kardiogeni naspram hipovolemijskog šoka** — punjenost vena i pluća razdvaja lošu pumpu od praznog volumena.

### #162 — UNAPRIJEDI OKEJ

**Pitanje v2:** Tokom ishemije ćelija gubi ATP, a membrana propada iako je još bez nekroze. Koji procesi direktno oštećuju membranu?
**Odgovor v2:** **Smanjena sinteza fosfolipida, poremećaj citoskeleta i raspadni produkti lipida** — bez ATP-a membrana gubi građu i potporu.

### #163 — UNAPRIJEDI OKEJ

**Pitanje v2:** U bioptatu jetre makrofagi sadrže plave granule nakon Perlsovog bojenja. Koji pigment je to i odakle potiče?
**Odgovor v2:** **Hemosiderin** — agregati željeza iz razgradnje feritina, vidljivi kao granule u makrofagima.

### #164 — UNAPRIJEDI OKEJ

**Pitanje v2:** Drenaža apscesa daje gust žućkasti eksudat. Zašto u njemu dominiraju neutrofili, a ne makrofagi?
**Odgovor v2:** **Neutrofili u tečnosti izlivenoj u tkivo** — akutna bakterijska upala privlači neutrofile koji fagocitiraju i odumiru kao gnoj.

### #165 — UNAPRIJEDI OKEJ

**Pitanje v2:** Adenokarcinom pluća raste uz očuvane alveolarne zidove, bez destrukcije i invazije strome. Koji rastni obrazac pripada WHO klasifikaciji, za razliku od acinusnog i solidnog?
**Odgovor v2:** **Lepidicni rast** — tumor oblaže alveole ne uništavajući ih; WHO obrasci su lepidicni, acinusni, papilarni, mikropapilarni i solidni.
**Flag:** PROVJERI ČINJENICU — originalni odgovor (acinusni, papilarni, solidni) je nepotpun naspram WHO 2021.

### #166 — UNAPRIJEDI OKEJ

**Pitanje v2:** Mladić s metastatskim limfnim čvorovima vrata ima nazofaringealni tumor od velikih ćelija bez keratinizacije, povezan s EBV-om. Koji histološki tip je najvjerovatniji?
**Odgovor v2:** **Nekeratinizirajući nediferentovani karcinom** — EBV-povezan; rjeđi su keratinizirajući i diferentovani nekeratinizirajući oblici.

### #167 — UNAPRIJEDI OKEJ

**Pitanje v2:** Biopsija pokazuje uvećane lobulirane glomerule, mezangijalnu proliferaciju i duplu konturu bazalne membrane. Koja promjena uzrokuje lobularni izgled?
**Odgovor v2:** **Membranoproliferativni obrazac oštećenja** — taloženje imunskih kompleksa/komplementa pokreće mezangijalnu interpoziciju i lobulaciju.

### #169 — UNAPRIJEDI OKEJ

**Pitanje v2:** Kod karcinoma želuca nalaze se uvećan lijevi supraklavikularni čvor i bilateralne čvrste ovarijalne mase. Kojim putevima se širi?
**Odgovor v2:** **Limfogeno u Firhovljev čvor i transperitonealno u jajnike (Krukenberg)** — torakalni kanal i peritonealna diseminacija vode metastaze.

### #170 — UNAPRIJEDI OKEJ

**Pitanje v2:** Mjesecima nakon laparotomije pacijent ima distenziju, povraćanje i CT prelaznu tačku bez hernije. Koji mehanički uzrok je najvjerovatniji?
**Odgovor v2:** **Adhezije** — spoljašnja kompresija opstruira lumen; volvulus je uvijanje, a intususcepcija uvlačenje segmenta crijeva.

### #171 — UNAPRIJEDI OKEJ

**Pitanje v2:** Kolonoskopija: kontinuirane ulceracije od rektuma, zahvaćena samo sluznica, zid tanak bez dilatacije. Koja bolest objašnjava nalaz?
**Odgovor v2:** **Ulcerozni kolitis** — kontinuirana upala sluznice bez skip lezija, za razliku od transmuralne Crohnove bolesti.

### #172 — UNAPRIJEDI OKEJ

**Pitanje v2:** Kod karcinoma sigme rastući CEA prati multiple metastaze u jetri prije pluća. Zašto je jetra prva metastatska stanica?
**Odgovor v2:** **Portalna venska drenaža debelog crijeva u jetru** — krv iz kolona prvo prolazi kroz jetru, pa tek sistemski do pluća i čvorova.

### #173 — UNAPRIJEDI OKEJ

**Pitanje v2:** Dijete ima brzo rastuću masu mandibule; biopsija pokazuje „zvjezdano nebo“ i izuzetno visok mitotski indeks. Koja translokacija pokreće tumor?
**Odgovor v2:** **t(8;14) MYC–IgH** — MYC prekomjerno aktiviran pojačivačem imunoglobulina tjera brzu proliferaciju.

### #174 — UNAPRIJEDI OKEJ

**Pitanje v2:** Kod sepse nastaju hipoksemija i bilateralni infiltrati bez srčane insuficijencije; biopsija pokazuje hijaline membrane. Šta oštećuje alveole?
**Odgovor v2:** **Difuzno alveolarno oštećenje s neutrofilima** — upala propušta kapilare, a fibrin i stanični ostaci grade hijaline membrane.

### #175 — UNAPRIJEDI OKEJ

**Pitanje v2:** Pacijent ima hemoptizu i hematuriju; imunofluorescencija pokazuje linearno taloženje IgG uz glomerularnu membranu. Koji mehanizam šteti bubreg i pluće?
**Odgovor v2:** **Anti-GBM antitijela (Goodpasture)** — vežu α3 kolagen IV u glomerulu i alveolama, za razliku od granularnih kompleksa.

### #176 — UNAPRIJEDI OKEJ

**Pitanje v2:** Muškarac od 68 godina ima bol u leđima, „punched-out“ lezije lobanje, bubrežnu insuficijenciju i monoklonalni protein. Koja bolest uzrokuje destruktivne lezije?
**Odgovor v2:** **Multipli mijelom** — klonske plazma-ćelije razaraju kost; u diferencijalnoj dijagnozi su metastaze dojke/prostate i Langerhansova histiocitoza.
**Flag:** PROVJERI ČINJENICU — „Leterer-Siweova bolest“ je historijski naziv za diseminovani oblik Langerhansove histiocitoze, ne zasebna bolest.

### #177 — UNAPRIJEDI OKEJ

**Pitanje v2:** Gojazna odrasla osoba ima hiperglikemiju bez ketoacidoze i antitijela na B-ćelije, uz očuvan C-peptid. Koji mehanizam dominira?
**Odgovor v2:** **Insulinska rezistencija u mišiću i masnom tkivu uz relativni nedostatak inzulina** — B-ćelije nisu autoimuno uništene kao kod tipa I.

### #178 — ISPRAVI ALTERNATIVU

**Pitanje v2 (#178a — psorijaza):** Crveni plakovi sa srebrnastim ljuskama na laktovima; biopsija pokazuje parakeratozu i Munrove mikroapscese. Koji proces zadebljava epidermis?
**Odgovor v2 (#178a):** **Proliferacija keratinocita koju pokreću limfocitni citokini** — imunski poremećaj ubrzava epidermalni turnover.
**Pitanje v2 (#178b — lichen planus):** Svrbežne ljubičaste poligonalne papule na fleksijama i Wickhamove pruge; trakasti infiltrat duž spoja epitela i dermisa. Šta napada bazalni sloj keratinocita?
**Odgovor v2 (#178b):** **Limfocitni napad uz diskoidnu degeneraciju bazalnih keratinocita** — slika je lichen planus.

### #181 — UNAPRIJEDI OKEJ

**Pitanje v2:** Kod hroničnog refluksa biopsija jednjaka pokazuje zamjenu skvamoznog epitela intestinalnim tipom. Koja promjena označava prekancerozni put prema adenokarcinomu?
**Odgovor v2:** **Metaplazija, a potom displazija** — atrofija, metaplazija i displazija su potencijalno prekancerozne, displazija neposredni prethodnik.

### #182 — UNAPRIJEDI OKEJ

**Pitanje v2:** Dijete ima jutarnji periorbitalni edem, pjenast urin, hipoalbuminemiju i hiperlipidemiju. Koji sindrom objašnjava nalaze?
**Odgovor v2:** **Nefrotski sindrom** — jaka proteinurija gubi albumin i povlači vodu u tkiva, za razliku od nefritičkog sindroma.

### #183 — UNAPRIJEDI OKEJ

**Pitanje v2:** Recidivne upale urinarnog trakta; snimak pokazuje spljoštene čašice uz ožiljke, a biopsija fibrozu s limfocitima i plazmocitima. Koja bolest?
**Odgovor v2:** **Hronični pijelonefritis** — ponavljana upala ostavlja ožiljne čašice i fibrozu intersticijuma.

### #186 — UNAPRIJEDI OKEJ

**Pitanje v2:** Gonadalna masa sadrži tkiva sva tri klicna lista i nezrele somatske elemente. Za koju tvorevinu je to karakteristično?
**Odgovor v2:** **Teratom** — pluripotentne zametne ćelije diferenciraju u više tipova tkiva, uključujući nezrele elemente.

### #187 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Mjesec dana nakon molarne trudnoće krvarenje, β-hCG ponovno raste, a ultrazvuk pokazuje masu koja prodire u mišićni zid materice. Koja komplikacija objašnjava nalaz?
**Odgovor v2:** **Invazivna mola** — hidropske čupice infiltriraju miometrij i mogu metastazirati; kompletna mola ne ulazi u zid.

### #189 — UNAPRIJEDI OKEJ

**Pitanje v2:** Hronična dijareja s krvarenjem; kolonoskopija pokazuje kontinuirane ulceracije od rektuma, samo sluznica. Koja inflamatorna bolest crijeva?
**Odgovor v2:** **Ulcerozni kolitis** — kontinuirana bolest sluznice; Crohnova bolest je diskontinuirana i transmuralna.

### #190 — UNAPRIJEDI OKEJ

**Pitanje v2:** Kod desnostrane srčane insuficijencije jetra je uvećana i „orašasta“ od hronične kongestije. Koja ciroza nastaje?
**Odgovor v2:** **Zastojna (kardijalna) ciroza** — dugotrajna venska kongestija izaziva centrolobularnu nekrozu i fibrozu.

### #192 — UNAPRIJEDI OKEJ

**Pitanje v2:** Pušač s epistaksom i unilateralnom nazalnom masom; biopsija pokazuje keratinske bisere. Koji epitelni maligni tumor je najvjerovatniji?
**Odgovor v2:** **Planocelularni karcinom** — keratinizacija ga razlikuje; rjeđi su karcinom prijelaznih ćelija i anaplastični karcinom.

### #193 — UNAPRIJEDI OKEJ

**Pitanje v2:** Nakon faringitisa: unilateralna bol, trismus, slinjenje i izbočena tonzila s devijacijom uvule. Koja lokalna komplikacija?
**Odgovor v2:** **Peritonzilarni apsces** — gnoj u prostoru između tonzile i mišića ždrijela; flegmona je difuzna, bez kapsule.

### #195 — UNAPRIJEDI OKEJ

**Pitanje v2:** Nakon operacije lista otiče i boli, pa naglo nastaju dispneja, pleuralni bol i tahikardija. Odakle potiče embolus u plućima?
**Odgovor v2:** **Tromboza dubokih vena nogu i male karlice** — odljepljeni tromb putuje venskim sistemom do plućne arterije.

### #196 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Mjesecima nakon koronarne angioplastike bez tromba ponovna angina; snimak pokazuje zadebljanje intime što sužava lumen. Koji reparacijski proces ga sužava?
**Odgovor v2:** **Neointima** — migracija i proliferacija ćelija glatkog mišića medije nakon oštećenja endotela; stent koji ispušta antiproliferativni lijek tu proliferaciju suzbija.

### #199 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Pušač od 70 godina ima pulsirajuću abdominalnu masu; ultrazvuk pokazuje infrarenalnu aneurizmu aorte od 6 cm. Šta u zidu objašnjava rastući rizik rupture s promjerom?
**Odgovor v2:** **Degeneracija medije uz gubitak elastina** — po Laplaceu zidni stres raste s radijusom, pa veća aneurizma nosi veći rizik rupture.

### #200 — UNAPRIJEDI OKEJ

**Pitanje v2:** Livedo, bolna neuropatija i renalne mikroaneurizme; biopsija pokazuje fibrinoidnu nekrozu srednje arterije, pluća pošteđena. Koja bolest?
**Odgovor v2:** **Polyarteritis nodosa** — sistemski nekrotizirajući vaskulitis srednjih arterija s fibrinoidnom nekrozom.

### #201 — UNAPRIJEDI OKEJ

**Pitanje v2:** Pritisak 240/140 mmHg, akutna bubrežna insuficijencija i retinopatija; korteks bubrega pokriven petehijama, arteriola s fibrinoidnom nekrozom. Koja promjena?
**Odgovor v2:** **Maligna nefroskleroza** — teška hipertenzija nekrotizira arteriole, uz tačkasta krvarenja na površini korteksa.

### #202 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Novorođenče s uvećanim ehogeničnim bubrezima, brojnim malim cistama korteksa i medule, i fibrozom jetre. Koja mutacija objašnjava oba nalaza?
**Odgovor v2:** **Mutacija PKHD1 gena (fibrocistin)** — defekt primarnih cilija/duktalne ploče daje ciste bubrega i fibrocističnu bolest jetre.

### #203 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Odrasla osoba s nefrotskim sindromom; biopsija pokazuje difuzno zadebljanje bazalne membrane, „spikes“ na srebrnoj boji i subepitelne IgG depozite, ćelijskost normalna. Koji tip GN?
**Odgovor v2:** **Membranozni glomerulonefritis** — subepitelni imunski kompleksi in situ zadebljavaju membranu ne pokrećući proliferaciju.

### #204 — UNAPRIJEDI OKEJ

**Pitanje v2:** CT pokazuje tumorsku masu bubrega s trombom koji se proteže renalnom venom u donju šuplju venu. Koji tumor najčešće tako invadira?
**Odgovor v2:** **Svijetloćelijski karcinom bubrega** — VHL/HIF-putna angiogeneza i invazivnost vode trombus duž renalne vene.

### #205 — UNAPRIJEDI OKEJ

**Pitanje v2:** Mladić s nefritskim sindromom i niskim C3; elektronska mikroskopija pokazuje guste vrpčaste depozite uz bazalnu membranu. Koja bolest gustih depozita?
**Odgovor v2:** **Dense deposit disease (C3 glomerulopatija, ranije MPGN tip II)** — alternativni put komplementa taloži gusti materijal u membranu.
**Flag:** PROVJERI ČINJENICU — savremena nomenklatura svrstava dense deposit disease pod C3 glomerulopatije; „MPGN II“ je historijski naziv.

### #206 — UNAPRIJEDI OKEJ

**Pitanje v2:** Novorođenče bez mekonijuma i s distenzijom trbuha; kontrast pokazuje aganglionični rektalni segment. Koji razvojni poremećaj crijeva?
**Odgovor v2:** **Hirschsprungova bolest** — izostanak ganglijskih ćelija enteričnog pleksusa drži segment kontrahiranim; ostali su atrezija, malrotacija i Meckelov divertikul.

### #207 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Kod hroničnog peptičnog ulkusa naglo nastaju jak epigastrični bol, „daskast“ trbuh i slobodan vazduh pod dijafragmom. Koja komplikacija je nastala?
**Odgovor v2:** **Perforacija** — sadržaj curi u peritoneum; klasične komplikacije su i krvarenje, penetracija i maligna alteracija.

### #209 — UNAPRIJEDI OKEJ

**Pitanje v2:** Starija žena s opstrukcijom tankog crijeva, pneumobilijom i ektopičnim kamencem u ileumu (Riglerova trijada). Koji mehanizam mehaničkog ileusa?
**Odgovor v2:** **Opturacija** — intraluminalna opstrukcija; volvulus je uvijanje, a intususcepcija uvlačenje segmenta crijeva.

### #210 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Pacijent s trombofilijom ima bolnu hepatomegaliju i ascites; ultrazvuk pokazuje trombozu hepatičnih vena bez protoka. Koji poremećaj cirkulacije jetre?
**Odgovor v2:** **Budd-Chiarijev sindrom** — tromboza hepatičnih vena zatvara izlaz jetre, uz kongestiju i insuficijenciju.

### #211 — UNAPRIJEDI OKEJ

**Pitanje v2:** Imunofluorescencija pokazuje linearno taloženje IgG uz glomerularnu bazalnu membranu, za razliku od granularnog. Vezivanje antitijela kojim mehanizmom oštećuje glomerul?
**Odgovor v2:** **In situ vezivanje antitijela (anti-GBM)** — granularno taloženje znači odlaganje cirkulirajućih imunskih kompleksa.

### #212 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Pušač s bezbolnom hematurijom ima papilarni tumor bez invazije mišića; drugi bolesnik ima zaravnjeni tumor duboko infiltriran u mišić. Šta razlikuje ove oblike urotelnog karcinoma?
**Odgovor v2:** **Nizak gradus: papilarni i površinski; visok gradus: zaravnjeni i invazivan u mišić.** Gradus određuje invazivnost i metastatski potencijal.

### #214 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Nedonošče od 26 sedmica s respiratornim distres sindromom nakon sedmica mehaničke ventilacije i kisika ostaje ovisno o O₂. Zašto se razvija bronhopulmonalna displazija?
**Odgovor v2:** **Barotrauma, toksičnost kisika i zapaljenje oštećuju nezrele alveole i remete njihovu alveolizaciju.** Rezultat je hronična bolest pluća s poremećenim razvojem pluća.

### #215 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Stariji bolesnik ima dvije lezije: jednu ulceriranu keratinizirajuću s keratinskim biserima, drugu biseraste ivice s bazaloidnim gnijezdima i retraktoranim rubom. Koja je vjerovatnija dijagnoza svake?
**Odgovor v2:** **Keratinizirajuća ulceracija: planocelularni karcinom; biserasti rub s bazaloidnim ćelijama: bazocelularni karcinom.** BCC je lokalno agresivan, a rijetko metastazira, za razliku od SCC-a.

### #216 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Adolescent s bolnim otečenjem distalne femurske metafize ima destruktivnu leziju; biopsija pokazuje maligni osteoid koji proizvode tumorske ćelije. Koja je dijagnoza?
**Odgovor v2:** **Osteosarkom — maligni osteoid proizveden od malignih ćelija.** Proizvodnja osteoida od tumorskih ćelija razlikuje ga od drugih koštanih tumora.
Dodatne kartice (razdvajanje originala): (a) dijete s hrskavicom pokrivenom koštanom egzostozom metafize — **osteohondrom, benigna hrskavična kapa**; (b) epifizealna litična lezija s osteoklastima nalik gigantćelijama — **gigantocelularni tumor kosti, lokalno agresivan i bez malignih osobina**.

### #217 — UNAPRIJEDI OKEJ

**Pitanje v2:** Dijete ima tumor cerebeluma, a odrasli supratentorijalni tumor glija; oba potiču iz moždanog parenhima, ne iz meninga. Kojoj grupi tumora pripadaju?
**Odgovor v2:** **Tumori parenhima (neuroepitelnog porijekla): astrocitom, oligodendrogliom i meduloblastom.** Za razliku od meningeoma i metastaza, rastu iz moždanog tkiva.

### #218 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Žena od 58 godina ima bezbolnu, tvrdu, fiksiranu kvržicu s uvlačenjem bradavice i kože, bez sekrecije. Koja dijagnoza je najvjerovatnija?
**Odgovor v2:** **Invazivni karcinom dojke.** Bezbolna tvrda kvržica s retrakcijom razlikuje se od bolnih i sekretornih benignih promjena.

### #219 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik s hroničnim H. pylori gastritisom i atrofijom želučane sluznice na biopsiji pokazuje zamjenu želučanog epitela crijevnim epitelom. Koja je sljedeća prekancerska promjena?
**Odgovor v2:** **Intestinalna metaplazija prethodi displaziji.** Atrofija → intestinalna metaplazija → displazija → adenokarcinom želuca.

### #221 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Muškarac s naglom febrilnošću, zimicom i hrđavim ispljuvkom ima lobarno zatamnjenje pluća. Koji uzročnik je najvjerovatniji i zašto?
**Odgovor v2:** **Streptococcus pneumoniae.** Pneumokok vlada lobarnom pneumonijom; zadržana fibrinozna eksudacija može se organizovati u fibrozu.
Dodatna kartica (razdvajanje): imunokompromitovan bolesnik s invazivnom aspergilozom/kandidijazom — **oportunističke gljivice napadaju kod neutropenije/imunodeficijencije**.

### #222 — UNAPRIJEDI OKEJ

**Pitanje v2:** Mladić s bezbolnom masom testisa ima povišen hCG; histologija neseminomskog tumora ne pokazuje seminom. Kojoj grupi pripadaju embrionalni karcinom i horiokarcinom?
**Odgovor v2:** **Tumori germinativnih ćelija (neseminomski).** Embrionalni karcinom i horiokarcinom su neseminomski tumori zametnih ćelija testisa/jajnika.

### #223 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Žena nakon pelvične upalne bolesti ima začepljene tube i vanmaterničnu trudnoću. Koji mehanizam povezuje ove posljedice salpingitisa?
**Odgovor v2:** **Tubarna fibroza i adhezije oštećuju transport jajne ćelije.** Posljedica je tubarna neplodnost, a oplodnjena ćelija može zastati u tubi (ektopična trudnoća).

### #225 — UNAPRIJEDI OKEJ

**Pitanje v2:** Žena s hipotireozom, povećanom štitastom žlijezdom i anti-TPO antitijelima ima biopsiju s limfocitima i oksifilnim Hürthle ćelijama. Koja je dijagnoza?
**Odgovor v2:** **Hašimotov tireoiditis.** Autoimuna destrukcija folikula limfocitnim infiltratom i Hürthle ćelijama vodi u hipotireozu.

### #226 — UNAPRIJEDI OKEJ

**Pitanje v2:** Dijete u endemskom području ima brzorastuću masu čeljusti; biopsija je visokogradusni limfom s makrofagima koji gutaju apoptotična tijela. Koja je dijagnoza?
**Odgovor v2:** **Burkitov limfom — "zvjezdano nebo".** Makrofagi s apoptotičnim ostacima na tamnoj pozadini limfoma stvaraju zvjezdani izgled.

### #229 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Dijete od 3 godine ima bezbolnu abdominalnu masu i hipertenziju; biopsija pokazuje blastem, epitelnу i stromalnu diferencijaciju bubrega. Koja je dijagnoza?
**Odgovor v2:** **Nefroblastom (Wilmsov tumor).** Trifazna histologija embrionalnog tumora bubrega razlikuje ga od adultnih renalnih karcinoma.

### #230 — UNAPRIJEDI OKEJ

**Pitanje v2:** Žena sa SLE-om ima proteinuriju i snižen komplement s proliferativnim GN-om; dijete nakon faringitisa ima nefritički sediment i snižen C3 bez SLE-a. Koji GN ne pripada SLE-u?
**Odgovor v2:** **Poststreptokokni glomerulonefritis.** Lupusni nefritis je imunokompleksni GN u sklopu SLE-a, a poststreptokokni je zaseban postinfektivni entitet.

### #231 — UNAPRIJEDI OKEJ

**Pitanje v2:** Dječak prije puberteta ima tumor testisa sa zrelim tkivimа sva tri zametna lista, bez nezrelih elemenata. Zašto je ovaj teratom benigni?
**Odgovor v2:** **Zreli teratom.** U prepubertetskom testisu zreli teratom je benigni, za razliku od postpubertetskog, koji je maligan.

### #232 — UNAPRIJEDI OKEJ

**Pitanje v2:** Dijabetičar s bolom u slabini, hematurijom i odbačenom bubrežnom papilom u urinu ima ishemičnu nekrozu vrha piramide. Zašto dijabetes predisponira?
**Odgovor v2:** **Nekroza bubrežnih papila.** Dijabetična mikroangiopatija i ishemija vrha piramide vode nekrozi i otpadanju papile.

### #233 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Žena s bilateralnim solidnim tumorima jajnika ima karcinom želuca s ćelijama pečatnog prstena; drugi bolesnik ima serozni cistadenokarcinom. Koji je primarni epitelni tumor jajnika?
**Odgovor v2:** **Serozni (i mucinozni/endometrioidni) cistadenokarcinom i Brennerov tumor.** Bilateralni solidni tumor je Krukenberg metastaza, ne primarni tumor jajnika.

### #234 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Mladić s bezbolnom masom testisa ima homogen tumor na ultrazvuku, uredan AFP i blago povišen hCG. Koji tumor germinativnih ćelija je najvjerovatniji?
**Odgovor v2:** **Seminom.** Homogena masa bez povišenog AFP-a odgovara čistom seminomu, za razliku od neseminomskih tumora.

### #235 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Žena ima čvor štitaste žlijezde; citologija pokazuje papilarne strukture, psamomska tijela i svijetla jedra ("Orphan Annie"). Koja je dijagnoza?
**Odgovor v2:** **Papilarni karcinom štitaste žlijezde.** Psamomska tijela i karakteristična jedra razlikuju ga od anaplastičnog karcinoma starijih bolesnika.

### #236 — UNAPRIJEDI OKEJ

**Pitanje v2:** CT pokazuje lokalizirano proširenje aorte svih slojeva zida znatno iznad normalnog promjera, bez razdvajanja intime. Zašto raste rizik rupture s promjerom?
**Odgovor v2:** **Aneurizma.** Po Laplaceovu zakonu veći promjer i tanji zid povećavaju naprezanje zida i rizik rupture.

### #237 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Bolesnik nekoliko sati nakon početka infarkta miokarda iznenada gubi puls uz komornu fibrilaciju, prije ikakvog mehaničkog oštećenja zida. Zašto je rana smrtnost aritmička?
**Odgovor v2:** **Komorne aritmije / iznenadna srčana smrt.** Ishemično miokardno tkivo je električno nestabilno i izaziva ventrikularne tahiaritmije.

### #238 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik ima želučani spindle-ćelijski tumor pozitivan na CD117 (KIT) i DOG1, bez glatkomišićnih i neuralnih markera. Koja mutacija pokreće rast?
**Odgovor v2:** **Aktivirajuća somatska mutacija c-KIT (CD117).** Konstitutivna KIT signalizacija pokreće GIST i čini ga osjetljivim na imatinib.

### #239 — ISPRAVI ALTERNATIVU

**Pitanje v2a:** Mladić s cirozom i neurološkim simptomima ima mutaciju ATP7B gena na hromozomu 13. Kako se nasljeđuje Vilsonova bolest?
**Odgovor v2a:** **Autosomalno recesivno.** Mutacija ATP7B (13q14) remeti izlučivanje bakra u žuč.
**Pitanje v2b:** Bolesnik s Vilsonovom bolešću ima Kayser-Fleischerov prsten kornee i nizak ceruloplazmin. Gdje se nakuplja bakar i zašto je prsten vidljiv?
**Odgovor v2b:** **Bakar u jetri, bazalnim ganglijama mozga i kornei.** Descemetova membrana kornee skladišti bakar, pa nastaje Kayser-Fleischerov prsten.

### #240 — UNAPRIJEDI OKEJ

**Pitanje v2:** Dijete nakon varičele, koje je uzimalo aspirin, povraća, postaje encefalopatično i hipoglikemično; jetra je masno infiltrirana bez upale. Koji sindrom je najvjerovatniji?
**Odgovor v2:** **Reyeov sindrom.** Akutna encefalopatija s masnom jetrom nakon virusne infekcije i aspirina, bez ikterusa.

### #241 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Bolesnik s proteinurijom i niskim komplementom ima biopsiju s lobularnim glomerulom, mezangijskom proliferacijom i dvostrukom bazalnom membranom ("tram-track"). Koji GN je u pitanju i zašto nastaje double-contour?
**Odgovor v2:** **Membranoproliferativni GN.** Interpozicija mezangijskih ćelija i novostvorene bazalne membrane razdvaja originalnu membranu i stvara tram-track izgled.

### #242 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Dijete s kongenitalnim sifilisom ima urezane centralne sjekutiće, intersticijalni keratitis i senzorneuralnu gluvoću. Koji zubni znak potvrđuje kasne stigme?
**Odgovor v2:** **Hutchinsonovi (urezni) sjekutići.** Kasne stigme kongenitalnog sifilisa zahvataju zube, oko i uho.

### #244 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Bolesnik danima nakon prednjeg infarkta miokarda s akinezičnim apeksom ima intrakardijalnu masu na zidu i iznenadni neurološki deficit. Koji je mehanizam embolije?
**Odgovor v2:** **Muralni tromb na oštećenom endokardu.** Staza uz akinezični zid stvara tromb koji embolizira u sistemsku cirkulaciju.

### #245 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Bolesnik sa srčanom insuficijencijom ima bilateralni pleuralni izljev s niskim proteinima i LDH, za razliku od mutnog eksudata kod pneumonije. Koji mehanizam objašnjava transudat?
**Odgovor v2:** **Hidrotoraks (transudat).** Povećan hidrostatski pritisak i niži onkotski pritisak tjeraju tečnost bez upale pleure.

### #246 — UNAPRIJEDI OKEJ

**Pitanje v2:** Dijabetičar na fundusu ima mikroaneurizme, dot-blot krvarenja i tvrde eksudate, bez neovaskularizacije. Zašto nastaju ove promjene?
**Odgovor v2:** **Neproliferativna dijabetična retinopatija.** Zadebljanje bazalne membrane i gubitak pericita slabe kapilare, pa nastaju mikroaneurizme i krvarenja.

### #248 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik ima epizode glavobolje, palpitacija, znojenja i skokova pritiska; urin pokazuje povišene metanefrine, a tumor nadbubrega je dobro ograničen. Koji tumor luči kateholamine?
**Odgovor v2:** **Feohromocitom.** Tumor hromafinih ćelija srži nadbubrega luči kateholamine i izaziva paroksizmalnu hipertenziju.

### #250 — UNAPRIJEDI OKEJ

**Pitanje v2:** CT glave pokazuje ekstraaksijalnu masu uz tvrdu moždanu opnu s duralnim repom, iznad samog moždanog tkiva. Zašto ova lezija nije primarni tumor mozga poput glioma?
**Odgovor v2:** **Meningiom** — nastaje iz arahnoidalnih ćelija tvrde moždanice i leži ekstraaksijalno, dok su gliomi primarni tumori moždanog parenhima.

### #251 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Infarkt mozga nakon sedmicu dana omekšava (likvefaktivna nekroza s makrofagima), a infarkt bubrega ostaje čvrst. Zašto se moždano tkivo likveficira?
**Odgovor v2:** **Mozak je bogat lipidima i vodom, pa ishemijska nekroza postaje likvefaktivna (encefalomalacija).** Većina tkiva daje koagulacionu nekrozu.

### #252 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik s teškom kifoskoliozom i hroničnom hipoksijom ima pulmonalnu hipertenziju i hipertrofiju desne komore bez lijeve disfunkcije. Koji mehanizam vodi u cor pulmonale?
**Odgovor v2:** **Hronična plućna hipertenzija opterećuje desnu komoru.** Hipoksijska vazokonstrikcija i remodeliranje plućnih arterija uzrokuju hipertrofiju i insuficijenciju desnog srca.

### #254 — UNAPRIJEDI OKEJ

**Pitanje v2:** Žena s karcinomom želuca ima bilateralne solidne tumore jajnika s ćelijama pečatnog prstena u mucinoznoj stromi. Šta je Krukenbergov tumor?
**Odgovor v2:** **Metastaza karcinoma pečastih ćelija (obično želuca) u jajnik.** Bilateralna solidna metastatska infiltracija jajnika karakteristična je za Krukenbergov tumor.

### #255 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik s lobarnom pneumonijom i dalje febrilnošću ima lokulirani pleuralni izljev s gnojem i bakterijama, uz konsolidaciju pluća. Koja komplikacija je nastala?
**Odgovor v2:** **Empijem pleure (uz rizik apscesa/gangrene parenhima).** Gnoj u pleuralnoj šupljini komplikacija je parapneumoničnog izljeva.

### #259 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik s alkoholnom bolešću ima jak epigastrični bol; CT pokazuje edem pankreasa s područjima kredaste masne nekroze. Koji enzimi objašnjavaju nalaz?
**Odgovor v2:** **Akutni pankreatitis: autodigestija lipazama i proteazama.** Lipaze izazivaju masnu nekrozu i saponifikaciju, proteaze razaraju parenhim i krvne sudove.

### #261 — UNAPRIJEDI OKEJ

**Pitanje v2:** Muškarac od 68 godina ima bolove u leđima, povišen PSA i sklerozne lezije pršljenova; biopsija pokazuje adenokarcinom prostate. Zašto su metastaze u kostima osteoblastične?
**Odgovor v2:** **Osteoblastične metastaze adenokarcinoma prostate** — tumorske ćelije potiču osteoblaste i stvaranje nove kosti, pa lezije izgledaju sklerozno umjesto razaranja kosti.

### #262 — UNAPRIJEDI OKEJ

**Pitanje v2:** Žena od 42 godine ima obilne, bolne menstruacije i uvećanu meku matericu; u miometrijumu su žlijezde i stroma endometrijuma. Zašto je materica uvećana, a lezija bez čahure?
**Odgovor v2:** **Adenomioza** — ektopični endometrijum u miometrijumu krvari i izaziva bol i difuzno uvećanje, bez kapsule kakvu ima leiomiom.

### #263 — UNAPRIJEDI OKEJ

**Pitanje v2:** Žena od 55 godina ima ascites i peritonealne čvorove; biopsija pokazuje papilarni tumor s psamomatoznim tjelešcima. Zašto nalaz upućuje na serozni, a ne mucinozni karcinom jajnika?
**Odgovor v2:** **Serozni karcinom jajnika** — papilarna građa i lamelarna kalcificirana psamomatozna tjelešca tipični su za serozni tumor, za razliku od mucinogenih žlijezda mucinoznog karcinoma.

### #264 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Žena od 26 godina ima pokretan, dobro ograničen čvor dojke; histologija pokazuje kompresovane duktuse u blagoj stromi, bez listastih izdanaka i stromalne atipije. Zašto je ovo fibroadenom, a ne filoidni tumor?
**Odgovor v2:** **Fibroadenom** — benigna bifazna lezija komprimira duktuse bez listastog rasta i stromalne atipije/mitoze koje definiraju filoidni tumor.
**Kartica #264b:** Žena od 38 godina ima krvav iscjedak samo iz jednog izvodnog kanala dojke. Zašto jedna lokalizirana papilarna lezija u kanalu objašnjava iscjedak? — **Intraduktalni papilom**: benigna papilarna proliferacija u velikom kanalu lako krvari i iscjedak izlazi samo iz ušća tog kanala.
**Kartica #264c:** Žena od 62 godine ima tvrd, nepravilan čvor dojke s uvlačenjem bradavice i uvećanim pazusnim čvorovima. Zašto karcinom dojke ovakav nalaz širi najprije limfom? — **Invazivni karcinom dojke**: tumorska invazija u limfne prostore vodi najprije u regionalne pazusne čvorove prije hematogenog širenja.

### #265 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Čvor štitaste žlijezde uz proljev i amiloid u stromi biopsije; tumorske ćelije luče kalcitonin. Zašto se u stromi taloži amiloid?
**Odgovor v2:** **Medularni karcinom štitaste žlijezde** — amiloid u stromi potječe od taloženog kalcitonina koji luče parafolikularne C ćelije ovog tumora.
**Kartica #265b:** Mlada žena ima čvor štitaste žlijezde; citologija pokazuje nuklearne žljebove i psamomatozna tjelešca. Zašto ovaj nuklearni nalaz upućuje na papilarni karcinom? — **Papilarni karcinom štitaste žlijezde**: karakteristične nuklearne promjene uz psamomatozna tjelešca razlikuju ga od drugih karcinoma štitaste žlijezde.
**Kartica #265c:** Stariji bolesnik ima štitastu žlijezdu koja brzo raste, tvrda je i fiksirana za okolinu. Zašto brzina rasta i fiksacija upućuju na anaplastični karcinom? — **Anaplastični karcinom štitaste žlijezde**: nediferencirani tumor brzo infiltrira vrat i okolne strukture, uz učestale TP53 mutacije i lošu prognozu.

### #266 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Dojenče gubi razvojne vještine, a u bijeloj masi nestaje mijelin uz multinuklearne globoidne ćelije. Koji metabolički defekt objašnjava nalaz?
**Odgovor v2:** **Krabbeova bolest** — nedostatak galaktocerebrozidaze dovodi do nakupljanja toksičnih galaktolipida, oštećenja oligodendrocita i makrofaga koji postaju globoidne ćelije.
**Kartica #266b:** Dječak od 7 godina razvija poremećaj hoda i ponašanja, a porodica navodi preranu insuficijenciju nadbubrežne žlijezde. Koji transportni defekt povezuje mozak i nadbubrežnu žlijezdu? — **Adrenoleukodistrofija**: defekt ABCD1 transportera nakuplja dugolančane masne kiseline, oštećuje mijelin i koru nadbubrežne žlijezde.

### #269 — UNAPRIJEDI OKEJ

**Pitanje v2:** Novorođenče ima holosistolički šum uz lijevu ivicu sternuma i preopterećenje pluća. Zašto gradijent tlaka između komora stvara ovaj šum?
**Odgovor v2:** **Ventrikularni septalni defekt** — krv iz lijeve komore višeg tlaka brzo prolazi kroz otvor u septumu u komoru nižeg tlaka, stvarajući turbulentni holosistolički šum.

### #270 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Bolesnik s infarktom ima tromb koji začepljuje LAD na mjestu pukotine plaka. Zašto pukotina pokreće adheziju trombocita i rast tromba?
**Odgovor v2:** **Tromboza na rupturi plaka** — izloženi kolagen i lipidno jezgro plaka aktiviraju trombocite i koagulaciju, pa tromb brzo zatvara lumen.
**Kartica #270b:** Bolesnik s infarktom na angiografiji ima tromb, a plak je neoštećen ali je endotelijum izgubljen. Zašto tromb nastaje bez rupture plaka? — **Erozija plaka**: denudacija endotelijuma izlaže subendotelni matriks trombocitima bez pukotine fibrozne kapice plaka.

### #271 — UNAPRIJEDI OKEJ

**Pitanje v2:** Muškarac s dugotrajnim alkoholnim opterećenjem ima uvećanu tankozidnu lijevu komoru i istisnu frakciju 25%. Zašto ovdje insuficijencija nastaje iz slabije kontrakcije, a ne krutog zida?
**Odgovor v2:** **Dilataciona kardiomiopatija** — gubitak i poremećaj kontraktilnih jedinica širi komoru i smanjuje sistoličku istisnu frakciju, za razliku od krutog zida restriktivnih bolesti.

### #272 — UNAPRIJEDI OKEJ

**Pitanje v2:** Teški alkoholičar ima žuticu i uvećanu jetru; hepatociti su balonirani s eozinofilnim citoplazmatskim inkluzijama. Zašto alkohol oštećuje citoskelet ovih hepatocita?
**Odgovor v2:** **Mallory-Denkova tjelešca kod alkoholnog hepatitisa** — agregati poremećenih keratinskih intermedijarnih filamenata nakupljaju se u baloniranim hepatocitima uz oksidativni i metabolički stres alkohola.

### #273 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Bolesnik s megaloblastnom anemijom ima i parestezije nogu i gladak jezik. Zašto neurološki znaci upućuju na nedostatak B12, a ne folata?
**Odgovor v2:** **Nedostatak vitamina B12** — i B12 i folat su potrebni za sintezu DNK i sazrijevanje eritrocita, ali samo poremećaj B12 putanje oštećuje mijelin i izaziva neurološke simptome.

### #274 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Stariji muškarac ima tremor u mirovanju, ukočenost i usporenost pokreta; substantia nigra je blijeda. Zašto gubitak ove regije remeti pokret?
**Odgovor v2:** **Parkinsonova bolest** — smrt dopaminergičkih neurona pars compacte substantia nigre smanjuje dopamin u strijatumu i remeti motorni krug bazalnih ganglija.

### #275 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik s hroničnim H. pylori gastritisom razvije limfom margin zone u želucu. Zašto hronična infekcija pogoduje nastanku limfoma baš ovdje?
**Odgovor v2:** **Ekstranodalni MALT limfom želuca** — dugotrajna antigenska stimulacija H. pylori stvara stečeno limfoidno tkivo želuca u kojem nastaju limfom margin zone.

### #276 — UNAPRIJEDI OKEJ

**Pitanje v2:** Muškarac od 50 godina ima bronzanu kožu, dijabetes i cirozu uz nakupljanje željeza u jetri i pankreasu. Zašto željezo oštećuje više organa?
**Odgovor v2:** **Nasljedna hemohromatoza** — prekomjerna apsorpcija željeza uz neodgovarajuće niske razine hepcidina taloži željezo u parenhimnim organima i oksidativnim stresom izaziva fibrozu.

### #279 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Tumor pored koljena sadrži žljezdane prostore obložene kubičnim ćelijama uz vretenastu komponentu. Zašto ova građa upućuje na sinovijalni sarkom?
**Odgovor v2:** **Bifazični sinovijalni sarkom** — tumor istovremeno gradi epitelnopodobne žljezdane i vretenaste komponente, za razliku od monofazičnih sarkoma mekog tkiva. Klasično nosi t(X;18) (SS18–SSX).
**Kartica #279b:** Radnik izložen azbestu ima pleuralni tumor s epitelnim i sarkomatoznim područjima. Zašto difuzni pleuralni tumor s dvije građe upućuje na mezoteliom? — **Bifazični mezoteliom**: pleuralni tumor pokazuje i epitelnoidnu i sarkomatoidnu diferencijaciju, što je bifazični oblik mezotelioma povezan s azbestom.

### #280 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik s hematurijom, proteinurijom i niskim C3 ima lobularne, hipercelularne glomerule s mezangijskom proliferacijom. Zašto ovaj obrazac upućuje na membranoproliferativni GN?
**Odgovor v2:** **Membranoproliferativni glomerulonefritis** — mezangijska i endotelna proliferacija s leukocitnom infiltracijom daje lobularne glomerule, što ga razlikuje od minimal-change bolesti bez proliferacije.

### #281 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Žena s bilateralnom hilusnom limfadenopatijom ima dobro formirane granulome bez kazeozne nekroze. Zašto odsustvo kazeifikacije favorizuje sarkoidozu nad tuberkulozom?
**Odgovor v2:** **Sarkoidoza** — njeni granulomi su nekazeozni, dok tuberkulozni granulomi imaju centralnu kazeoznu (sirastu) nekrozu.

### #282 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Muškarac pušač i alkoholičar ima disfagiju i ulceraciju srednje trećine jednjaka. Zašto lokalizacija i navike upućuju na skvamozni, a ne adenokarcinom?
**Odgovor v2:** **Skvamozni karcinom jednjaka** — nastaje u sluznici srednjeg dijela uz pušenje i alkohol, za razliku od distalnog adenokarcinoma iz Barrettove metaplazije.
**Kartica #282b:** Muškarac ima bezbolnu hematuriju i dobro vaskulariziran tumor bubrega s bistrim ćelijama. Zašto gubitak VHL-a objašnjava bistru ćeliju i vaskularnost? — **Karcinom bubrežnih svijetlih ćelija**: gubitak VHL-a stabilizuje HIF i pojačava VEGF i glikogensko/lipidno nakupljanje, pa su ćelije bistre i tumor izrazito vaskularan.

### #283 — UNAPRIJEDI OKEJ

**Pitanje v2:** Žena s perzistentnom HPV16 infekcijom i pušenjem razvije CIN3, dok većina infekcija spontano nestane. Zašto perzistencija pogoduje progresiji?
**Odgovor v2:** **Perzistentna visokorizična HPV infekcija** — virusni E6 razgrađuje p53, a E7 inaktivira Rb, pa zaražene ćelije cerviksa nakupljaju promjene i napreduju u CIN, dok pušenje slabi lokalnu odbranu.

### #284 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Lezija podlaktice brzo raste nakon traume, ali su fibroblasti bez atipije u miksiodnom matriksu. Zašto brzi rast ovdje ne znači sarkom?
**Odgovor v2:** **Nodularni fascitis** — prolazna fibroblastna/miofibroblastna proliferacija brzo raste, ali ćelije ostaju blage i bez destruktivne atipije sarkoma.
**Kartica #284b:** Nakon traume bedra nastaje masa koja s vremenom sazrijeva od centra prema periferiji s koštanim obručem. Zašto ovaj zonacijski obrazac nije sarkom? — **Myositis ossificans**: posttraumatsko osifikovanje sazrijeva prema periferiji (zonacijski fenomen), za razliku od centralnog sazrijevanja parostealnog osteosarkoma.

### #285 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Dijete s tumorom četvrte komore kasnije razvije čvorove duž kičmene moždine. Zašto tumor iz komore daje implantate likvorom, a ne hematogeno?
**Odgovor v2:** **Ependimom** — raste iz ependimskih ćelija komore pa se ćelije mogu odlijepiti u likvor; perivaskularne pseudorozete dodatno potvrđuju ependimom.

### #286 — UNAPRIJEDI OKEJ

**Pitanje v2:** Žena s PCOS-om i hroničnom anovulacijom ima zadebljani endometrij bez sekretorne transformacije. Zašto izostanak progesterona dovodi do hiperplazije?
**Odgovor v2:** **Hiperplazija endometrijuma zbog neoponiranog estrogena** — bez progesteronske diferencijacije i odbacivanja sluznice estrogen nastavlja stimulirati proliferaciju žlijezda.

### #289 — ISPRAVI ALTERNATIVU

**Pitanje v2:** Bolesnik s dugogodišnjim GERB-om ima cilindričnu intestinalnu metaplaziju iznad ezofagogastričnog spoja. Zašto ova promjena povećava rizik adenokarcinoma?
**Odgovor v2:** **Barrettov jednjak** — hronični refluks kiseline zamjenjuje skvamozni epitel intestinalnim cilindričnim epitelom koji je prekancerozna lezija za adenokarcinom jednjaka.

### #290 — UNAPRIJEDI OKEJ

**Pitanje v2:** Muškarac od 60 godina ima opstrukciju debelog crijeva tumorom koji je nastao iz dugogodišnjeg polipa i raste kroz zid. Zašto polip koji dugo ostaje postaje invazivni karcinom?
**Odgovor v2:** **Adenokarcinom debelog crijeva iz adenomatoznog polipa** — adenom s vremenom nakuplja mutacije APC, KRAS i TP53 i prelazi u invazivni karcinom koji prodire kroz zid crijeva.

### #291 — UNAPRIJEDI OKEJ

**Pitanje v2:** Bolesnik s hroničnim H. pylori gastritisom ima atrofičnu sluznicu s vrčastim ćelijama umjesto želučanih žlijezda. Zašto hronična upala dovodi do ove zamjene?
**Odgovor v2:** **Intestinalna metaplazija u hroničnom gastritisu** — dugotrajna upalna ozljeda i atrofija reprogramiraju želučane žlijezde u intestinalni fenotip, što je prekancerozni put prema intestinalnom adenokarcinomu želuca.

### #292 — UNAPRIJEDI OKEJ

**Pitanje v2:** Kod 24-godišnjeg muškarca i 3-godišnjeg dječaka nađe se teratom testisa sa zrelim tkivima. Zašto dob mijenja onkološki pristup?
**Odgovor v2:** **Postpubertalni teratom testisa je maligni germinalni tumor** — i zreo postpubertalni teratom može metastazirati i pratiti druge maligne komponente, za razliku od obično benignog prepubertalnog teratoma.

### 5.3 Zadržane alternative iz v1 koje postaju kartice

Sljedeće kartice su u v1 bile NIJE OKEJ, ali njihova alternativa prolazi i stroži v2 kriterij. Kod njih se ne piše novo pitanje — kartica postaje tekst alternative iz v1 (uz, gdje segment navodi, poliran odgovor).

### #4 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa jednim poredećim pitanjem testira razlikovanje oficinalnog od gotovog rastvora, što je jedan diskriminator (Da ad vitrum sterilisetur naspram originalne boce), bez nabrajanja cijelog recepta; pojašnjenje pojma u zagradi ne odaje subscriptio.

**Kartica (v1 alternativa):** Ljekar želi 1 L oficinalnog (farmaceutski izrađenog, sterilizovanog) infuzionog rastvora, a ne gotovo fabričko pakovanje. Po čemu se recept za oficinalnu razlikuje od recepta za gotov rastvor u subscriptio i pakovanju? (Oficinalni: Da ad vitrum sterilisetur — izrađuje se i steriliše u boci; gotov: Da lagenam originalem No I.)

### #44 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa je jedna dijagnostička cjelina (izloženost vinil-hloridu → angiosarkom jetre, jedan pojam tumor+organ u odgovoru) s jasnim ekspozicijskim diskriminatorom i kratkim odgovorom; dvije imenice u pitanju ne čine dva odvojena podpitanja jer je odgovor jedna fraza.

**Kartica (v1 alternativa):** Radnik 20 godina izložen vinil hloridu razvije hepatomegaliju i na CT-u multiple vaskularne lezije jetre. Najvjerovatniji tumor i organ koji je primarno oštećen su? (angiosarkom jetre)

### #79 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa iz prve ocjene već zadovoljava stroži kriterij: jedan mehanizam (pretvaranje trombina u antikoagulans), bez imenovanja odgovora u pitanju. Dovoljna je prepravka odgovora u bold format.

**Kartica (v1 alternativa):** Zašto intaktni endotel ne pokreće koagulaciju na svojoj površini — koji par receptor/enzim pretvara trombin iz prokoagulansa u antikoagulant aktivacijom proteina C? (trombomodulin veže trombin i s proteinom S aktivira protein C koji inaktivira Va i VIIIa)

**Odgovor v2 (polirano):** **Trombomodulin–protein C** — endotelni trombomodulin veže trombin i s proteinom S aktivira protein C koji inaktivira Va i VIIIa.

### #85 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa već testira smjer uzročne promjene (gubitak represije → količina proteina) u jednom kauzalnom lancu, bez dvije neovisne teme. Potrebna je samo bold preparacija odgovora.

**Kartica (v1 alternativa):** Tumorska ćelija izgubi protein koji normalno blokira translaciju mRNA onkogena. Šta će se desiti s količinom onkoproteina i zašto to pogoduje tumoru? (povećava se translacija i količina onkoproteina — gubitak represije djeluje kao aktivacija onkogena)

**Odgovor v2 (polirano):** **Povećava se stvaranje onkoproteina** — gubitak translacijske represije djeluje kao aktivacija onkogena.

### #87 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa već zadovoljava stroži kriterij: jedan lokus, jedan inhibitor i jedna blokada (CDK4/6→G1/S prijelaz), bez ispisanog imena gena u pitanju.

**Kartica (v1 alternativa):** Kod pacijenta s melanomom nađena je delecija lokusa 9p21. Zašto gubitak tog lokusa ubrzava ćelijski ciklus — koji inhibitor CDK4/6 je izgubljen i što on normalno blokira? (p16^INK4a normalno blokira CDK4/6; gubitak uklanja kočnicu na Rb fosforilaciji i G1→S prijelazu)

**Odgovor v2 (polirano):** **p16INK4a** — normalno blokira CDK4/6; gubitak s 9p21 uklanja kočnicu na Rb fosforilaciji i G1→S prijelazu.

### #92 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa već povezuje tri lezije u jedan sindromski obrazac i pita za genetski mehanizam (HIF/VEGF), bez ispisanog imena gena. Ispravlja i izvorni pojam „kapilarni hemangiomi“ u hemangioblastomi.

**Kartica (v1 alternativa):** Pacijent s cerebelarnim hemangioblastomom, retinalnim angiomima i feohromocitomom nasljeđuje tumor-supresorski gen. Koji sindrom povezuje ove lezije i gubitak kojeg gena uklanja supresiju rasta? (von Hippel-Lindau — gubitak VHL gena stabilizira HIF i aktivira VEGF/angiogenezu)

**Odgovor v2 (polirano):** **Von Hippel-Lindau** — gubitak VHL tumor-supresora stabilizira HIF i aktivira VEGF/angiogenezu (hemangioblastomi, retinalni angiomi, feohromocitom).

### #103 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa već ima jedan uzročni diskriminator (stenoza izlaznog trakta → desno-lijevo skretanje) vezan za tet-spell, bez ispisanog odgovora u pitanju.

**Kartica (v1 alternativa):** Novorođenče ima cijanozu koja se pogoršava pri plaču, šum nad plućnom arterijom i na rendgenu „čizmicu“ srca — koja anomalija primarno uzrokuje cijanozu i zašto? (Stenoza izlaznog trakta desne komore/plućna stenoza tjera krv kroz VSD desno-lijevo, pa u sistemsku cirkulaciju ulazi deoksigenirana krv.)

**Odgovor v2 (polirano):** **Stenoza izlaznog trakta desne komore (plućna stenoza)** — povećava otpor plućnom protoku pa krv skreće desno-lijevo kroz VSD.

### #117 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa je nalazna vinjeta s jednim diskriminatorom (rozete oko centralnog lumena s cilijama naspram klupka neurona bez lumena) i ispravlja pogrešnu tvrdnju o Homer-Wrightovim rozetama.

**Kartica (v1 alternativa):** Dijete od 2 godine ima bijeli odsjaj zjenice (leukokoriju), a histologija tumora mrežnjače pokazuje rozete oko centralnog lumena s cilijarnim nastavcima — kako se razlikuju od Homer-Wrightovih rozeta neuroblastoma? (Retinoblastom ima Flexner-Wintersteinerove rozete s centralnim lumenom, dok Homer-Wrightove (u neuroblastomu) imaju centralno klupko neurona bez lumena.)

### #161 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa već valja po strožem kriteriju: nalaz biopsije (atipija cijelom debljinom, bez invazije) mora se razlikovati od benigne hiperplazije, dakle testira primjenu, ne definiciju.

**Kartica (v1 alternativa):** Biopsija grlića materice pokazuje epitel s gubitkom poretka ćelija, nuklearnom atipijom kroz punu debljinu i bez invazije bazalne membrane. Zašto se ova promjena smatra prekanceroznom, a ne benignom hiperplazijom? (displazija visokog stepena/carcinoma in situ — klonalna atipija s visokim rizikom prelaska u invazivni karcinom)

### #179 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa već valja: suho crno stopalo s demarkacijom mora se mehanizmom razlikovati od vlažne gangrene (ishemija/dehidracija naspram putrefakcije), a gradivo (pojam gangrene) nije izgubljeno.

**Kartica (v1 alternativa):** Dijabetičar ima suho, crno i bezbolno stopalo s jasnom demarkacijskom linijom. Šta se patološki dogodilo i zašto je tkivo suho, za razliku od vlažne gangrene? (suha gangrena — koagulativna nekroza uslijed ishemije i dehidracije, bez dominantne putrefakcije)

### #180 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa već valja: duralni „rep“, ekspanzivan rast bez edema i tvrda ovojnica diskriminišu primarni meningiom od metastaze, uz ≤35 riječi u stem-u.

**Kartica (v1 alternativa):** Sporo rastuća intrakranijalna lezija uz tvrdu moždanu opnu, bez izraženog edema okolnog mozga i s duralnim „repom“ na snimku. Odakle potiče i zašto je primarni, a ne metastatski tumor mozga? (meningiom iz arahnoidealnih ćelija paučnice — primarni tumor ovojnica, raste ekspanzivno uz kompresiju)

### #184 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa već valja: bilateralne ciste bubrega, svijetloćelijski karcinom, hemangioblastom i feokromocitom moraju se objasniti jednim gubitkom (VHL→HIF), dakle primjena, ne lista familijarnih sindroma.

**Kartica (v1 alternativa):** Pacijent od 32 godine ima bilateralne multiple ciste i svijetloćelijski karcinom bubrega, hemangioblastom retine i feokromocitom. Koji tumorski supresorski gen je izgubljen i kako to objašnjava tumore na više organa? (von Hippel–Lindauova bolest, gubitak VHL gena na hromosomu 3p)

### #191 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa već valja po strožem kriteriju: zelena tečnost i hemijski peritonitis nakon traume moraju se objasniti rupturom i iritacijom žučnim kiselinama; opskurni termin ispravno je napušten jer je gradivo mehanizam, ne riječ.

**Kartica (v1 alternativa):** Pacijent je nakon traume imao zelenu tečnost u trbušnoj duplji i hemijski peritonitis. Kako je žuč dospjela u peritoneum i zašto izaziva tešku upalu? (bilijarni ascites nakon rupture žučnog mjehura/žučnih puteva — žučne kiseline iritiraju peritoneum)

### #197 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa već valja: žute linearne lezije bez suženja lumena u adolescentu moraju se po mehanizmu (pjenušavi makrofazi, bez fibroze/kalcifikacije) razlikovati od ateroma odraslih.

**Kartica (v1 alternativa):** Na obdukciji adolescenta koji je poginuo u saobraćajnoj nesreći nađene su žute linearne lezije uz aortu koje ne sužavaju lumen. Zašto se ove lezije smatraju početnim i potencijalno reverzibilnim, za razliku od ateroma odraslih? (masne pruge — pjenušavi makrofazi opterećeni lipidima u intimi, bez fibroze i kalcifikacije)

### #208 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa već valja: ruptura torakalnog voda → mliječni ascites bogat trigliceridima je uzrok→nalaz primjena u ≤35 riječi, a opskurni termin ispravno je zamijenjen nalazom.

**Kartica (v1 alternativa):** Kod rupture torakalnog voda najvjerovatnije ćemo naći koji nalaz u abdomenu? (Ahilozni ascites — mliječnu tečnost bogatu trigliceridima)

### #224 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa je ispravna i diskriminatorna: bezbolna makroskopska hematurija (urotelni karcinom) naspram bolne hematurije s kolikom kod nefrolitijaze. Ne treba nova kartica.

**Kartica (v1 alternativa):** Kod kojeg tumora je klasičan znak bezbolna makroskopska hematurija? (Karcinom mokraćne bešike / urotelni karcinom)

### #249 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa je dobra vinjeta koja testira mehanizam: vazospazam arteriola prstiju → ishemijsko bijeljenje → cijanoza → reaktivna hiperemija/crvenilo. Prolazi stroži kriterij.

**Kartica (v1 alternativa):** Žena s lupusa na hladnoći dobije bijelo-plave prste koji bole i trnu, pa crvene pri zagrijavanju — koji tip krvnih sudova spazmira i zašto prsti prvo pobijele? (Vazospazam arteriola prstiju → ishemija/bijeljenje, zatim cijanoza i reaktivna hiperemija)# Evaluacija – batch 05

### #256 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa testira diskriminaciju primarne i sekundarne tuberkuloze po mehanizmu (kaverna tek nakon razvijenog ćelijskog imuniteta/preosjetljivosti i izbacivanja kazeoznog sadržaja kroz bronh). Prolazi stroži kriterij.

**Kartica (v1 alternativa):** Muškarac od 60 godina s reaktivacijom TB ima kaverne u vrhovima pluća, dok dijete s primarnom infekcijom ima subpleuralni fokus i hilusnu limfadenopatiju bez kaverne; zašto kaverne nastaju tek u sekundarnoj tuberkulozi? (kaverna nastaje kazeoznom nekrozom i izbacivanjem nekrotičnog sadržaja kroz bronh nakon razvijenog ćelijskog imuniteta i preosjetljivosti, što primarna infekcija još nema)

### #257 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa (mutan izljev, pH <7,2, niska glukoza, neutrofili/bakterije → obavezna drenaža) testira primjenu i uzrok→posljedica (lokulacije, organizacija, fibrothoraks). Prolazi stroži kriterij.

**Kartica (v1 alternativa):** Bolesnik s pneumonijom ima pleuralni izljev koji je mutan, pH <7,2, niska glukoza i na Gramu mnogo neutrofila i bakterija; zašto se ovaj izljev mora drenirati kateterom, a ne liječiti samo antibioticima? (to je empijem – gnoj u pleuralnoj šupljini iz parapneumoničkog izljeva; bez drenaže nastaju lokulacije, organizacija i fibrothoraks)

### #258 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa sidri SLE na proteinuriju, aktivni sediment, snižen komplement i wire-loop biopsiju (masivne subendotelne depozicije imunih kompleksa, difuzni proliferativni lupusni nefritis klase IV) — diskriminacija nalaza po mehanizmu. Prolazi stroži kriterij.

**Kartica (v1 alternativa):** Žena s SLE-om ima proteinuriju 3 g/dan, aktivan sediment i sniženi komplement; biopsija bubrega pokazuje žičane petlje (wire-loop) i proliferaciju; šta wire-loop nalaz znači i zašto nastaje? (masivne subendotelne depozicije imunih kompleksa u glomerulima – difuzni proliferativni lupusni nefritis klase IV, najteži oblik)

### #260 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa testira pravu diskriminaciju (povišen AFP isključuje čisti seminom jer AFP proizvode neseminomski elementi žumanjčane vrećice/embrionalni karcinom, dok seminom/disgerminom dijele histologiju). Prolazi stroži kriterij.

**Kartica (v1 alternativa):** Mladić s tumorom testisa ima povišen AFP i metastaze u pluća; seminom i disgerminom imaju isti histološki izgled, ali AFP kod seminoma nikad nije povišen; zašto povišen AFP isključuje čisti seminom? (AFP proizvode elemente neseminomskih tumora – žumanjčane vrećice/embrionalni karcinom – pa povišen AFP znači da tumor sadrži neseminomsku komponentu)

### #267 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa veže morfologiju za uzrok (maligna hipertenzija) i testira jedan diskriminator — slojeviti „onion-skin“ zid naspram hijaline arterioskleroze benigne hipertenzije. Nalaz u stemu je morfologija koja se interpretira mehanizmom, a ne naziv dijagnoze, pa prolazi i stroži kriterij.

**Kartica (v1 alternativa):** Bolesnik s krvnim pritiskom 230/140 mmHg ima u bubregu koncentrično slojevito (onion-skin) zadebljanje arteriola i fibrinoidnu nekrozu; zašto maligna hipertenzija dovodi baš do ovog slojevitog zida, a ne do hijaline arterioskleroze? (teško oštećenje endotela uz taloženje plazmatskih proteina i proliferaciju intimalnih ćelija u slojevima – hiperplastična arterioskleroza maligne hipertenzije)

### #288 — ZADRŽI (v1 alternativa)

**Zašto (v2):** Alternativa testira jedan diskriminator — osmotička demijelinizacija ponsa nakon brze korekcije natrijuma naspram autoimune multiple skleroze s perivenoznim plakovima. Brza korekcija u stemu je klinička izloženost koja se interpretira mehanizmom, ne naziv dijagnoze, pa kartica prolazi stroži kriterij.

**Kartica (v1 alternativa):** Bolesnik kojem je zbog hiponatremije prebrzo korigovan natrijum razvije dizartriju i kvadriparezu, a MR pokazuje simetričnu leziju centralnog dijela ponsa; zašto ovo stanje nije autoimuna demijelinizacija kao multipla skleroza? (centralna pontina mijelinoliza nastaje osmotskim oštećenjem oligodendrocita pri brzoj korekciji natrijuma, bez autoimune upale i bez perivenskog plakova)

---

## 6. Spajanja i brisanja (duplikati)

| Briše se | Spaja se u | Napomena |
|---:|---|---|
| #40 | #9 | „Ćelije srčane mane" — isti nalaz i ista vinjeta kao #9. |
| #90 | #88 | Isto pitanje i odgovor kao #88 (u v1 i pravopis: „aneurizne"). |
| #91 | #89 | Isto pitanje kao #89, uža lista; PAN-diskriminacija prenesena u #89. |
| #94 | #59 i #103 | Anatomski dio duplicira #59, dinamički #103. |
| #100 | #279 | Lead spajanje segmenata: bifazični par zadržan kod #279. |
| #113 | #104 | Ciklus ćelije; primijenjena G2-kartica ostaje uz #104. |
| #168 | #204 | Isti tumor bubrega/renalna vena; zadržan unaprijeđeni #204. |
| #188 | #140 | Lead spajanje segmenata: Gleason primjena zadržana kod #140. |
| #194 | #154 | Emfizem; gradivo već postoji kao #154. |
| #198 | #267 | Lead spajanje segmenata: hiperplastična arterioskleroza zadržana kod #267. |
| #213 | #183 | Lead spajanje segmenata: hronični pijelonefritis zadržan kod #183. |
| #220 | #212 | Isti gradus-diskriminator kao #212. |
| #227 | #279 | Lead spajanje segmenata: bifazični par zadržan kod #279. |
| #243 | #254 | Ista Krukenberg definicija kao #254. |
| #247 | #136 | Lead spajanje segmenata: Ewing zadržan kod #136 (uz ispravku Homer-Wright greške). |
| #253 | #153 | Lead spajanje segmenata: disekcija bez dilatacije zadržana kao #153B. |

Komplementarni parovi koji **nisu** duplikati (zadržavaju se oba, s različitim diskriminatorom): #41 (hipersegmentirani neutrofili) vs #273 (B12 naspram folata po neurološkim znacima); #231 (prepubertetski zreli teratom) vs #292 (postpubertetski); #289 vs #291 (intestinalna metaplazija jednjaka/GERB naspram želuca/H. pylori); #88 (uzroci aneurizme po dobi i sloju zida) vs #153 (fibrilin-1 i disekcija bez dilatacije).

---

## 7. Registar: PROVJERI ČINJENICU

Tačke koje segmenti drugog prolaza nisu htjeli utvrditi bez udžbenika. Prije uvoza provjeriti svaku od njih na nastavno-izvorišnoj literaturi (posebno #254 Krukenberg i #247-route kod #67, gdje je sadržaj već ispravljen/spojen):

- **#6** — PROVJERI ČINJENICU: u udžbeniku provjeriti varijantu Clarkove formule (kg/70 ≈ 274.
- **#12** — PROVJERI ČINJENICU: ulogu serotonina u humanoj anafilaksiji provjeriti u udžbeniku — histamin je glavni medijator vazodilatacije i propustljivosti kod čovjeka.
- **#18** — PROVJERI ČINJENICU: uremija je uzrok uremijskog perikarditisa, ne „najčešći poremećaj perikarda" općenito — formulaciju uskladiti s udžbenikom.
- **#19** — PROVJERI ČINJENICU: termin „bronhioalveolarni karcinom" savremeni udžbenici često zamjenjuju lepidnim adenokarcinomom/in situ odrednicom — provjeriti nazivlje.
- **#21** — PROVJERI ČINJENICU: „najčešći" precizirati kao najčešći funkcionalni tumor endokrinog pankreasa prema udžbeniku.
- **#28** — PROVJERI ČINJENICU: keratokonjuktivitis/sicca provjeriti — češće pripada pridruženom Sjögrenovom sindromu nego SLE-u samom.
- **#42** — PROVJERI ČINJENICU: TGF-β je kontekstno zavisan (supresor rano, promoter kasnije) — u osnovnoj shemi nije onkogen, provjeriti udžbenik.
- **#47** — PROVJERI ČINJENICU: perforin/granzime nose i NK ćelije, ne samo CD8 limfociti — nepotpunost originalnog odgovora provjeriti u udžbeniku.
- **#52** — PROVJERI ČINJENICU: status fibroadenoma dojke kao „mješovitog" tumora provjeriti u udžbeniku (bifazni epitelno-stromalni, ali nije klasičan primjer poput pleomorfnog adenoma).
- **#67** — PROVJERI ČINJENICU, pa se ne testira kao utvrđena činjenica.
- **#73** — UNAPRIJEDI OKEJ · PROVJERI ČINJENICU
- **#77** — UNAPRIJEDI OKEJ · PROVJERI ČINJENICU
- **#81** — UNAPRIJEDI OKEJ · PROVJERI ČINJENICU
- **#86** — UNAPRIJEDI OKEJ · PROVJERI ČINJENICU
- **#105** — UNAPRIJEDI OKEJ · PROVJERI ČINJENICU
- **#122** — PROVJERI ČINJENICU:** precizirati da se radi o glukocerebrozidu, a ne o lipidima općenito.
- **#145** — PROVJERI ČINJENICU:** precizan mehanizam amenoreje prema izvornom gradivu.
- **#157** — PROVJERI ČINJENICU:** spisak gena (PRSS1/SPINK1/CFTR) prema kurikulumu.
- **#165** — PROVJERI ČINJENICU — originalni odgovor (acinusni, papilarni, solidni) je nepotpun naspram WHO 2021.
- **#176** — PROVJERI ČINJENICU — „Leterer-Siweova bolest“ je historijski naziv za diseminovani oblik Langerhansove histiocitoze, ne zasebna bolest.
- **#205** — PROVJERI ČINJENICU — savremena nomenklatura svrstava dense deposit disease pod C3 glomerulopatije; „MPGN II“ je historijski naziv.
- **#232** — PROVJERI ČINJENICU (klasični uzroci: dijabetes, analgetička nefropatija, srpasta anemija, opstrukcija/iscjemiija papile).
- **#254** — PROVJERI ČINJENICU: Krukenberg je metastatski karcinom pečastih (signet-ring) ćelija, tipično iz želuca, u bilateralne jajnike — ne "mucinozni tumor" per se.
- **#270** — PROVJERI ČINJENICU: tvrdnja o >70% je zavaravajuća — ruptura se često dešava i na plakovima <70%, a okluziju određuje tromboza, ne samo stepen stenoze.
- **#281** — PROVJERI ČINJENICU: negativan AFB ne dokazuje sarkoidozu, a apsolutno „bez nekroze“ treba nijansu jer sarkoidni granulomi mogu imati malu fibrinoidnu nekrozu.
- **#284** — PROVJERI ČINJENICU: većina nodularnih fasciitisa nosi USP6 preuređenja i danas se smatra prolaznom benignom neoplazmom, pa apsolutna negacija neoplastičnosti nije sigurna; miozitis osifikans iz originala također je izgubljen.
- **#292** — PROVJERI ČINJENICU: postpubertalni teratom je maligni germinalni tumor i kad je histološki zreo, dok je prepubertalni obično benigan — diskriminator je dob i maligni potencijal, ne masno tkivo.

---

## 8. Kako koristiti ovaj dokument / sljedeći koraci

1. Iz odjeljka 5 uvesti nove tekstove za UNAPRIJEDI/ISPRAVI kartice (uključujući pod-kartice a/b/c kao nove kartice).
2. Za SPOJI/OBRIŠI (odjeljak 6) obrisati karticu iz baze nakon što se potvrdi da je zadržana kartica uvezena — redoslijed je važan da gradivo ne nestane ako uvoz stane u pola.
3. Za 5.3 kartice zamijeniti originalni tekst v1 alternativom.
4. Razriješiti registar iz odjeljka 7 prije puštanja tih kartica studentima.
5. Farmakologiju (samo 6 kartica u lokalnoj bazi) nadopuniti iz Neon baze — tamošnji skup ovdje nije ocijenjen.

Baza u ovom prolazu nije mijenjana (samo SELECT provjere brojeva); izvorni fajl prve ocjene takođe je netaknut.

