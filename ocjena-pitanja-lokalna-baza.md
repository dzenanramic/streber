# Ocjena pitanja — lokalna baza (Streber)

Izvor: lokalna PostgreSQL baza (streber-db-1), 286 kartice. Baza nije mijenjana — ovo je samo ocjena.

**Kriterij:** da li bi pitanje profesor postavio studentu na ispitu — jedna jasna tema, testira znanje/razumijevanje, postojeći odgovor tačan, nije čista trivija/defnicija opskurnog termina, nije pretrpano višedijelno, nije duplikat, nije zbunjujuće negativno pitanje.

**Rezultat: 171 OKEJ / 115 NIJE OKEJ.** Za svako NIJE OKEJ dato je obrazloženje i alternativa. **VAŽNO (kriterij alternative):** alternativa nije preformulisana definicija ni obrnuto pitanje — mora testirati primjenu (klinička vinjeta/nalaz, mehanizam/zašto, uzrok→posljedica ili razlikovanje od sličnog entiteta). Uzor: lidokain/adrenalin primjer.

Napomena: lokalna baza ima 280 patologija i 6 farmakologija; pitanja koja učiš aplikacija vuče s Neona, pa farmakologija ovdje skoro nije pokrivena.

---

# Evaluacija batch_00

### #2 [farmakologija] NIJE OKEJ
**Pitanje:** Koliko injekcija Bosaurina od 10 mg treba propisati i u kojem originalnom pakovanju?
**Odgovor (postojeći):** 1 originalno pakovanje injekcija Bosaurina od 10 mg, pakovanje sadrži 5 ampula; subscriptio: Da scatulam originalem (a 5 ampullas) No I (unam), ordinacija: Bosaurin ampule 0,01.
**Zašto:** Trivija/neprecizno — pitanje o zapamćivanju konkretnog pakovanja i receptnog zapisa jednog preparata, bez jasnog koncepta koji se testira.
**Alternativa:** Pacijentu treba lijek koji se izdaje u originalnom pakovanju od 5 ampula i ne smije se dijeliti na pojedinačne ampule po receptu. Kako to označavate u subscriptio retku i zašto? (Da scatulam originalem No I (a 5 ampullas) — farmacija izdaje zatvoreno originalno pakovanje, ne pojedinačne doze.)

### #3 [farmakologija] NIJE OKEJ
**Pitanje:** Koliko injekcija Lidokaina 2%-adrenalina treba propisati?
**Odgovor (postojeći):** Propisati 1 injekciju Lidokaina 2%-adrenalina.
**Zašto:** Glupo/trivija — bez konteksta (indikacija, doza, pacijent) odgovor „1 injekcija“ ne testira nikakvo znanje ni razumijevanje.
**Alternativa:** Zašto se lidokainu u lokalnoj anesteziji dodaje adrenalin i koji tip injekcije se tada koristi? (Produžava djelovanje i smanjuje krvarenje vazokonstrikcijom; infiltraciona injekcija.)

### #4 [farmakologija] NIJE OKEJ
**Pitanje:** Kako se propisuje oficinalni infuzioni rastvor natrijum hlorida sa glukozom, 1 L?
**Odgovor (postojeći):** Rp. Natrii chloridi infundibilis cum glucoso 1000,0; Da ad vitrum sterilisetur; S. Suo nomine. Ad manum medici.
**Zašto:** Trivija — doslovno memorisanje receptnog obrasca za jedan oficinalni rastvor, a ne razumijevanje principa propisivanja infuzija.
**Alternativa:** Ljekar želi 1 L oficinalnog (farmaceutski izrađenog, sterilizovanog) infuzionog rastvora, a ne gotovo fabričko pakovanje. Po čemu se recept za oficinalnu razlikuje od recepta za gotov rastvor u subscriptio i pakovanju? (Oficinalni: Da ad vitrum sterilisetur — izrađuje se i steriliše u boci; gotov: Da lagenam originalem No I.)

### #5 [farmakologija] NIJE OKEJ
**Pitanje:** Kako propisati 500 mL gotovog infuzionog rastvora 10% glukoze?
**Odgovor (postojeći):** Rp. Fruktoza infuzioni rastvor 10% 500,0; Da lagenam originalem No I (unam); S. Ad manum medici.
**Zašto:** Pogrešan odgovor — u receptnom primjeru stoji fruktoza umjesto glukoze iz pitanja, pa je odgovor faktički netačan.
**Alternativa:** Na odjelu je ordiniran gotov fabrički 10% infuzioni rastvor glukoze od 500 mL iz originalnog pakovanja. Kako glasi recept, pazeći koji lijek tačno pišete? (Rp. Glukoza infuzioni rastvor 10% 500,0 Da lagenam originalem No I (unam) S. Ad manum medici — glukoza, ne fruktoza, i originalna boca.)

### #6 [farmakologija] NIJE OKEJ
**Pitanje:** Kolika je potrebna doza penicilina za dijete staro 2 godine i teško 12 kg ako doza za odraslu osobu iznosi 1.600.000 IJ?
**Odgovor (postojeći):** Po formuli za uzrast oko 228.570 IJ; po Clarkovoj formuli oko 274.286 IJ.
**Zašto:** Neprecizno/višedijelno — pitanje traži jednu dozu, a odgovor daje dvije različite vrijednosti bez kriterija kada koju primijeniti.
**Alternativa:** Izračunajte dozu penicilina za dijete od 2 godine po formuli za uzrast ako je doza za odraslu osobu 1.600.000 IJ. (1.600.000 × 2/(2+12) ≈ 228.571 IJ.)

### #7 [farmakologija] OKEJ
**Pitanje:** Kolika je doza paracetamola za dijete staro 2 godine ako je srednja pojedinačna doza za odraslog 500 mg?
**Odgovor (postojeći):** Oko 71,4 mg (500 × 2/14) po formuli za uzrast.

### #9 [patologija] NIJE OKEJ
**Pitanje:** Kod koje srčane bolesti najčešće nastaju ćelije srčane mane?
**Odgovor (postojeći):** Ćelije srčane mane najčešće nastaju kod stenoze mitralnog zalistka.
**Zašto:** Neprecizno — formulacija „ćelije srčane mane“ je zbunjujuća i nestandardna, pa student ne zna šta se tačno traži.
**Alternativa:** Kod pacijenta sa dugotrajnom mitralnom stenozom u plućnom tkivu se vide makrofagi opterećeni hemosiderinom. Zašto nastaju i šta to govori o hroničnosti bolesti? (Hronična plućna kongestija uslijed povišenog pritiska u lijevoj pretkomori dovodi do extravazacije eritrocita i fagocitoze — znak dugotrajne plućne kongestije.)

### #10 [patologija] NIJE OKEJ
**Pitanje:** Kakvi su papilomi, adenokarcinomi, sarkomi, lejomikosarkomi i fibromi?
**Odgovor (postojeći):** Papilomi su benigni epitelni tumori kože; adenokarcinomi nisu maligni tumori iz pločastoslojevitog epitela, sarkomi nisu tkiva iz sva tri klicina lista, leiomiosarkom nije maligni tumor poprečnoprugastog mišića, fibromi nisu benigni tumori koštanog tkiva.
**Zašto:** Pogrešan/neprecizno — više pojmova u jednom pitanju, a odgovor za većinu daje samo negacije, i leiomiosarkom je maligni tumor glatkog, a ne poprečnoprugastog mišića.
**Alternativa:** Histološki nalaz pokazuje tumor građen od glatkomišićnih ćelija s atipijom i mitotskom aktivnošću koji brzo raste i metastazira. Koja je dijagnoza i zašto nije riječ o papilomu ni fibromu? (Leiomiosarkom — maligni tumor glatkog mišića; papilom i fibrom su benigni, epitelni odnosno vezivni tumori bez atipije i metastaza.)

### #11 [patologija] OKEJ
**Pitanje:** Šta se dešava sa perifernim krvnim sudovima u anafilaktičkom šoku?
**Odgovor (postojeći):** Dolazi do periferne vazodilatacije.

### #12 [patologija] OKEJ
**Pitanje:** Koje uloge imaju histamin i serotonin?
**Odgovor (postojeći):** Dovode do vazodilatacije i povećavaju vaskularnu propustljivost/preosjetljivost.

### #13 [patologija] NIJE OKEJ
**Pitanje:** Kakva može biti fiziološka hiperplazija, može li HPV izazvati hiperplaziju pločasto-slojevitog epitela kod bradavica, je li regeneracija jetre posredstvom citokina patološka hiperplazija i nastaje li hiperplazija srčanih mišićnih ćelija uslijed povećanog pritiska?
**Odgovor (postojeći):** Fiziološka hiperplazija može biti hormonska i kompenzatorna; HPV može dovesti do hiperplazije pločasto-slojevitog epitela kod bradavica; regeneracija jetre posredstvom citokina nije patološka hiperplazija; hiperplazija srčanih mišićnih ćelija ne nastaje uslijed povećanog pritiska.
**Zašto:** Višedijelno — četiri odvojena podpitanja u jednoj stavci, pretrpano za jedno ispitno pitanje.
**Alternativa:** Kakva može biti fiziološka hiperplazija i navedi po jedan primjer hormonske i kompenzatorne hiperplazije? (Hormonska — endometrij; kompenzatorna — regeneracija jetre.)

### #14 [patologija] NIJE OKEJ
**Pitanje:** Šta obilježava završnu fazu remodelovanja ECM-a kada je riječ o degradaciji kolagena metaloproteinazama i ćelijama koje luče MMP?
**Odgovor (postojeći):** U završnoj fazi remodelovanja ECM-a degradacija kolagena posredstvom metaloproteinaza nije dominantan proces, a MMP ne luče endotel i plazmociti.
**Zašto:** Neprecizno — pitanje je opskurno i dvojako negativno, a odgovor ne daje pozitivnu karakteristiku završne faze.
**Alternativa:** Tokom cijeljenja hirurške rane u ranoj fazi dominira razgradnja matriksa MMP-ovima, a kasnije ožiljak postaje sve čvršći. Šta se mijenja u odnosu sinteze i razgradnje kolagena u završnoj fazi i zašto rana jača? (Sinteza i umrežavanje kolagena nadmašuju razgradnju — MMP aktivnost opada, kolagen se stabilizuje i ožiljak dobija zateznu čvrstoću.)

### #15 [patologija] OKEJ
**Pitanje:** Šta sve dovodi do poremećaja vaskularne propustljivosti?
**Odgovor (postojeći):** Kontrakcija endotela i povećana propustljivost na venskom kraju, oštećenje endotela leukocitima, trauma i opekotine.

### #16 [patologija] OKEJ
**Pitanje:** Šta karakteriše radijacionu kancerogenezu u pogledu efekata UV i jonizujućeg zračenja na DNK?
**Odgovor (postojeći):** UV zračenje dovodi do pirimidinskih dimera u DNK, jonizujuće do prekida hromozoma, translokacija i tačkastih mutacija.

### #17 [patologija] OKEJ
**Pitanje:** Kod kakvih tumora se, prema diferentovanosti i stadijumu u trenutku postavljanja dijagnoze, sreće loša prognoza?
**Odgovor (postojeći):** Kod slabo diferentovanih tumora i velikog stadijuma u trenutku dijagnoze.

### #18 [patologija] NIJE OKEJ
**Pitanje:** Šta je najčešći poremećaj koji zahvata perikard, koji su najčešći tumori srca i za koje su tumore karakteristične „paukolike ćelije“?
**Odgovor (postojeći):** Najčešći poremećaj perikarda je uremija, najčešći tumori srca su metastatski, a „paukolike ćelije“ su karakteristične za rabdomiome.
**Zašto:** Višedijelno — tri nepovezana pitanja u jednoj stavci; uremija je uzrok uremičkog perikarditisa, a ne „najčešći poremećaj perikarda“.
**Alternativa:** Kod djeteta se u zidu srca nađe tumor čije ćelije imaju obilnu citoplazmu i produžetke poput paukove mreže, uz demonstrabilni glikogen. O kojem tumoru je riječ i zašto je njegova lokalizacija u srcu opasna i bez metastaza? (Rabdomiom — benigni tumor poprečnoprugastih mišića; u srcu izaziva opstrukciju protoka i aritmije.)

### #19 [patologija] NIJE OKEJ
**Pitanje:** Šta karakteriše Gudpaščerov sindrom, kako se nazivaju apikalne neoplazme pluća i da li bronhioalveolarni karcinom pluća invadira stromu?
**Odgovor (postojeći):** Kod Gudpaščerovog sindroma linearno taloženje imunoglobulina; apikalne neoplazme pluća su Penkostovi tumori; bronhioalveolarni karcinom ne invadira stromu.
**Zašto:** Višedijelno — tri nepovezana podpitanja (Goodpasture, Pancoast, bronhioalveolarni karcinom) u jednoj stavci.
**Alternativa:** Mladić kašlje krv, ima hematuriju i brzo progresivni glomerulonefritis; biopsija bubrega pokazuje linearno taloženje IgG duž glomerularne bazalne membrane. Koja antitijela su odgovorna i zašto su pluća i bubreg istovremeno zahvaćeni? (Anti-GBM antitijela na kolagen IV u glomerularnoj i alveolarnoj bazalnoj membrani — Goodpasturov sindrom.)

### #20 [patologija] OKEJ
**Pitanje:** Kakvu insuficijenciju kore nadbubrega izaziva Waterhouse-Fridrichsenov sindrom?
**Odgovor (postojeći):** Akutnu insuficijenciju kore nadbubrega.

### #21 [patologija] OKEJ
**Pitanje:** Koji tumori endokrinog pankreasa su najčešći?
**Odgovor (postojeći):** Insulinomi.

### #22 [patologija] NIJE OKEJ
**Pitanje:** Koja arteriolosklerotska promjena je karakteristična samo za dijabetes?
**Odgovor (postojeći):** Hijalina arterioskleroza eferentne arteriole.
**Zašto:** Neprecizno — hijalina arterioloskleroza kod dijabetesa zahvata i aferentnu i eferentnu arteriolu, pa tvrdnja o „samo eferentnoj“ uvodi u zabludu.
**Alternativa:** Kod dugogodišnjeg dijabetičara s proteinurijom biopsija bubrega pokazuje hijalino zadebljanje i aferentne i eferentne arteriole te nodularnu glomerulosklerozu. Zašto je zahvaćenost eferentne arteriole posebno karakteristična za dijabetes, za razliku od hipertenzivne nefroskleroze? (Dijabetesna hiperfiltracija i metabolička oštećenja zahvataju obje arteriole, uz Kimmelstiel-Wilsonove noduluse; hipertenzija pogađa uglavnom aferentnu.)

### #23 [patologija] NIJE OKEJ
**Pitanje:** Kako se naziva glatka površina mozga s odsustvom normalne naboranosti mozga?
**Odgovor (postojeći):** Lizoencefalija.
**Zašto:** Trivija — čista definicija opskurnog termina bez testiranja razumijevanja mehanizma ili kliničkog značaja.
**Alternativa:** Dijete ima tešku intelektualnu retardaciju i epilepsiju, a snimak mozga pokazuje glatku površinu bez vijuga. Koji poremećaj neuronske migracije to objašnjava i kakva je posljedica za kortikalnu organizaciju? (Poremećaj migracije neurona — izostanak girifikacije, korteks je zadebljan i loše organizovan.)

### #24 [patologija] OKEJ
**Pitanje:** Koje histološke promjene karakterišu psorijazu?
**Odgovor (postojeći):** Kogojeve pustule, Munroovi mikroapscesi i gubitak granuloznog sloja.

### #25 [patologija] OKEJ
**Pitanje:** Koji su makroskopski i mikroskopski nalazi karakteristični za parkinsonizam?
**Odgovor (postojeći):** Makroskopski bljedilo supstancije nigre; mikroskopski gubitak pigmentovanih neurona i Lewyjeva tijela.

### #26 [patologija] OKEJ
**Pitanje:** Koje su histološke karakteristike glioblastoma?
**Odgovor (postojeći):** Nekroze, proliferacija endotela i pseudopalisadizacija jedara.

### #27 [patologija] OKEJ
**Pitanje:** Čime je posredovana adhezija trombocita za ekstracelularni matriks?
**Odgovor (postojeći):** Fon Vilerbrandovim faktorom.

### #28 [patologija] OKEJ
**Pitanje:** Koje su karakteristike sistemskog lupusa?
**Odgovor (postojeći):** Libman-Saksov endokarditis, glomerulonefritis i keratokonjuktivitis.

### #29 [patologija] NIJE OKEJ
**Pitanje:** Šta je papilom?
**Odgovor (postojeći):** Benigni tumor porijekla skvamoznog epitela.
**Zašto:** Duplikat/trivija — čista definicija osnovnog pojma i očigledan duplikat pitanja o papilomima iz #10 u istom batchu.
**Alternativa:** Na koži prsta nastaje bradavica nakon inokulacije HPV-om, a mikroskopski se vidi proliferacija skvamoznog epitela s koilocitima nad fibrovasularnom drškom. Zašto je to benigna, a ne maligna epitelna proliferacija? (Uredna diferencijacija i odsustvo invazije i atipije uz HPV citopatski efekat — papilom/bradavica.)

### #30 [patologija] OKEJ
**Pitanje:** Koje su osobine apoptoze?
**Odgovor (postojeći):** Intenzivno acidofilna citoplazma, kondenzacija i fragmentacija jedra, izostanak upalnog procesa.

### #31 [patologija] OKEJ
**Pitanje:** Šta su epiteloidne ćelije?
**Odgovor (postojeći):** Aktivirani makrofagi.

### #32 [patologija] NIJE OKEJ
**Pitanje:** Kako se naziva proces zamjene jedne vrste zrelog tkiva ili ćelija drugom vrstom zrelog tkiva ili ćelija?
**Odgovor (postojeći):** Metaplazija.
**Zašto:** Trivija — čista definicija termina bez primjera ni razumijevanja adaptivnog značaja.
**Alternativa:** Kod bolesnika s hroničnim GERB-om biopsija donjeg jednjaka pokazuje cilindrični žljezdani umjesto pločastoslojevitog epitela. Zašto ta zamjena nastaje i zašto je klinički važna? (Adaptivna zamjena otpornijim epitelom na kiseli refluks — Barrettov jednjak, prekancerozno stanje za adenokarcinom.)

### #33 [patologija] NIJE OKEJ
**Pitanje:** Koji uticaj tumora na organizam je karakteristika isključivo malignih tumora?
**Odgovor (postojeći):** Kaheksija.
**Zašto:** Pogrešan/neprecizno — kaheksija nije isključiva za maligne tumore i može pratiti i velike benigne/hronične bolesti, pa tvrdnja „isključivo“ ne stoji.
**Alternativa:** Bolesnik s uznapredovalim karcinomom pankreasa gubi 15 kg, mišićnu masu i apetit uprkos ishrani. Koji humoralni medijatori pokreću to stanje i po čemu se razlikuje od obične pothranjenosti? (Kaheksija posredovana citokinima — TNF, IL-1, IL-6 — razgradnja mišića i masti nepopravljiva samo ishranom, za razliku od gladovanja.)

### #34 [patologija] NIJE OKEJ
**Pitanje:** Koji protein se nakuplja u matičnim ćelijama kada dolazi do njihove smanjene proliferativne sposobnosti, odnosno starenja ćelija?
**Odgovor (postojeći):** P16.
**Zašto:** Trivija — nabrajanje jednog opskurnog proteina starenja bez konteksta testira memorisanje, a ne razumijevanje.
**Alternativa:** Kod starijeg čovjeka hematopoetske matične ćelije sve slabije obnavljaju krv, a ćelije pokazuju znake senescencije. Koji mehanizmi — skraćivanje telomera i nakupljanje inhibitora ćelijskog ciklusa poput p16 — dovode do tog izlaska iz ciklusa? (Telomere se skraćuju pri diobama; p16 inhibira CDK4/6 i zaustavlja ćeliju u G1 — senescencija bez apoptoze.)

### #35 [patologija] NIJE OKEJ
**Pitanje:** Kod koje bolesti se pojavljuje „zvjezdasti“ oblik granuloma?
**Odgovor (postojeći):** Kod bolesti mačjeg ogreba.
**Zašto:** Trivija — opskurna eponimska asocijacija oblika granuloma bez mehanizma ni kliničkog konteksta.
**Alternativa:** Nekoliko sedmica nakon ogreba mačke dijete ima uvećan bolan limfni čvor u pazuhu, a biopsija pokazuje granulomatozni limfadenitis sa zvjezdastim mikroapscesima. Koji je uzročnik i kakav je tok bolesti? (Bartonella henselae; obično samoograničavajući limfadenitis.)

### #36 [patologija] NIJE OKEJ
**Pitanje:** Kod nakupljanja čega se pojavljuje „Xantom“?
**Odgovor (postojeći):** Kod nakupljanja holesterola.
**Zašto:** Trivija — jednoriječna definicijska asocijacija (i pogrešno pisan „Xantom“ umjesto ksantom) bez testiranja razumijevanja.
**Alternativa:** Kod pacijenta s porodičnom hiperholesterolemijom na tetivama šake i kapcima nastaju žućkaste čvorićaste lezije pune holesterolom opterećenih makrofaga. Šta su te lezije i zašto nastaju? (Ksantomi — depozit lipida iz povišenog LDL-a u makrofagima kože i tetiva, marker hronične hiperlipidemije.)
### #37 [patologija] OKEJ
**Pitanje:** Kakve ćelijske promjene u miokardu uzrokuje netretirana arterijska hipertenzija tokom nekoliko godina?
**Odgovor (postojeći):** Hipertrofija.

### #38 [patologija] NIJE OKEJ
**Pitanje:** Koji proces se dešava neposredno prije menstrualnog krvarenja?
**Odgovor (postojeći):** Apoptoza.
**Zašto:** Neprecizno — neposredno prije krvarenja dolazi do regresije/ishemije endometrijuma usljed pada progesterona i ljuštenja, pa je jednoznačan odgovor „apoptoza“ neprecizan.
**Alternativa:** Pacijentica 2 dana prije menstruacije ima grčeve i krvarenje kad nivo progesterona naglo padne. Koji događaj u endometrijumu neposredno pokreće ljuštenje i krvarenje? (kontrakcija spiralnih arterija, ishemija i nekroza funkcionalnog sloja)

### #39 [patologija] OKEJ
**Pitanje:** Šta karakteriše fibrinoidnu nekrozu?
**Odgovor (postojeći):** Nekrotični materijal sadrži depozite imunoloških kompleksa i fibrin.

### #40 [patologija] NIJE OKEJ
**Pitanje:** Koje promjene nastaju kao posljedica insuficijencije lijeve polovine srca?
**Odgovor (postojeći):** Kao posljedica insuficijencije lijeve polovine srca nastaju edem pluća, prisutnost „ćelija srčane mane“ u alveolama i zastojna hepatomegalija.
**Zašto:** Pogrešan dio odgovora — zastojna hepatomegalija i muškatna jetra posljedica su insuficijencije desnog, ne lijevog srca.
**Alternativa:** Kod pacijenta s mitralnom stenozom u ispljuvku se nalaze makrofagi opterećeni hemosiderinom, a jetra je normalna. Zašto se ti makrofagi javljaju i koja strana srca je zakazala? (hronični zastoj u plućnoj cirkulaciji, insuficijencija lijevog srca)

### #41 [patologija] OKEJ
**Pitanje:** Koje karakteristike su svojstvene megaloblastnoj anemiji?
**Odgovor (postojeći):** Karakteristika megaloblastne anemije je pojava hipersegmentiranih neutrofila, koja predstavlja najraniju promjenu u perifernoj krvi.

### #42 [patologija] OKEJ
**Pitanje:** Navedi onkogene među pojmovima HER2, gen Rb, PDGF i TGF beta.
**Odgovor (postojeći):** Onkogeni su HER2 i PDGF.

### #43 [patologija] OKEJ
**Pitanje:** Kod kojih ćelija se javlja puna aktivnost telomeraze, pri čemu se telomera u potpunosti obnavlja?
**Odgovor (postojeći):** Kod germinativnih ćelija.

### #44 [patologija] NIJE OKEJ
**Pitanje:** Na koji organ ili sistem vinil hlorid ima najviše utjecaja?
**Odgovor (postojeći):** Na kožu.
**Zašto:** Pogrešan odgovor — vinil hlorid je hepatokarcinogen i najteže oštećuje jetru, uzrokujući angiosarkom jetre.
**Alternativa:** Radnik 20 godina izložen vinil hloridu razvije hepatomegaliju i na CT-u multiple vaskularne lezije jetre. Najvjerovatniji tumor i organ koji je primarno oštećen su? (angiosarkom jetre)

### #45 [patologija] OKEJ
**Pitanje:** Koji tip amiloida se pojavljuje kod primarne amiloidoze?
**Odgovor (postojeći):** Kod primarne amiloidoze pojavljuje se AL tip amiloida.

### #46 [patologija] OKEJ
**Pitanje:** Kod kojeg autoimunog oboljenja se javlja „panus“?
**Odgovor (postojeći):** Panus se javlja kod reumatoidnog artritisa.

### #47 [patologija] OKEJ
**Pitanje:** Koje ćelije sadrže granule perforina i granizma?
**Odgovor (postojeći):** Granule perforina i granizma nalaze se kod CD8 T limfocita.

### #48 [patologija] NIJE OKEJ
**Pitanje:** Šta označava pojam choristom?
**Odgovor (postojeći):** Choristom označava heterotopni ostatak ćelija, odnosno urođenu anomaliju u kojoj se normalno tkivo nalazi na abnormalnoj lokaciji.
**Zašto:** Čista definicija opskurnog termina, bez provjere razumijevanja.
**Alternativa:** Kod novorođenčeta se u zidu želuca/submukoznom tkivu nađe normalno tkivo pankreasa, bez tumora i bez simptoma. Kako primijeniti razliku prema teratomu — šta je ovdje abnormalno i šta je normalno? (tkivo je normalno, abnormalna je samo lokacija — horistom, za razliku od teratoma gdje je tkivo samo po sebi neoplastično/ekstraembrionalno)

### #49 [patologija] OKEJ
**Pitanje:** Koji tumori najčešće nastaju kod oboljelih od AIDS-a?
**Odgovor (postojeći):** Najčešći tumori kod oboljelih od AIDS-a su Kapošijev sarkom, non-Hočkinov limfom i invazivni karcinom grlića materice.

### #50 [patologija] OKEJ
**Pitanje:** Koje su mikroskopske promjene na koži oboljelih od sistemske sklerodermije?
**Odgovor (postojeći):** Povećanje kompaktnog kolagena u dermisu, atrofija kožnih adneksa i zadebljanje zida dermalnih arteriola i kapilara.

### #51 [patologija] OKEJ
**Pitanje:** Koja imunska oboljenja su posredovana antiitjelima?
**Odgovor (postojeći):** Gravesova bolest i mijastenija gravis.

### #52 [patologija] NIJE OKEJ
**Pitanje:** Koji tumori spadaju među mješovite tumore?
**Odgovor (postojeći):** Pleomorfni adenom, Vilmsov tumor i Fibroadenom.
**Zašto:** Neprecizno — fibroadenom dojke nije klasičan primjer mješovitog tumora poput pleomorfnog adenoma i Wilmsovog tumora, pa odgovor zbunjuje.
**Alternativa:** Dijete od 3 godine ima palpabilnu abdominalnu masu i hematuriju; tumor sadrži i epitelne tubule i nezreli mezenhim. Zašto se ovaj tumor svrstava u mješovite i koji je to tumor? (sadrži epitelnа, stromalna i mišićna komponenta nephrogenog porijekla — Wilmsov tumor/nefroblastom)

### #53 [patologija] OKEJ
**Pitanje:** Koji poremećaji se smatraju preneoplastičnim?
**Odgovor (postojeći):** Preneoplastični poremećaji su hronični atrofični gastritis, hronični ulcerozni kolitis i ciroza jetre.

### #54 [patologija] OKEJ
**Pitanje:** Koji procesi mogu stvoriti predispoziciju za malignu transformaciju epitela?
**Odgovor (postojeći):** Hiperplazija i metaplazija.

### #55 [patologija] OKEJ
**Pitanje:** Koje su karakteristike ćelije pogođene nekrozom?
**Odgovor (postojeći):** Povećanje (bubrenje) ćelije, prekinuta ćelijska membrana i pinokinoza-karioreksa-karioliza.

### #56 [patologija] OKEJ
**Pitanje:** Za koje je infarkte karakteristična koagulaciona nekroza i šta se dešava s osnovnom tkivnom arhitektonikom?
**Odgovor (postojeći):** Koagulaciona nekroza karakteristična je za infarkte u solidnim organima osim mozga, a osnovna tkivna arhitektonika ostaje očuvana najmanje nekoliko dana.

### #57 [patologija] OKEJ
**Pitanje:** Koje se metode bojenja koriste za identifikaciju masti?
**Odgovor (postojeći):** Za identifikaciju masti koriste se Sudan IV i Oil-red bojenje.

### #58 [patologija] OKEJ
**Pitanje:** Šta karakteriše metastatsku kalcifikaciju?
**Odgovor (postojeći):** Metastatska kalcifikacija nastaje u stanju hiperkalcemije, u normalnim tkivima, a može biti uzrokovana intoksikacijom vitaminom D.

### #59 [patologija] NIJE OKEJ
**Pitanje:** Koje anomalije čine tetralogiju Falot?
**Odgovor (postojeći):** Tetralogiju Falot čine hipetrofija desne komore, ventrikularni septalni defekt i supravalvularna stenoza plućne valvule.
**Zašto:** Nepotpuno i neprecizno — nedostaje ključna komponenta, prejahana/divertirana aorta (overriding aorta), a stenoza je valvularna/infundibularna, ne supravalvularna.
**Alternativa:** Cijanotično novorođenče ima šum izbacivanja, na rendgenu srce oblika čizme, a ehokardiografija pokazuje VSD i stenozu izlaza desne komore. Koja četvrta anomalija objašnjava cijanozu i zašto je desna komora hipertrofirana? (prejahana aorta nad VSD-om omogućava desno-lijevo skretanje; hipertrofija je posljedica opterećenja zbog stenoze plućne arterije)

### #60 [patologija] NIJE OKEJ
**Pitanje:** Šta su Goseova bolest i mukopolisaharidoze?
**Odgovor (postojeći):** Goseova bolest i mukopolisaharidoze su bolesti lizozomskih nakupljanja.
**Zašto:** Glupo/trivija — pitanje je nejasno, ime je pogrešno („Goseova“ umjesto Gaucherova), a odgovor je generička definicija bez provjere znanja.
**Alternativa:** Odrasli pacijent s hepatosplenomegalijom, anemijom i koštanim bolovima ima makrofage s naboranom (‘izgužvanom’) citoplazmom zbog nakupljanja glukocerebrozida. Nedostatak kojeg enzima i koja bolest lizozomskog nakupljanja uzrokuju nalaz? (nedostatak beta-glukocerebrozidaze — Gaucherova bolest)

### #61 [patologija] OKEJ
**Pitanje:** Koja pojava predstavlja nakupljanje pigmenta?
**Odgovor (postojeći):** Antrakoza — nakupljanje ugljene prašine u makrofagima pluća.

### #62 [patologija] OKEJ
**Pitanje:** Kakva je uloga gena p53 i proteina BCL2 u regulaciji apoptoze?
**Odgovor (postojeći):** p53 je tumor-supresorski gen, a BCL2 djeluje anti-apoptotski.

### #63 [patologija] OKEJ
**Pitanje:** Kako su diferencirane ćelije benignih tumora?
**Odgovor (postojeći):** Ćelije benignih tumora su dobro diferencirane.

### #64 [patologija] OKEJ
**Pitanje:** Koja je antitrombotska osobina endotela?
**Odgovor (postojeći):** Spriječavanje agregacije trombocita.

### #65 [patologija] OKEJ
**Pitanje:** Šta je karakteristično za regeneraciju tkiva?
**Odgovor (postojeći):** Regeneracija tkiva je proces u kojem se oštećeno tkivo ispunjava istim tkivom.

### #66 [patologija] NIJE OKEJ
**Pitanje:** Šta ne može izazvati rupturu velikog krvnog suda i posljedično krvarenje?
**Odgovor (postojeći):** Tromboembolija krvnog suda.
**Zašto:** Zbunjujuće negativno pitanje („šta ne može“) koje testira formulaciju, a ne znanje.
**Alternativa:** Pacijent s puknutom aneurizmom aorte masivno krvari u retroperitoneum. Koji patološki proces je oslabio zid suda do rupture, za razliku od tromboembolije koja sud začepljuje ali ga ne razdvaja? (dilatacija i stanjenje zida aneurizme / cistična degeneracija medije i ateroskleroza)

### #67 [patologija] NIJE OKEJ
**Pitanje:** Kako infekcija H. pylori utiče na rizik od adenokarcinoma želuca, kako se naziva metastaza adenokarcinoma želuca u jajnike i koja je najčešća lokalizacija želuca?
**Odgovor (postojeći):** Infekcija H. pylori povećava rizik od nastanka adenokarcinoma želuca. Metastaza adenokarcinoma želuca jajnicima naziva se Krukenbergov tumor, a najčešća lokalizacija želuca je pilorus i antrum.
**Zašto:** Višedijelno — tri različita pitanja u jednom, pa se ne zna koji dio student ne zna.
**Alternativa:** Žena s virilizacijom i bilateralnim solidnim tumorima jajnika ima historiju karcinoma želuca s ćelijama pečatnog prstena. Kako bolest metastazira u jajnike i zašto ovu metastazu treba razlikovati od primarnog tumora jajnika? (translimfatična/peritonealna metastaza adenokarcinoma želuca — Krukenbergov tumor)

### #68 [patologija] NIJE OKEJ
**Pitanje:** Koja je povezanost ulceroznog kolitisa sa HLA-DRB, gdje se može javiti Kronova bolest i kakvi su Pec-Džegersovi polipi?
**Odgovor (postojeći):** Ulcerozni kolitis je povezan sa HLA-DRB. Kronova bolest se može javiti u bilo kojem dijelu GIT-a, a Pec-Džegersovi polipi su neoplasični polipi.
**Zašto:** Višedijelno i pogrešan odgovor — Peutz-Jeghersovi polipi su hamartomski, a ne neoplastični.
**Alternativa:** Višegodišnji proljevi, gubitak težine i fistule, lezije od usta do anusa s ‘popločanim’ (‘cobblestone’) izgledom — i zasebno, pacijent s pigmentacijom usana i hamartomskim polipima. Koja se bolest javlja bilo gdje u GIT-u, a koji polip nije neoplastičan? (Kronova bolest bilo gdje u GIT-u; Peutz-Jeghersov hamartomski polip)

### #69 [patologija] NIJE OKEJ
**Pitanje:** Šta je karakteristično za koloidni karcinom dojke u pogledu učestalosti i mogućnosti zamjene s fibroadenomima?
**Odgovor (postojeći):** Koloidni karcinom dojke je lako zamjenjiv sa fibroadenomima.
**Zašto:** Nepotpuno/neprecizno — izostavlja da je koloidni (mucinozni) karcinom rijedak i bolje prognoze, a sličnost fibroadenomu nije jedina ključna činjenica.
**Alternativa:** Žena od 65 godina ima spororastuću, dobro ograničenu masu dojke klinički nalik fibroadenomu, ali je na presjeku želatinozna i bogata sluzi. Zašto je ova vrsta karcinoma rijetko pogrešno procijenjena i kakva joj je prognoza? (oblikovanje sluzi je omeđava i oponaša fibroadenom, a mucinozni/koloidni karcinom ima relativno dobru prognozu)

### #70 [patologija] OKEJ
**Pitanje:** Na čemu se zasniva konačna dijagnoza maligniteta kod feohromocitoma?
**Odgovor (postojeći):** Konačna dijagnoza maligniteta kod feohromocitoma zasniva se na postojanju metastaza.

### #71 [patologija] OKEJ
**Pitanje:** Koje strukture su najčešće zahvaćene multiplom endokrinom neoplazijom tipa 2?
**Odgovor (postojeći):** Najčešće su zahvaćeni štitasta žlijezda, medula nadbubrežne žlijezde i paratireoidea.

### #72 [patologija] OKEJ
**Pitanje:** Koja gastrointestinalna oboljenja dovode do generalizovane osteoporoze?
**Odgovor (postojeći):** Do generalizovane osteoporoze dovode malnutricija, malapsorpcija i insuficijencija jetre.

### #73 [patologija] OKEJ
**Pitanje:** Koje su česte lokalizacije sekundarnog osteosarkoma?
**Odgovor (postojeći):** Česte lokalizacije sekundarnog osteosarkoma su karlica, femur i humerus.

### #74 [patologija] OKEJ
**Pitanje:** Šta su dermatofibromi?
**Odgovor (postojeći):** Dermatofibromi su dobro ograničeni benigni tumori, pokretni čvorići u dermisu i subkutisu, koji se liječe ekscizijom.

### #75 [patologija] NIJE OKEJ
**Pitanje:** Šta je diskeratoza?
**Odgovor (postojeći):** Diskeratoza je poremećena keratinizacija koja se javlja povremeno u pojedinačnim ćelijama ili grupama ćelija ispod granuloznog sloja.
**Zašto:** Čista definicija opskurnog termina — tipična trivija bez kliničkog konteksta.
**Alternativa:** U biopsiji planocelularnog epitela patolog vidi pojedinačne ćelije s eozinofilnom citoplazmom i piknotičnim jedrima ispod granuloznog sloja, bez invazije bazalne membrane. Kada je ovaj nalaz beznačajan, a kada (uz atipiju i poremećaj sazrijevanja) upućuje na preinvazivnu leziju? (izolovana diskeratoza bez atipije je benigna; uz poremećaj sazrijevanja i atipiju smatra se dijelom intraepitelne neoplazije/CIS)

### #76 [patologija] NIJE OKEJ
**Pitanje:** Koji se citokin otpušta prvi u kaskadi septičnog šoka?
**Odgovor (postojeći):** IL-6.
**Zašto:** Pogrešan odgovor — prvi i ključni proinflamatorni citokin u sepsi je TNF-alfa, potom IL-1, a IL-6 dolazi kasnije.
**Alternativa:** Sat nakon Gram-negativne sepse pacijent postaje hipotenzivan, a laboratorij pokazuje navalu TNF-alfa prije IL-6. Zašto TNF-alfa pokreće septični šok — koji endotelni i vazomotorni učinak ima kada dosegne sistemsku cirkulaciju? (TNF-alfa aktivira endotel, iNOS i vazodilataciju te povećava permeabilnost — rani medijator šoka)

### #77 [patologija] OKEJ
**Pitanje:** U kojim organima nastaju „bijeli“ infarkti?
**Odgovor (postojeći):** Bijeli infarkti nastaju u slezeni i bubregu.

### #78 [patologija] OKEJ
**Pitanje:** Kako se definiše infiltracija tumora?
**Odgovor (postojeći):** Infiltracija tumora je proboj tumorskih ćelija u dublje morfološke strukture organa i okolne organe.

### #79 [patologija] NIJE OKEJ
**Pitanje:** Koje komponente imaju antitrombotsko djelovanje?
**Odgovor (postojeći):** Antitrombotske komponente su Trombomobulin i t-PA.
**Zašto:** Neprecizno — „Trombomobulin“ je pogrešan termin (trombomodulin), a izostavljeni su ključni antitrombotski mehanizmi poput prostaciklina i heparin-sulfata.
**Alternativa:** Zašto intaktni endotel ne pokreće koagulaciju na svojoj površini — koji par receptor/enzim pretvara trombin iz prokoagulansa u antikoagulant aktivacijom proteina C? (trombomodulin veže trombin i s proteinom S aktivira protein C koji inaktivira Va i VIIIa)

### #80 [patologija] OKEJ
**Pitanje:** Koji faktori rasta djeluju na sintezu kolagena?
**Odgovor (postojeći):** Na sintezu kolagena djeluju PDGF i TGF beta.

### #81 [patologija] OKEJ
**Pitanje:** Koje komponente izgrađuju intersticijum?
**Odgovor (postojeći):** Intersticijum se sastoji od proteoglikana, elastina i hijaluronana.

### #82 [patologija] NIJE OKEJ
**Pitanje:** Koji tumori izazivaju hiperkalcemiju?
**Odgovor (postojeći):** Karcinom bubrega i karcinom jajnika.
**Zašto:** Neprecizno/pogrešno — karcinom jajnika nije klasičan uzrok humoralne hiperkalcemije maligniteta; navode se karcinom pluća (skvamozni), dojke, bubrega i multiplimijelom.
**Alternativa:** Pacijent s karcinomom pluća, hiperkalcemijom 3,2 mmol/L, niskim PTH i povišenim PTHrP — bez koštanih metastaza. Koji mehanizam uzrokuje hiperkalcemiju i koji histološki tip tumora je najčešće odgovoran? (humoralna hiperkalcemija od PTHrP — najčešće skvamozni karcinom pluća)

### #83 [patologija] OKEJ
**Pitanje:** Kod koje bolesti se u granulomima javljaju „zvjezdasti apscesi“?
**Odgovor (postojeći):** Zvjezdasti apscesi u granulomima javljaju se kod bolesti mačjeg ogreba.

### #84 [patologija] OKEJ
**Pitanje:** Koji sopstveni proteini se nenormalno ispoljavaju u tumorskim ćelijama?
**Odgovor (postojeći):** MAGE i BAGE.

### #85 [patologija] NIJE OKEJ
**Pitanje:** Na šta utiče smanjena translaciona represija?
**Odgovor (postojeći):** Smanjena translaciona represija utiče na smanjeno stvaranje onkopretina.
**Zašto:** Pogrešan odgovor — smanjena represija povećava, a ne smanjuje stvaranje onkoproteina.
**Alternativa:** Tumorska ćelija izgubi protein koji normalno blokira translaciju mRNA onkogena. Šta će se desiti s količinom onkoproteina i zašto to pogoduje tumoru? (povećava se translacija i količina onkoproteina — gubitak represije djeluje kao aktivacija onkogena)

### #86 [patologija] OKEJ
**Pitanje:** Koji proteini spadaju u grupu „BH3-only“?
**Odgovor (postojeći):** U grupu „BH3-only“ spadaju PUMA, BAD i BID.

### #87 [patologija] NIJE OKEJ
**Pitanje:** Koji inhibitori CDK pripadaju INK4 grupi?
**Odgovor (postojeći):** INK4 grupi pripadaju P15, P18 i P19.
**Zašto:** Nepotpuno — izostavljen je najvažniji član, p16^INK4a.
**Alternativa:** Kod pacijenta s melanomom nađena je delecija lokusa 9p21. Zašto gubitak tog lokusa ubrzava ćelijski ciklus — koji inhibitor CDK4/6 je izgubljen i što on normalno blokira? (p16^INK4a normalno blokira CDK4/6; gubitak uklanja kočnicu na Rb fosforilaciji i G1→S prijelazu)

### #88 [patologija] OKEJ
**Pitanje:** Koji su najznačajniji uzroci aneurizme aorte?
**Odgovor (postojeći):** Ateroskleroza i cistična degeneracija medije.

### #89 [patologija] OKEJ
**Pitanje:** Koji vaskulitisi su tipa nekrotizirajućeg zapaljenja?
**Odgovor (postojeći):** Nekrotizirajući vaskulitisi su poliarteritis nodosa, Vegenerova granulomatoza i mikroskopski poliangitis.

### #90 [patologija] NIJE OKEJ
**Pitanje:** Koji su najznačajniji uzroci aneurizne aorte?
**Odgovor (postojeći):** Najznačajniji uzroci aneurizne aorte su ateroskleroza i cistična degeneracija medije.
**Zašto:** Duplikat — isto pitanje i isti odgovor kao #88, uz pravopisnu grešku „aneurizne“.
**Alternativa:** Visoki mršavi mladić s dislokacijom očne leće razvije dilataciju uzlazne aorte i cističnu degeneraciju medije pred rupturu. Koji gen/poremećaj vezivnog tkiva je uzrok i zašto slabi medija? (Marfanov sindrom — mutacija fibrilina-1 slabi mediju aorte)

### #91 [patologija] NIJE OKEJ
**Pitanje:** Koji vaskulitisi pripadaju tipu nekrotizirajućeg zapaljenja?
**Odgovor (postojeći):** Vaskulitisi tipa nekrotizirajućeg zapaljenja su poliarteritis nodosa i mikroskopski poliangiitis.
**Zašto:** Duplikat — praktično isto pitanje kao #89 (uz užu listu bez Wegenerove granulomatoze).
**Alternativa:** Pacijent ima kožne čvorove, mononeuritis multipleks i aneurizme bubrežnih arterija, bez bolesti pluća i bez antitijela ANCA. Zašto se ovaj nekrotizirajući vaskulitis srednjih arterija razlikuje od granulomatoze s poliangiitisom? (poliarteritis nodoza zahvata srednje arterije, bez pluća i glomerula; Wegenerova granulomatoza je bolest malih sudova s granulomima disajnih puteva)

### #92 [patologija] NIJE OKEJ
**Pitanje:** Šta predstavlja komponentu Fon Hipel-Lindauve bolesti?
**Odgovor (postojeći):** Komponentu Fon Hipel-Lindauve bolesti predstavljaju kapilarni hemangiomi.
**Zašto:** Neprecizno — komponenta su hemangioblastomi (CNS, retine), a ne generički „kapilarni hemangiomi“, i pitanje je preširoko/generičko.
**Alternativa:** Pacijent s cerebelarnim hemangioblastomom, retinalnim angiomima i feohromocitomom nasljeđuje tumor-supresorski gen. Koji sindrom povezuje ove lezije i gubitak kojeg gena uklanja supresiju rasta? (von Hippel-Lindau — gubitak VHL gena stabilizira HIF i aktivira VEGF/angiogenezu)

### #93 [patologija] OKEJ
**Pitanje:** Koji su znaci insuficijencije desnog srca?
**Odgovor (postojeći):** Znaci insuficijencije desnog srca su zastoj u portnom venskom sistemu, muškatna jetra i zastojna splenomegalija.

### #94 [patologija] NIJE OKEJ
**Pitanje:** Koje su morfološke karakteristike tetralogije Fallot?
**Odgovor (postojeći):** Morfološke karakteristike tetralogije Fallot su: proksimalni dio arterije je uži od normalnog, postoji hipertrofija desne komore i srce ima oblik čizme.
**Zašto:** Duplikat i nepotpuno — isto kao #59, a izostavljeni su VSD i prejahana aorta.
**Alternativa:** Novorođenče s cijanozom ne reaguje na kisik, rendgen pokazuje ‘čizmasto’ srce, a auskultacija grubi sistolički šum. Zašto cijanoza nastaje tek kad stenoza plućne arterije nadjača sistemski otpor i kakav je VSD pritom? (desno-lijevo skretanje kroz VSD zbog stenoze plućne arterije i prejahane aorte; hipertrofija desne komore je kompenzatorna)
# Evaluacija batch_02 (ID 95–149)

### #95 [patologija] OKEJ
**Pitanje:** Pseudomembranozno zapaljenje predstavlja vrstu kojeg zapaljenja?
**Odgovor (postojeći):** Pseudomembranozno zapaljenje je vrsta fibrinoznog zapaljenja.

### #96 [patologija] OKEJ
**Pitanje:** Koji tumori nastaju iz masnog tkiva?
**Odgovor (postojeći):** Lipom i liposarkom.

### #97 [patologija] OKEJ
**Pitanje:** Koje organe i strukture zahvata cistična fibroza?
**Odgovor (postojeći):** Cistična fibroza zahvata pankreas, pluća i debelo crijevo.

### #98 [patologija] NIJE OKEJ
**Pitanje:** Kako se definišu hiperemija i kongestija i čime završava dugotrajna pasivna hiperemija?
**Odgovor (postojeći):** Hiperemija je aktivan proces i posljedica povećanog arterijskog priliva, dok je kongestija pasivan proces i posljedica poremećene venske drenaže. Dugotrajna pasivna hiperemija završava fibrozom zahvaćenog tkiva.
**Zašto:** Višedijelno pitanje — dvije definicije plus ishod dugotrajne kongestije u jednom upitu.
**Alternativa:** Pacijent sa srčanom insuficijencijom ima hladnu, cijanotičnu i otečenu nogu, dok drugi sa upalom ima toplu i crvenu nogu — koji je proces kod kojeg i zašto? (Crvena topla noga je hiperemija zbog povećanog arterijskog priliva; hladna cijanotična otečena noga je kongestija zbog poremećene venske drenaže.)

### #99 [patologija] OKEJ
**Pitanje:** Koje bolesti su posredovane T-limfocitima?
**Odgovor (postojeći):** Kontaktni dermatitis i dijabetes tipa 1.

### #100 [patologija] OKEJ
**Pitanje:** Koji tumori mogu imati bifazičnu diferencijaciju?
**Odgovor (postojeći):** Bifazičnu diferencijaciju mogu imati sinovijalni sarkom i mezoteliom.

### #101 [patologija] OKEJ
**Pitanje:** Koje bolesti kože su okarakterisane stvaranjem plikova?
**Odgovor (postojeći):** Pemfigus i dermatitis herpetiformis.

### #102 [patologija] OKEJ
**Pitanje:** Koji tumori spadaju u tumore porijekla krvnih sudova?
**Odgovor (postojeći):** U tumore porijekla krvnih sudova spadaju Kapošijev sarkom, glomus tumor i hemangioendoteliom.

### #103 [patologija] NIJE OKEJ
**Pitanje:** Šta čini Tetralogiju Fallot?
**Odgovor (postojeći):** Ventrikularni septalni defekt i subventrikularna stenoza plućne valvule.
**Zašto:** Pogrešan/nepotpun odgovor — navedene su samo dvije od četiri komponente tetralogije.
**Alternativa:** Novorođenče ima cijanozu koja se pogoršava pri plaču, šum nad plućnom arterijom i na rendgenu „čizmicu“ srca — koja anomalija primarno uzrokuje cijanozu i zašto? (Stenoza izlaznog trakta desne komore/plućna stenoza tjera krv kroz VSD desno-lijevo, pa u sistemsku cirkulaciju ulazi deoksigenirana krv.)

### #104 [patologija] OKEJ
**Pitanje:** Opišite osnovne karakteristike ćelijskog ciklusa.
**Odgovor (postojeći):** Ćelijski ciklus predstavlja slijed događaja koji kontrolišu replikaciju DNK i mitozu i sastoji se od 4 faze. Kada ćelija jednom uđe u S fazu, DNK se replikuje i ćelija napreduje kroz G2 fazu i mitozu.

### #105 [patologija] OKEJ
**Pitanje:** Koja tkiva su permanentna?
**Odgovor (postojeći):** Permanentna tkiva su srčano mišićno tkivo i neuroni.

### #106 [patologija] OKEJ
**Pitanje:** Koji unutrašnji faktori utiču na proces reparacije?
**Odgovor (postojeći):** Na proces reparacije od unutrašnjih faktora utiču šećerna bolest i glukokortikoidi.

### #107 [patologija] OKEJ
**Pitanje:** Koje stanje može biti uzrok respiratornih simptoma kod pacijenta sa multiplom traumom i prelomima desne natkoljenice, potkoljenice i nadlaktice?
**Odgovor (postojeći):** Masna embolija (embolia oleosa).

### #108 [patologija] OKEJ
**Pitanje:** Navedi glavne sastojke bazalne membrane.
**Odgovor (postojeći):** Glavni sastojci bazalne membrane su nefebrilarni kolagen tipa IV i laminin.

### #109 [patologija] OKEJ
**Pitanje:** Navedi stanja zbog kojih nastaju edemi uslijed smanjenog osmotskog pritiska.
**Odgovor (postojeći):** Edemi zbog smanjenog osmotskog pritiska nastaju kod difuzne bolesti jetre, nefrotskog sindroma i proteinske malnutricije.

### #110 [patologija] OKEJ
**Pitanje:** Navedi ćelije koje igraju ključnu ulogu u procesu zarastanja povrede (angiogeneza, proliferacija fibroblasta, produkcija kolagena).
**Odgovor (postojeći):** Makrofagi.

### #111 [patologija] OKEJ
**Pitanje:** Pomoću kojih molekula se leukociti u inflamaciji pod djelovanjem medijatora čvrsto vezuju za endotelne ćelije?
**Odgovor (postojeći):** Integrini.

### #112 [patologija] OKEJ
**Pitanje:** Koji je ključni hemijski medijator u nastanku granuloma u tuberkulozi (tuberkulum)?
**Odgovor (postojeći):** Ključni hemijski medijator je interferon gama (IFN-γ).

### #113 [patologija] NIJE OKEJ
**Pitanje:** Šta karakteriše ćelijski ciklus i kako se odvija?
**Odgovor (postojeći):** Tačne su tvrdnje da ćelijski ciklus predstavlja slijed događaja koji kontrolišu replikaciju DNK i mitozu, da se sastoji iz 4 faze, te da nakon ulaska ćelije u S fazu dolazi do replikacije DNK i napredovanja kroz G2 fazu i mitozu.
**Zašto:** Duplikat pitanja #104 iz ovog batcha (ista tema i gotovo identičan odgovor).
**Alternativa:** Ćelija je završila sintezu DNK, sadržaj DNK joj je udvostručen, ali se još nije podijelila — u kojoj je fazi i šta mora uslijediti prije mitoze? (U G2 fazi; prvo mora doći do provjere oštećenja DNK i pripreme za mitozu, pa tek onda nastupa dioba.)

### #114 [patologija] OKEJ
**Pitanje:** Koje bolesti spadaju u bolesti posredovane antitijelima (tip II preosjetljivosti)?
**Odgovor (postojeći):** Gudpaščerov sindrom, mijastenija gravis i perniciozna anemija.

### #115 [patologija] OKEJ
**Pitanje:** Šta je hamartom?
**Odgovor (postojeći):** Hamartom je tumor građen od neorganizovanog tkiva koji potiče sa mjesta gdje se ta promjena nalazi.

### #116 [patologija] OKEJ
**Pitanje:** Na koje tri načina tumor supresorski gen p53 spriječava neoplastičnu transformaciju?
**Odgovor (postojeći):** Privremenim zaustavljanjem ćelijskog ciklusa, trajnim zaustavljanjem ćelijskog ciklusa i otpočinjanjem programirane ćelijske smrti.

### #117 [patologija] NIJE OKEJ
**Pitanje:** Šta je karakteristično za retinoblastom?
**Odgovor (postojeći):** Mikroskopski se karakteriše Omer-Rajtovim pseudorozetama i obično se dijagnostikuje prije 4. godine.
**Zašto:** Pogrešan odgovor — svežnjeve Flekner-Vinterštajnerove (Flexner-Wintersteiner) rozete karakterišu retinoblastom, dok su Homer-Rajtove rozete tipične za neuroblastom/meduloblastom.
**Alternativa:** Dijete od 2 godine ima bijeli odsjaj zjenice (leukokoriju), a histologija tumora mrežnjače pokazuje rozete oko centralnog lumena s cilijarnim nastavcima — kako se razlikuju od Homer-Wrightovih rozeta neuroblastoma? (Retinoblastom ima Flexner-Wintersteinerove rozete s centralnim lumenom, dok Homer-Wrightove (u neuroblastomu) imaju centralno klupko neurona bez lumena.)

### #118 [patologija] OKEJ
**Pitanje:** Koja su dva najčešća benigna tumora dječije dobi?
**Odgovor (postojeći):** To su hemangiomi i limfangiomi.

### #119 [patologija] OKEJ
**Pitanje:** Kod kojeg stanja se viđaju uvećana, masno izmijenjena jetra i atrofija sluznice tankog crijeva sa gubitkom resica i mikrovilusa?
**Odgovor (postojeći):** Kod kvašiorkora.

### #120 [patologija] OKEJ
**Pitanje:** Kazeozna nekroza je varijanta koje vrste nekroze?
**Odgovor (postojeći):** Kazeozna nekroza je varijanta koagulacione nekroze.

### #121 [patologija] OKEJ
**Pitanje:** Koje su osobine postmortalnog koaguluma?
**Odgovor (postojeći):** Postmortalni koagulum je gladak, rastegljiv i staklast; nije fiksiran za zid krvnog suda i nije trošan.

### #122 [patologija] OKEJ
**Pitanje:** Nakupljanjem koje tvari se odlikuje Gošeova bolest?
**Odgovor (postojeći):** Gošeova bolest se odlikuje nakupljanjem lipida.

### #123 [patologija] NIJE OKEJ
**Pitanje:** Kakvo je oštećenje ćelije kod nekroze?
**Odgovor (postojeći):** Nekroza je ireverzibilno oštećenje ćelije.
**Zašto:** Trivija — pitanje traži samo pridjev „ireverzibilno“ bez testiranja razumijevanja.
**Alternativa:** Kako se nekroza razlikuje od apoptoze po reverzibilnosti i izgledu ćelije? (Nekroza je ireverzibilno oštećenje s bubrenjem ćelije i rupturom membrane, a apoptoza programirana smrt ćelije bez zapaljenja.)

### #124 [patologija] OKEJ
**Pitanje:** Koje osobine ima organ sa arterijskom mnogokrvnošću?
**Odgovor (postojeći):** Organ ima zategnute kapsule, topliji je i pojačanog vaskularnog crteža.

### #125 [patologija] OKEJ
**Pitanje:** U kojim uslovima se razvija crveni infarkt?
**Odgovor (postojeći):** Crveni infarkt se razvija zbog venske okluzije, u tkivima sa dvostrukom cirkulacijom i kada u tkivu postoji prethodna kongestija.

### #126 [patologija] OKEJ
**Pitanje:** Koje grupe medijatora su najvažnije u reakcijama rane preosjetljivosti – I tip preosjetljivosti?
**Odgovor (postojeći):** Najvažnije grupe medijatora su vazoaktivni amini oslobođeni iz granularnih depoa, novosintetisani lipidni medijatori (prostaglandini i leukotrijeni) i citokini.

### #127 [patologija] OKEJ
**Pitanje:** Čime je karakterisan morfološki izgled oštećenja uzrokovanih imunim kompleksima?
**Odgovor (postojeći):** Akutnim nekrotizirajućim vaskulitisom, pojavom mikrotromba i ishemijskom nekrozom.

### #128 [patologija] OKEJ
**Pitanje:** Koje se promjene na srcu javljaju kod sistematskog lupus eritematozusa?
**Odgovor (postojeći):** Kod sistematskog lupus eritematozusa na srcu se javljaju miokarditis u vidu nespecifičnog mononuklearnog infiltrata, lezije valvula u vidu Libman-Saksovog endokarditisa i fibrinoidni perikarditis.

### #129 [patologija] OKEJ
**Pitanje:** Koji tip nekroze se nalazi u centru reumatoidnih subkutanih nodulusa?
**Odgovor (postojeći):** Fibrinoidna nekroza.

### #130 [patologija] OKEJ
**Pitanje:** Koji su najčešći tipovi malignih tumora kod pacijenata oboljelih od AIDS-a?
**Odgovor (postojeći):** Kapošijev sarkom, Ne-Hočkinov limfom i karcinom grlića materice.

### #131 [patologija] OKEJ
**Pitanje:** Navedite karakteristike amiloidoze.
**Odgovor (postojeći):** Amiloidoza je oboljenje povezano sa brojnim nasljednim i inflamatornim bolestima, karakteriše se ekstracelularnim taloženjem depozita fibrilarnih proteina i može biti sistemska ili lokalizovana.

### #132 [patologija] NIJE OKEJ
**Pitanje:** Koje vrste polipa debelog crijeva su neoplastične?
**Odgovor (postojeći):** Neoplastični polipi debelog crijeva su adenomatozni i vilozni polipi.
**Zašto:** Neprecizno — vilozni polip je vrsta adenomatoznog polipa, a izostavljeni su drugi neoplastični (npr. sesilni nazubljeni) tipovi.
**Alternativa:** Kod kolonoskopije nađena su dva polipa: glatki polip s peteljkom građen od tubularnih žlijezda i mekani sesilni polip građen od viloznih resica — koji nosi veći maligni potencijal i zašto? (Vilozni adenom ima veći maligni potencijal jer ima veću površinu displastičnog epitela i obično je veći.)

### #133 [patologija] OKEJ
**Pitanje:** Koje karakteristike odlikuju difuzni karcinom želuca?
**Odgovor (postojeći):** Difuzni karcinom želuca karakterišu mutacije E-kadherina, ćelije „pečatnog prstena“ i infiltrativni način rasta.

### #134 [patologija] OKEJ
**Pitanje:** Koji tumor štitne žlijezde potiče od C ćelija?
**Odgovor (postojeći):** Medularni karcinom.

### #135 [patologija] NIJE OKEJ
**Pitanje:** Koje su karakteristike neoproliferativne retinopatije kao očne komplikacije dijabetesa?
**Odgovor (postojeći):** Zadebljanje kapilara mrežnjače (mikroangiopatija) i krvarenja u mrežnjači ili ispred nje.
**Zašto:** Neprecizno — ključne lezije su mikroaneurizme, tačkasta krvarenja i tvrdi eksudati uz zadebljanje bazalne membrane kapilara, a ne „zadebljanje kapilara“.
**Alternativa:** Pacijent sa dugogodišnjim dijabetesom na fundusu ima mikroaneurizme, tačkasta krvarenja i tvrde eksudate, ali bez novih sudova — u kojoj je fazi retinopatije i zašto još nema neovaskularizacije? (U neproliferativnoj fazi; neovaskularizacija nastaje tek progresijom ishemije i oslobađanjem VEGF-a u proliferativnoj fazi.)

### #136 [patologija] NIJE OKEJ
**Pitanje:** Šta je karakteristično za Ewingov sarkom?
**Odgovor (postojeći):** Ewingov sarkom je maligni tumor malih okruglih ćelija koji zahvata kosti i meka tkiva. Karakteristične su hromozomske translokacije i prisustvo Homer-Wrightovih pseudorozeta.
**Zašto:** Pogrešan odgovor — Homer-Wrightove rozete nisu karakteristika Ewingovog sarkoma (tipične su za neuroblastom); bitna je translokacija t(11;22).
**Alternativa:** Adolescent sa bolnim otokom femura i biopsijom „malih plavih okruglih ćelija“ — kako razlikovati Ewingov sarkom od neuroblastoma i koji nalaz to potvrđuje? (Ewingov sarkom potvrđuje translokacija t(11;22) EWS-FLI1 i odsustvo Homer-Wrightovih rozeta, za razliku od neuroblastoma.)

### #137 [patologija] OKEJ
**Pitanje:** Koji su tumori glijalnih ćelija?
**Odgovor (postojeći):** Fibrilarni astrocitom, ependimom i oligodendrogliom.

### #138 [patologija] OKEJ
**Pitanje:** Šta je kriptorhizam?
**Odgovor (postojeći):** Kriptorhizam je izostanak spuštanja testisa u skrotalnu kesu.

### #139 [patologija] OKEJ
**Pitanje:** Za koji tumor su karakteristična Šiler-Duvalova tijela?
**Odgovor (postojeći):** Šiler-Duvalova tijela su histološka karakteristika tumora žumanjčane kese.

### #140 [patologija] NIJE OKEJ
**Pitanje:** Za koji karcinom se Gilsonov sistem koristi kao metod određivanja histološkog gradusa?
**Odgovor (postojeći):** Gilsonov sistem je metod određivanja histološkog gradusa karcinoma prostate.
**Zašto:** Neprecizno — sistem se zove Gleasonov (odnosno Gleason skor), a ne Gilsonov, pa pitanje studentu daje pogrešan naziv.
**Alternativa:** Pacijentu sa karcinomom prostate biopsija daje Gleason skor 8 (4+4) — šta taj skor govori o agresivnosti tumora i zašto je važniji od same dijagnoze karcinoma? (Gleason skor zbraja dva dominantna histološka gradusa i ukazuje na slabu diferenciranost/agresivniji tumor, što usmjerava liječenje i prognozu.)

### #141 [patologija] NIJE OKEJ
**Pitanje:** Koji tumori mogu uzrokovati pseudomiksom peritoneuma?
**Odgovor (postojeći):** Pseudomiksom peritoneuma mogu uzrokovati mucinozni tumor jajnika i Krukenbergov tumor.
**Zašto:** Neprecizno — Krukenbergov tumor je metastaza karcinoma želuca u jajnik i nije klasični uzročnik pseudomiksoma peritoneuma; najčešće je riječ o mucinoznom tumoru slijepog crijeva (i jajnika).
**Alternativa:** Pacijent ima progresivnu distenziju abdomena, a na operaciji se nalazi velika količina želeaste mucinozne mase u peritoneumu bez jasnog tumora jajnika — odakle najvjerovatnije potiče i zašto je jajnik često sekundarno zahvaćen? (Najčešće iz mucinoznog adenokarcinoma slijepog crijeva koji perforira i „sije“ mucin po peritoneumu; jajnici mogu biti zahvaćeni sekundarno/implantacijom.)

### #142 [patologija] OKEJ
**Pitanje:** Šta karakteriše skirozni karcinom dojke?
**Odgovor (postojeći):** Skirozni karcinom dojke karakteriše obilna fibrozna stroma.

### #143 [patologija] OKEJ
**Pitanje:** U kojem tipu tumora štitaste žlijezde se mogu javiti psamomska tjelašca?
**Odgovor (postojeći):** Psamomska tjelašca se mogu javiti u papilarnom karcinomu štitaste žlijezde.

### #144 [patologija] OKEJ
**Pitanje:** Kod koje bolesti se na prstima javljaju Heberdenovi čvorovi?
**Odgovor (postojeći):** Heberdenovi čvorovi na prstima javljaju se kod osteoartritisa.

### #145 [patologija] NIJE OKEJ
**Pitanje:** Koje su posljedice malapsorpcije?
**Odgovor (postojeći):** Mogu nastati anemija, krvarenje i amenoreja.
**Zašto:** Neprecizno/generičko — nabrojane posljedice su nepotpun i nespecifičan spisak bez mehanizma (nedostatak vitamina/minerala).
**Alternativa:** Zašto malapsorpcija dovodi do anemije i krvarenja? (Zbog poremećene apsorpcije željeza/folata/B12 nastaje anemija, a zbog malapsorpcije vitamina K poremećena je koagulacija.)

### #146 [patologija] OKEJ
**Pitanje:** Šta karakteriše Kronovu bolest?
**Odgovor (postojeći):** Kronovu bolest karakterišu segmentno zahvatanje crijeva, stvaranje fistula i fisura te transmuralno zapaljenje zida crijeva.

### #147 [patologija] OKEJ
**Pitanje:** Gdje se MALT limfom u probavnom traktu najčešće javlja?
**Odgovor (postojeći):** MALT limfom u probavnom traktu najčešće se javlja u želucu.

### #148 [patologija] NIJE OKEJ
**Pitanje:** Koje su karakteristike portne hipertenzije?
**Odgovor (postojeći):** Karakteristike portne hipertenzije su ascites, kongestivna splenomegalija i hepatična encefalopatija.
**Zašto:** Nepotpuno — izostavljene su ezofagealne varice s krvarenjem, najvažnija i životno ugrožavajuća posljedica portne hipertenzije.
**Alternativa:** Pacijent sa cirozom povraća svježu krv, ima splenomegaliju i ascites — kako portna hipertenzija uzrokuje svaku od ovih pojava? (Varice nastaju kao kolaterale portalne cirkulacije i pucaju; splenomegalija i ascites posljedica su kongestije i hipoalbuminemije/retencije natrija.)

### #149 [patologija] OKEJ
**Pitanje:** Koje su histološke karakteristike virusnog hepatitisa?
**Odgovor (postojeći):** Histološke karakteristike virusnog hepatitisa mogu biti „pjeskovita“ jedra, holestaza i balonska degeneracija hepatocita.
### #150 [patologija] OKEJ
**Pitanje:** Koje su histološke karakteristike hroničnog pankreatitisa?
**Odgovor (postojeći):** Fibroza i mononuklearna zapaljenska reakcija.

### #151 [patologija] NIJE OKEJ
**Pitanje:** Šta je pleomorfni adenom?
**Odgovor (postojeći):** Pleomorfni adenom je benigni tumor pljuvačnih žlijezda.
**Zašto:** Trivija/defnicija opskurnog termina bez testiranja znanja o građi, toku ili dijagnozi.
**Alternativa:** Pacijent ima sporo rastuću bezbolnu masu parotidne žlijezde; hirurg je odstranio samo čvor, a tumor se vratio. Zašto recidivira i ukoliko se razlikuje od pravih cista? (pleomorfni adenom: epitelne i mezenhimalne strukture u miksokondroidnom matriksu, a pseudopodiji probijaju nepotpunu čahuru pa enukleacija ostavlja ćelije)

### #152 [patologija] OKEJ
**Pitanje:** Kod kojih bolesti i stanja se nalazi hijalina arterioskleroza?
**Odgovor (postojeći):** Hijalina arterioskleroza nalazi se kod benigne nefroskleroze, u sklopu mikroangiopatije kod šećerne bolesti i kod hronične arterijske hipertenzije.

### #153 [patologija] NIJE OKEJ
**Pitanje:** Kakva je uloga genetike u nastanku aneurizme aorte i da li je disekcija aorte uvijek povezana s dilatacijom lumena aorte?
**Odgovor (postojeći):** Postoji genetička predispozicija za nastanak aneurizme aorte, a disekcija aorte nije uvijek povezana s dilatacijom lumena aorte.
**Zašto:** Višedijelno — dva odvojena pitanja u jednom.
**Alternativa:** Visoki mladić s Marfanovim habitusom i iznenadnom bolom u prsima — fundalni nalaz je dilacija aorte. Koji protein/mišićni defekt slabi mediju aorte i predisponira za aneurizmu/disekciju? (poremećaj fibrilina-1 i cistična medijalna nekroza zida aorte)

### #154 [patologija] OKEJ
**Pitanje:** Proširenje sa oživljavanjem vazdušnih puteva karakteristika je koje bolesti?
**Odgovor (postojeći):** Emfizema.

### #155 [patologija] NIJE OKEJ
**Pitanje:** Koji medijatori zapaljenja ne učestvuju u akutnoj fazi astme?
**Odgovor (postojeći):** Transformišući faktor rasta B i faktor tumorske nekroze.
**Zašto:** Zbunjujuće negativno pitanje i neprecizan odgovor — TNF-α sudjeluje u upali kod teške astme, a TGF-β je povezan s remodeliranjem.
**Alternativa:** Koji medijatori dominiraju u kasnoj fazi alergijske astme i remodeliranju disajnih puteva? (IL-4, IL-5, IL-13, TGF-β)

### #156 [patologija] NIJE OKEJ
**Pitanje:** Šta može izazvati Pankostov tumor?
**Odgovor (postojeći):** Pankostov tumor može izazvati sindrom vene kave.
**Zašto:** Pogrešan/neprecizan odgovor — Pancoastov tumor (apex pluća) tipično izaziva Pancoastov sindrom (bol u ramenu/ruci, Hornerov sindrom, destrukciju rebara), dok je sindrom gornje šuplje vene prije posljedica medijastinalne mase.
**Alternativa:** Koji klinički sindrom tipično izaziva tumor apeksa pluća (Pancoastov tumor)? (bol u ramenu i ruci po ulnarnom nervu, Hornerov sindrom i destrukcija prvih rebara/pršljenova)

### #157 [patologija] NIJE OKEJ
**Pitanje:** Šta je karakteristično za Langerhansova ostrvca i acinuse u ranijoj fazi hroničnog pankreatitisa, te postoji li genetička osnova za hronični pankreatitis?
**Odgovor (postojeći):** Langerhansova ostrvca su relativno pošteđena, a broj acinusa je smanjen u ranijoj fazi hroničnog pankreatitisa. Hronični pankreatitis ima genetičku osnovu.
**Zašto:** Višedijelno — tri pitanja u jednom.
**Alternativa:** Zašto se endokrina funkcija pankreasa duže očuva od egzokrine kod hroničnog pankreatitisa? (Langerhansova ostrvca su relativno pošteđena dok acinusi propadaju)

### #158 [patologija] NIJE OKEJ
**Pitanje:** Koji su benigni mezenhimalni tumori bubrega?
**Odgovor (postojeći):** Benigni mezenhimalni tumori bubrega su angiolejomiom, fibrom i lipom.
**Zašto:** Neprecizno — navedeno je nepotpuno i bez ključne osobine angiomiolipoma (i myelolipom/onko...), a spisak je čista memorija bez konteksta.
**Alternativa:** Na CT-u bubrega nađena je oštro ograničena heterogena masa s područjima makroskopske masti, bez kalcijuma i metastaza. U čemu je razlika prema svijetloćelijskom karcinomu i zašto se prati veličina? (angiomiolipom je benigni mezenhimalni tumor od krvnih sudova, glatkih mišića i masti, često kod tuberozne skleroze; velike lezije nose rizik krvarenja)

### #159 [patologija] OKEJ
**Pitanje:** Koji faktori čine Virhovljevu trijadu?
**Odgovor (postojeći):** Staza ili turbulencija krvotoka, hiperkoagulabilnost krvi i oštećenje endotela.

### #160 [patologija] NIJE OKEJ
**Pitanje:** Koje kliničke znakove ima pacijent u hipovolemijskom i kardiogenom šoku?
**Odgovor (postojeći):** Pacijent ima hipotenziju, tahipneju, te kožu koja je siva, hladna i ljepljiva.
**Zašto:** Višedijelno/neprecizno — spaja dvije vrste šoka i daje samo zajedničke znakove, a pita se kao da treba razlikovati znake.
**Alternativa:** Po čemu se klinički razlikuje kardiogeni od hipovolemijskog šoka uz prisutnu hipotenziju? (kardiogeni: povišen venski pritisak, edem pluća, topao periferni otpor uz lošu pumpu; hipovolemijski: nizak venski pritisak, suhe sluznice)

### #161 [patologija] NIJE OKEJ
**Pitanje:** U osnovi koje promjene se može razviti maligna alteracija?
**Odgovor (postojeći):** Maligna alteracija se može razviti u osnovi hiperplazije.
**Zašto:** Neprecizno — maligna alteracija tipično nastaje iz displazije/neoplazije, a ne golog hiperplaziranja; pojam je nejasan bez konteksta.
**Alternativa:** Biopsija grlića materice pokazuje epitel s gubitkom poretka ćelija, nuklearnom atipijom kroz punu debljinu i bez invazije bazalne membrane. Zašto se ova promjena smatra prekanceroznom, a ne benignom hiperplazijom? (displazija visokog stepena/carcinoma in situ — klonalna atipija s visokim rizikom prelaska u invazivni karcinom)

### #162 [patologija] OKEJ
**Pitanje:** Koji biohemijski mehanizmi učestvuju u oštećenju ćelijske membrane?
**Odgovor (postojeći):** Smanjena sinteza fosfolipida, poremećaj citoskeleta i raspadni produkti lipida.

### #163 [patologija] OKEJ
**Pitanje:** Koji se pigment dokazuje histohemijskim bojenjem pruskim plavim?
**Odgovor (postojeći):** Hemosiderin.

### #164 [patologija] OKEJ
**Pitanje:** Šta karakteriše gnojni eksudat?
**Odgovor (postojeći):** Gnojni eksudat karakteriše izlivanje tečnosti u kojoj se nalazi dosta neutrofilnih granulocita.

### #165 [patologija] OKEJ
**Pitanje:** Koji su histološki oblici adenokarcinoma pluća?
**Odgovor (postojeći):** Histološki oblici adenokarcinoma pluća su acinusni, papilarni i solidni.

### #166 [patologija] OKEJ
**Pitanje:** Koja su tri histološka tipa nazofaringealnog karcinoma?
**Odgovor (postojeći):** Tri histološka tipa nazofaringealnog karcinoma su keratinizirajući planocelularni karcinom, nekeratinizirajući planocelularni karcinom i nediferentovani karcinom.

### #167 [patologija] OKEJ
**Pitanje:** Kako se histološki karakteriše membranoproliferativni glomerulonefritis?
**Odgovor (postojeći):** Histološki se karakteriše uvećanim glomerulima, zadebljanom glomerularnom bazalnom membranom i naglašenim lobularnim izgledom glomerula.

### #168 [patologija] OKEJ
**Pitanje:** Koji tumor bubrega često invadira renalnu venu?
**Odgovor (postojeći):** Svijetloćelijski karcinom bubrega.

### #169 [patologija] OKEJ
**Pitanje:** Koja su najčešća mjesta gdje metastazira karcinom želuca?
**Odgovor (postojeći):** Najčešća mjesta metastaziranja karcinoma želuca su Firhovljev čvor i jajnici.

### #170 [patologija] OKEJ
**Pitanje:** Koji su glavni mehanički uzroci opstrukcije crijeva?
**Odgovor (postojeći):** Glavni mehanički uzroci opstrukcije crijeva su volvulus, intususcepcija i adhezije.

### #171 [patologija] OKEJ
**Pitanje:** Koje su makroskopske karakteristike ulceroznog kolitisa?
**Odgovor (postojeći):** Makroskopske karakteristike ulceroznog kolitisa su difuzne lezije, tanak zid crijeva i odsustvo dilatacije.

### #172 [patologija] OKEJ
**Pitanje:** U koje organe i strukture najčešće metastazira karcinom debelog crijeva?
**Odgovor (postojeći):** Karcinom debelog crijeva najčešće metastazira u jetru, pluća i limfne čvorove.

### #173 [patologija] OKEJ
**Pitanje:** Koje su odlike Burkittovog limfoma?
**Odgovor (postojeći):** Visoki mitotski indeks, histološki izgled zvjezdanog neba i povezanost sa translokacijama MYC gena.

### #174 [patologija] OKEJ
**Pitanje:** Šta karakteriše promjene i osobine ARDS-a?
**Odgovor (postojeći):** ARDS karakterišu hijaline membrane, presudna uloga neutrofila u patogenezi i histološki difuzno alveolarno oštećenje.

### #175 [patologija] OKEJ
**Pitanje:** Šta je karakteristično za Gudpaščerov sindrom?
**Odgovor (postojeći):** Karakteristični su rapidno progresivni proliferativni glomerulonefritis, intersticijski hemoragijski pneumonitis i linearni način taloženja imunoglobulina.

### #176 [patologija] OKEJ
**Pitanje:** Kod kojih bolesti nastaju multifokalne destruktivne koštane lezije?
**Odgovor (postojeći):** Multifokalne destruktivne koštane lezije nastaju kod Leterer-Siverove bolesti kao posebnog tipa histiocitoze Langerhansovih ćelija, diseminovanih metastaza karcinoma dojke ili prostate i multiplog mijeloma.

### #177 [patologija] OKEJ
**Pitanje:** Koje karakteristike odlikuju dijabetes tipa II?
**Odgovor (postojeći):** Dijabetes tipa II karakteriše rezistencija na insulin u skeletnim mišićima i masnom tkivu, kao i odsustvo antitijela na B-ćelije Langerhansovih ostrvaca.

### #178 [patologija] NIJE OKEJ
**Pitanje:** Šta je uzrok psorijaze i koji je karakterističan histološki nalaz kod lichen planusa?
**Odgovor (postojeći):** Psorijaza je posljedica poremećaja imunskog sistema u kojem limfociti luče citokine koji izazivaju proliferaciju keratinocita. Za lichen planus karakterističan je gust, trakast infiltrat limfocita duž spoja epitela i dermisa.
**Zašto:** Višedijelno — dvije nepovezane bolesti u jednom pitanju.
**Alternativa:** Pacijent sa svrbežnim ljubičastim poligonalnim papulama fleksornih strana zgloba i Wickhamovim prugama ima dermoskopski trakast infiltrat. Koji ćelijski napad na bazalni sloj keratinocita objašnjava ovaj izgled? (limfocitni napad na bazalni sloj epitela uz diskoidnu degeneraciju keratinocita — lichen planus)

### #179 [patologija] NIJE OKEJ
**Pitanje:** Kako se naziva kombinacija nekroze i truležne upale?
**Odgovor (postojeći):** Kombinacija nekroze i truležne upale naziva se gangrena.
**Zašto:** Trivija/defnicija opskurnog termina bez testiranja razumijevanja.
**Alternativa:** Dijabetičar ima suho, crno i bezbolno stopalo s jasnom demarkacijskom linijom. Šta se patološki dogodilo i zašto je tkivo suho, za razliku od vlažne gangrene? (suha gangrena — koagulativna nekroza uslijed ishemije i dehidracije, bez dominantne putrefakcije)

### #180 [patologija] NIJE OKEJ
**Pitanje:** Koji tumor ne nastaje primarno u mozgu?
**Odgovor (postojeći):** Meningiom.
**Zašto:** Pogrešan odgovor — meningiom jeste primarni tumor intrakranijalno (iz meningi), a bez ponuđenih opcija pitanje je besmisleno.
**Alternativa:** Sporo rastuća intrakranijalna lezija uz tvrdu moždanu opnu, bez izraženog edema okolnog mozga i s duralnim „repom“ na snimku. Odakle potiče i zašto je primarni, a ne metastatski tumor mozga? (meningiom iz arahnoidealnih ćelija paučnice — primarni tumor ovojnica, raste ekspanzivno uz kompresiju)

### #181 [patologija] OKEJ
**Pitanje:** Koje promjene mogu biti prekancerozne?
**Odgovor (postojeći):** Atrofija, metaplazija i displazija.

### #182 [patologija] OKEJ
**Pitanje:** Koji su simptomi nefrotskog sindroma?
**Odgovor (postojeći):** Jaka proteinurija, hipoalbuminemija i izraženi edemi.

### #183 [patologija] OKEJ
**Pitanje:** Koje morfološke promjene odgovaraju hroničnom pijelonefritisu?
**Odgovor (postojeći):** Hroničnom pijelonefritisu odgovaraju neujednačene ožiljne promjene bubrežne karlice i čašice, te fibroza intersticijuma sa zapaljenskim infiltratom u kome dominiraju limfociti i plazmociti.

### #184 [patologija] NIJE OKEJ
**Pitanje:** Navedi familijarne tumorske sindrome.
**Odgovor (postojeći):** Fon Hipel-Lindova bolest, neurofibromatoza tipa 1 i tipa 2 i tuberkulozna skleroza.
**Zašto:** Pogrešan odgovor — „tuberkulozna skleroza“ ne postoji, radi se o tuberoznoj sklerozi, a naziv je i fon Hipel–Lindau pogrešno naveden.
**Alternativa:** Pacijent od 32 godine ima bilateralne multiple ciste i svijetloćelijski karcinom bubrega, hemangioblastom retine i feokromocitom. Koji tumorski supresorski gen je izgubljen i kako to objašnjava tumore na više organa? (von Hippel–Lindauova bolest, gubitak VHL gena na hromosomu 3p)

### #185 [patologija] OKEJ
**Pitanje:** Šta uzrokuje simptome meningioma?
**Odgovor (postojeći):** Simptomi meningioma posljedica su povišenog intrakranijalnog pritiska i žarišnih promjena nastalih kompresijom moždanog parenhima.

### #186 [patologija] OKEJ
**Pitanje:** Za koju tumorsku tvorevinu su karakteristične histološke strukture nezrelih somatskih elemenata?
**Odgovor (postojeći):** Za teratom.

### #187 [patologija] NIJE OKEJ
**Pitanje:** Kod koje vrste mole dolazi do infiltracije hidropski uvećanih horionskih čupica u mišićni zid materice i da li je ta pojava prisutna kod kompletne hidatiformne mole?
**Odgovor (postojeći):** Infiltracija hidropski uvećanih horionskih čupica u mišićni zid materice karakteristična je za invazivnu molu. Kod kompletne hidatiformne mole nema infiltracije miometrija.
**Zašto:** Višedijelno — dva pitanja u jednom.
**Alternativa:** Mjesec dana nakon molarne trudnoće pacijentica krvari, β-hCG ponovno raste, a ultrazvuk pokazuje masu koja prodire u mišićni zid materice. Koja komplikacija je nastala i po čemu se razlikuje od kompletne mole koja ostaje unutar kavuma? (invazivna mola — čupice infiltriraju miometrij i mogu metastazirati; kompletna mola ne ulazi u miometrij)

### #188 [patologija] OKEJ
**Pitanje:** Za koji karcinom se koristi Glisonov sistem kao metod određivanja histološkog gradusa?
**Odgovor (postojeći):** Glisonov sistem se koristi za određivanje histološkog gradusa karcinoma prostate.

### #189 [patologija] OKEJ
**Pitanje:** Koje bolesti spadaju u inflamatorne bolesti crijeva?
**Odgovor (postojeći):** U inflamatorne bolesti crijeva spadaju Crohnova bolest i ulcerozni kolitis.

### #190 [patologija] OKEJ
**Pitanje:** Koja vrsta ciroze nastaje uslijed smanjene dugotrajne venske mnogokrvnosti jetre?
**Odgovor (postojeći):** Zastojna ciroza.

### #191 [patologija] NIJE OKEJ
**Pitanje:** Šta je nakupljanje žuči u trbušnoj duplji?
**Odgovor (postojeći):** Nakupljanje žuči u trbušnoj duplji je cholascos.
**Zašto:** Trivija/defnicija opskurnog termina (cholascus/bilijarni ascites) — puko memorisanje rijetke riječi.
**Alternativa:** Pacijent je nakon traume imao zelenu tečnost u trbušnoj duplji i hemijski peritonitis. Kako je žuč dospjela u peritoneum i zašto izaziva tešku upalu? (bilijarni ascites nakon rupture žučnog mjehura/žučnih puteva — žučne kiseline iritiraju peritoneum)

### #192 [patologija] OKEJ
**Pitanje:** Koji su maligni tumori nosnih šupljina epitelnog porijekla?
**Odgovor (postojeći):** Karcinom prijelaznih ćelija, planocelularni karcinom i anaplastični karcinom.

### #193 [patologija] OKEJ
**Pitanje:** Koje su lokalne komplikacije akutnog faringitisa?
**Odgovor (postojeći):** Lokalne komplikacije akutnog faringitisa su flegmona i peritonzilarni apsces.

### #194 [patologija] NIJE OKEJ
**Pitanje:** Šta je povećanje količine vazduha u plućima?
**Odgovor (postojeći):** Povećanje količine vazduha u plućima je Emphysema pulmonis.
**Zašto:** Duplikat pitanja #154 (emfizem) i čista definicija.
**Alternativa:** Pušač od 65 godina ima progresivnu dispneju, buregrudi koš i hiperinflaciju pluća na RTG-u, ali malo kašlja. Koja destrukcija plućnog parenhima objašnjava ove nalaze i gubitak elastičnog oporavka? (emfizem — trajno proširenje vazdušnih prostora uz destrukciju alveolarnih zidova)

### #195 [patologija] OKEJ
**Pitanje:** Kao komplikacija kojih stanja najčešće nastaje tromboembolija pluća?
**Odgovor (postojeći):** Tromboembolija pluća najčešće nastaje kao komplikacija tromboze dubokih vena donjih ekstremiteta i tromboze vena male karlice.

### #196 [patologija] NIJE OKEJ
**Pitanje:** Šta sve može izazvati stvaranje neointime?
**Odgovor (postojeći):** Stvaranje neointime mogu izazvati infekcija, zapaljenje i imunološko oštećenje.
**Zašto:** Neprecizno — odgovor je općenit i ne navodi glavni kontekst (oštećenje endotela nakon angioplastike/stenta, transplantacija).
**Alternativa:** Mjesecima nakon koronarne angioplastike balonom pacijent ponovno razvija anginu bez tromba, samo zadebljanje intime. Koji reparacijski proces sužava lumen i može li se spriječiti stentom koji ispušta antiproliferativni lijek? (neointima — migracija i proliferacija glatkomišićnih ćelija medije nakon oštećenja endotela; lijek suzbija proliferaciju)

### #197 [patologija] NIJE OKEJ
**Pitanje:** Šta karakteriše masne pruge?
**Odgovor (postojeći):** Masne pruge uzrokuju poremećaj protoka krvi.
**Zašto:** Pogrešan odgovor — masne pruge su početne aterosklerotske lezije s lipidima u makrofazima (pjenušavim ćelijama) i ne uzrokuju poremećaj protoka.
**Alternativa:** Na obdukciji adolescenta koji je poginuo u saobraćajnoj nesreći nađene su žute linearne lezije uz aortu koje ne sužavaju lumen. Zašto se ove lezije smatraju početnim i potencijalno reverzibilnim, za razliku od ateroma odraslih? (masne pruge — pjenušavi makrofazi opterećeni lipidima u intimi, bez fibroze i kalcifikacije)

### #198 [patologija] OKEJ
**Pitanje:** Čime se karakteriše hiperplastična arterioskleroza?
**Odgovor (postojeći):** Hiperplastična arterioskleroza se karakteriše koncentričnim zadebljanjem zida arteriola.

### #199 [patologija] NIJE OKEJ
**Pitanje:** Koje su karakteristike i uzroci aneurizme?
**Odgovor (postojeći):** Aneurizme najčešće nastaju zbog ateroskleroze, a mogu biti uzrokovane i infekcijom (sifilis); aterosklerotske promjene su najčešće na luku aorte.
**Zašto:** Višedijelno/neprecizno — miješa uzroke i lokalizaciju, a aterosklerotske aneurizme su najčešće u abdominalnoj aorti, ne na luku.
**Alternativa:** Stariji muškarac pušač ima pulsirajuću abdominalnu masu i arterijsku hipertenziju; ultrazvuk pokazuje aneurizmu infrarenalne aorte od 6 cm. Koji proces slabi zid i zašto je praćenje veličine ključno? (aterosklerotska aneurizma — degeneracija medije/elastina; rizik rupture raste s promjerom)

### #200 [patologija] OKEJ
**Pitanje:** Koje su osobine polyarteritis nodosa?
**Odgovor (postojeći):** Polyarteritis nodosa je sistemski vaskulitis i često je praćen fibrinoidnom nekrozom.

### #201 [patologija] OKEJ
**Pitanje:** Koje su patohistološke i makroskopske promjene karakteristične za malignu nefrosklerozu?
**Odgovor (postojeći):** Fibrinoidna nekroza arteriola i tačkaste, petehijalne hemoragije na površini korteksa.
# Evaluacija batch_04 (id 202–250)

### #202 [patologija] NIJE OKEJ
**Pitanje:** Šta je uzrok, s čim je povezana i kakve se promjene vide na bubrezima kod autozomno recesivne policistične bolesti bubrega?
**Odgovor (postojeći):** Mutacija PKHD1 gena; povezana sa multiplim cistama jetre; u korteksu i meduli brojne male ciste.
**Zašto:** Pretrpano višedijelno pitanje (gen + asocijacija + morfologija) u jednoj stavci.
**Alternativa:** Koji gen je mutiran kod autozomno recesivne policistične bolesti bubrega? (PKHD1)

### #203 [patologija] NIJE OKEJ
**Pitanje:** Koje histološke osobine karakterišu membranozni glomerulonefritis?
**Odgovor (postojeći):** Lobaran izgled glomerula, leukocitna infiltracija i proliferacija mezanglijskih i endotelnih ćelija.
**Zašto:** Pogrešan odgovor — opisuje membranoproliferativni, a ne membranozni GN (zadebljanje glomerularne bazalne membrane sa spike depozita).
**Alternativa:** Koja je vodeća histološka promjena kod membranoznog glomerulonefritisa? (Difuzno zadebljanje glomerularne bazalne membrane uz subepitelne IgG depozite)

### #204 [patologija] OKEJ
**Pitanje:** Koji tip tumora bubrega najčešće invadira renalnu venu?
**Odgovor (postojeći):** Svijetloćelijski (clear cell) karcinom bubrega.

### #205 [patologija] OKEJ
**Pitanje:** Kako se naziva glomerulonefritis koji je poznat i kao „bolest gustih depozita“?
**Odgovor (postojeći):** Membranoproliferativni glomerulonefritis tip II.

### #206 [patologija] OKEJ
**Pitanje:** Koji su poremećaji razvoja crijeva?
**Odgovor (postojeći):** Atrezija, malrotacija, Hirschsprungova bolest i Meckelov divertikul.

### #207 [patologija] NIJE OKEJ
**Pitanje:** Koje su komplikacije hroničnog peptičnog ileusa želuca?
**Odgovor (postojeći):** Krvarenje, perforacija, penetracija i maligna alteracija.
**Zašto:** Neprecizno formulirano — „peptični ileus želuca“ nije standardni entitet; odgovor se odnosi na komplikacije peptičnog ulkusa.
**Alternativa:** Koje su klasične komplikacije hroničnog peptičnog ulkusa želuca/dvanaestopalačnog crijeva? (Krvarenje, perforacija, penetracija i maligna alteracija)

### #208 [patologija] NIJE OKEJ
**Pitanje:** Šta je chylascos?
**Odgovor (postojeći):** Nakupljanje limfe u trbušnoj duplji.
**Zašto:** Trivija — definiranje opskurnog termina bez testiranja razumijevanja.
**Alternativa:** Kod rupture torakalnog voda najvjerovatnije ćemo naći koji nalaz u abdomenu? (Ahilozni ascites — mliječnu tečnost bogatu trigliceridima)

### #209 [patologija] OKEJ
**Pitanje:** Koji su uzroci mehaničkog ileusa?
**Odgovor (postojeći):** Opturacija, volvulus i intususcepcija.

### #210 [patologija] NIJE OKEJ
**Pitanje:** Navedi poremećaje cirkulacije jetre.
**Odgovor (postojeći):** Infarkt jetre, pelioza jetre i Budd-Chiarijev sindrom.
**Zašto:** Neprecizno i heterogeno — miješa infarkt, peliozu i vensku kongestiju bez jasne teme.
**Alternativa:** Šta uzrokuje Budd-Chiarijev sindrom? (Tromboza hepatičnih vena s posljedičnom kongestijom i hepatičnom insuficijencijom)

### #211 [patologija] OKEJ
**Pitanje:** Koji oblici oštećenja glomerula nastaju dejstvom antitijela?
**Odgovor (postojeći):** Odlaganje imunskih kompleksa i oštećenje antitijelima in situ unutar glomerula.

### #212 [patologija] NIJE OKEJ
**Pitanje:** Šta nije karakteristično za urotelni karcinom mokraćne bešike?
**Odgovor (postojeći):** Nije karakteristično obolijevanje žena u reproduktivnom dobu niti da karcinomi niskog gradusa rastu ravno i duboko infiltriraju mišić; to je odlike visokog gradusa.
**Zašto:** Zbunjujuće negativno i višedijelno pitanje s dvije negirane tvrdnje u odgovoru.
**Alternativa:** Koja je najčešća demografska karakteristika urotelnog karcinoma mokraćne bešike? (Stariji muškarci, pušači)

### #213 [patologija] OKEJ
**Pitanje:** Koje su morfološke promjene karakteristične za hronični pijelonefritis?
**Odgovor (postojeći):** Neujednačene ožiljne promjene bubrežne karlice i čašica i fibroza intersticijuma sa zapaljenskim infiltratom (limfociti i plazmociti).

### #214 [patologija] NIJE OKEJ
**Pitanje:** Kakav je odnos bronhopulmonalne displazije i neonatalnog sindroma respiratornog distresa, te šta uzrokuje površinski pritisak u alveolama?
**Odgovor (postojeći):** BPD nije uzrok NRDS-a, a površinski pritisak ne dovodi do emfizema s nedovoljnom ventilacijom i hipoksemijom.
**Zašto:** Višedijelno, zbunjujuće i odgovor je gotovo besmislena negacija bez jasnog epigeme.
**Alternativa:** Koja je glavna komplikacija/posljedica ventilacije nedonoščeta s respiratornim distres sindromom? (Bronhopulmonalna displazija)

### #215 [patologija] NIJE OKEJ
**Pitanje:** Šta je važna mikroskopska osobina planocelularnog karcinoma kože i kakve su karakteristike bazocelularnog karcinoma kože?
**Odgovor (postojeći):** Keratinizacija (planocelularni); bazocelularni je najčešći maligni tumor čovjeka, lokalno agresivan, rijetko metastazira.
**Zašto:** Višedijelno — dvije potpuno različite teme kožnih karcinoma u jednom pitanju.
**Alternativa:** Koja je važna mikroskopska osobina planocelularnog karcinoma kože? (Keratinizacija / keratinski biseri)

### #216 [patologija] NIJE OKEJ
**Pitanje:** Koje su osnovne karakteristike osteohondroma, gigantocelularnih tumora kosti i mikroskopske slike osteosarkoma?
**Odgovor (postojeći):** Osteohondrom je hrskavicom prekriven benigni tumor; gigantocelularni tumori obično nemaju maligne kliničke osobine; Homer-Wright rozete nisu karakteristične za osteosarkom.
**Zašto:** Pretrpano trodijelno pitanje o tri različita koštana tumora.
**Alternativa:** Šta mikroskopski karakteriše osteosarkom? (Maligni osteoid koji proizvode tumorske ćelije)

### #217 [patologija] OKEJ
**Pitanje:** Koji tumori spadaju u tumore porijekla parenhima mozga?
**Odgovor (postojeći):** Astrocitom, oligodendrogliom i meduloblastom.

### #218 [patologija] NIJE OKEJ
**Pitanje:** Šta ne spada u česte lokalne kliničke manifestacije invazivnog karcinoma dojke?
**Odgovor (postojeći):** Lak bol u dojci i sekrecija tečnosti slične mlijeku.
**Zašto:** Zbunjujuće negativno pitanje bez jasnog pozitivnog epigeme; odgovor nabraja odsustva umjesto znanja.
**Alternativa:** Koja je najčešća klinička manifestacija invazivnog karcinoma dojke? (Bezbolna tvrda kvržica s retrakcijom kože/bradavice)

### #219 [patologija] OKEJ
**Pitanje:** Koja promjena u sluznici želuca neposredno prethodi prekancerskoj displaziji sluznice želuca?
**Odgovor (postojeći):** Intestinalna metaplazija.

### #220 [patologija] OKEJ
**Pitanje:** Šta je karakteristično za urotelni karcinom (karcinom prelaznog epitela)?
**Odgovor (postojeći):** Invazivni karcinomi urotela imaju dva morfološka oblika: papilarni i zaravnjeni.

### #221 [patologija] NIJE OKEJ
**Pitanje:** Šta važi za pneumonije?
**Odgovor (postojeći):** S. pneumoniae uzročnik >90% lobarnih pneumonija; organizacija eksudata može dovesti do fibroze; kod imunokompromitovanih invazivna aspergiloza/kandidijaza.
**Zašto:** Višedijelno — tri nepovezane tvrdnje o pneumonijama u jednom pitanju.
**Alternativa:** Koji je najčešći uzročnik lobarne pneumonije? (Streptococcus pneumoniae)

### #222 [patologija] OKEJ
**Pitanje:** U koju grupu tumora spadaju embrionalni karcinom i horiokarcinom?
**Odgovor (postojeći):** Tumori germinativnih ćelija (jajnika/testisa).

### #223 [patologija] NIJE OKEJ
**Pitanje:** Čime se može komplikovati salpingitis?
**Odgovor (postojeći):** Razvojem pelvične zapaljenske bolesti.
**Zašto:** Neprecizno/cirkularno — salpingitis je komponenta PID-a, a ne komplikacija; klinički važne posljedice su adhezije i neplodnost.
**Alternativa:** Koja je najvažnija dugoročna posljedica salpingitisa? (Tubarna neplodnost zbog adhezija / ektopična trudnoća)

### #224 [patologija] NIJE OKEJ
**Pitanje:** Za koju je bolest karakterističan nagli početak bezbolne makroskopske hematurije?
**Odgovor (postojeći):** Nefrolitijaza.
**Zašto:** Pogrešan odgovor — bezbolna makroskopska hematurija klasično upućuje na urotelni karcinom; nefrolitijaza daje bolnu hematuriju s renalnom kolikom.
**Alternativa:** Kod kojeg tumora je klasičan znak bezbolna makroskopska hematurija? (Karcinom mokraćne bešike / urotelni karcinom)

### #225 [patologija] OKEJ
**Pitanje:** Koje su histološke promjene karakteristične za Hašimotov tireoiditis?
**Odgovor (postojeći):** Infiltracija mononuklearnim zapaljenskim infiltratom i prisustvo oksifilnih (Hürthle) ćelija.

### #226 [patologija] OKEJ
**Pitanje:** Koji limfom ima histološku sliku „izgled zvjezdanog neba“?
**Odgovor (postojeći):** Burkitov limfom.

### #227 [patologija] OKEJ
**Pitanje:** U kojim tumorima može postojati bifazična diferencijacija?
**Odgovor (postojeći):** Sinovijalni sarkom i mezoteliom.

### #228 [patologija] OKEJ
**Pitanje:** Šta karakteriše patogenezu emfizema?
**Odgovor (postojeći):** Višak ćelijskih proteaza, nizak nivo antiproteaza i višak kiseoničnih grupa (proteazno/antiproteazni disbalans).

### #229 [patologija] NIJE OKEJ
**Pitanje:** Koji tumor bubrega se javlja u dječijem uzrastu?
**Odgovor (postojeći):** Adenosarkom (Wilmsov tumor).
**Zašto:** Pogrešan/neprecizan odgovor — Wilmsov tumor je nefroblastom, a ne adenosarkom.
**Alternativa:** Koji je najčešći maligni tumor bubrega u dječijem uzrastu? (Nefroblastom / Wilmsov tumor)

### #230 [patologija] OKEJ
**Pitanje:** Koji glomerulonefritis se ne javlja u okviru sistemskog lupus eritematodesa?
**Odgovor (postojeći):** Poststreptokokni glomerulonefritis.

### #231 [patologija] OKEJ
**Pitanje:** Koji tumor testisa je benigni?
**Odgovor (postojeći):** Zreli teratom.

### #232 [patologija] OKEJ
**Pitanje:** U kojim stanjima se najčešće javlja nekroza papila bubrega?
**Odgovor (postojeći):** Najčešće kod dijabetičara i u sklopu generalizovane ateroskleroze.

### #233 [patologija] NIJE OKEJ
**Pitanje:** Koji tumori jajnika potiču od epitelnih ćelija?
**Odgovor (postojeći):** Brennerov tumor, mucinozni cistaadenokarcinom i Krukenbergov tumor.
**Zašto:** Pogrešan odgovor — Krukenbergov tumor je metastaza karcinoma pečastih ćelija (obično želuca) u jajnik, nije primarni epitelni tumor jajnika.
**Alternativa:** Koji su primarni epitelni tumori jajnika? (Seriozni i mucinozni cistadenomi/karcinomi, endometrioidni i Brennerov tumor)

### #234 [patologija] NIJE OKEJ
**Pitanje:** Koji tumori testisa su maligni?
**Odgovor (postojeći):** Yolk sac tumor, nezreli teratom, horiokarcinom i seminom.
**Zašto:** Duplikat/inverzija pitanja #231 u istom batchu provjerava istu činjenicu suprotnim smerom.
**Alternativa:** Koji tumor testisa se najčešće javlja kod mladih odraslih muškaraca? (Seminom)

### #235 [patologija] NIJE OKEJ
**Pitanje:** Navedi maligne tumore porijekla štitaste žlijezde.
**Odgovor (postojeći):** Anaplastični karcinom.
**Zašto:** Nepotpuno/pogrešan odgovor — izostavlja najčešće karcinome štitaste žlijezde (papilarni, folikularni, medularni).
**Alternativa:** Koji je najčešći maligni tumor štitaste žlijezde? (Papilarni karcinom)

### #236 [patologija] OKEJ
**Pitanje:** Šta je aneurizma?
**Odgovor (postojeći):** Ograničeno proširenje lumena arterije.

### #237 [patologija] NIJE OKEJ
**Pitanje:** Koja stanja predstavljaju komplikacije infarkta miokarda?
**Odgovor (postojeći):** Stvaranje parijetalnih tromba na endokardu i hronična aneurizma.
**Zašto:** Nepotpuno — izostavlja ključne smrtonosne komplikacije (kardiogeni šok, ruptura zida/septuma, tamponada, aritmije).
**Alternativa:** Koja je najčešća rana komplikacija infarkta miokarda? (Aritmije / kardiogeni šok kod opsežnog infarkta)

### #238 [patologija] OKEJ
**Pitanje:** Koja mutacija je prisutna u većini GIST tumora?
**Odgovor (postojeći):** Somatska mutacija gena c-KIT (CD117).

### #239 [patologija] NIJE OKEJ
**Pitanje:** Kakvo je nasljeđivanje Vilsonove bolesti, gdje se najviše nakuplja bakar, gdje je lokalizovan odgovorni gen, koji je sinonim za ovu bolest i na čemu se ne zasniva biohemijska dijagnoza?
**Odgovor (postojeći):** AR poremećaj; bakar u jetri, mozgu i oku; gen na hromozomu 13; hepatolentikularna degeneracija; ne zasniva se na povećanju ceruloplazmina.
**Zašto:** Pretrpano petodijelno pitanje (nasljeđivanje + organ + lokus + sinonim + negativna dijagnostika).
**Alternativa:** Kako se nasljeđuje Vilsonova bolest i gdje se nakuplja bakar? (AR; jetra, mozak/bazalne ganglije i kornea — Kayser-Fleischerov prsten)

### #240 [patologija] OKEJ
**Pitanje:** Koje stanje karakteriše masna promjena jetre i encefalopatija?
**Odgovor (postojeći):** Rajov (Reyeov) sindrom.

### #241 [patologija] NIJE OKEJ
**Pitanje:** Koje histološke osobine su karakteristične za membranoznoproliferativni glomerulonefritis?
**Odgovor (postojeći):** Lobularni izgled glomerula, leukocitna inflamacija te proliferacija mezangijskih i endotelnih ćelija.
**Zašto:** Duplikat/konfuzija s #203 — isti opis se ovdje (ispravno) veže za MPGN, što pokazuje da je par pitanja zbunjujuće unakrsno povezan; na ispitu bi se postavilo jedno, ne oba.
**Alternativa:** Koja histološka slika je tipična za membranoproliferativni GN? (Lobularni glomerul sa mezangijskom proliferacijom — „tram-track“ bazalna membrana)

### #242 [patologija] NIJE OKEJ
**Pitanje:** Koje manifestacije čine Hačinosov trijas?
**Odgovor (postojeći):** Rupičasti centralni sjekutići, intersticijalni keratitis i neurogena gluvoća.
**Zašto:** Trivija — nabrajanje opskurnog eponimnog trijasa (kongenitalni sifilis) bez kliničkog konteksta.
**Alternativa:** Koji je klasičan znak kongenitalnog sifilisa na zubima? (Hutchinsonovi zubi)

### #243 [patologija] NIJE OKEJ
**Pitanje:** Koji tumor jajnika predstavlja metastazu mucinoznog tumora?
**Odgovor (postojeći):** Krukenbergov tumor je metastaza mucinoznog tumora.
**Zašto:** Neprecizno/pogrešan odgovor — Krukenbergov tumor je metastatski karcinom pečastih ćelija (tipično želuca), a ne metastaza mucinoznog tumora jajnika.
**Alternativa:** Šta je Krukenbergov tumor? (Metastaza karcinoma pečastih ćelija, obično želuca, u jajnik)

### #244 [patologija] NIJE OKEJ
**Pitanje:** Koje stanje predstavlja komponentu infarkta miokarda?
**Odgovor (postojeći):** Stvaranje parijetalnih tromba na endokardu.
**Zašto:** Duplikat dijela pitanja #237 (parijetalni tromb kao komplikacija IM-a) i neprecizna formulacija „komponenta“.
**Alternativa:** Koja je važna komplikacija prednjeg infarkta miokarda? (Muralni tromb s rizikom embolije)

### #245 [patologija] NIJE OKEJ
**Pitanje:** Šta je hydrothorax?
**Odgovor (postojeći):** Nakupljanje transudata u pleuralnoj duplji.
**Zašto:** Trivija — čista definicija manje korištenog latinskog termina, analogno #208.
**Alternativa:** U kojem stanju nalazimo transudat u pleuralnoj duplji? (Srčana insuficijencija / hidrotoraks)

### #246 [patologija] OKEJ
**Pitanje:** Koje promjene predstavljaju neoproliferativnu retinopatiju kao očnu komplikaciju dijabetesa?
**Odgovor (postojeći):** Zadebljanje kapilara mrežnjače i krvarenja u mrežnjači ili ispred nje.

### #247 [patologija] OKEJ
**Pitanje:** Šta karakteriše Ewingov sarkom?
**Odgovor (postojeći):** Maligni tumor malih okruglih ćelija kosti s hromozomskim translokacijama; moguće Homer-Wright pseudorozete.

### #248 [patologija] OKEJ
**Pitanje:** Koji tumor nadbubrega luči kateholamine?
**Odgovor (postojeći):** Feohromocitom.

### #249 [patologija] NIJE OKEJ
**Pitanje:** Čega je Rejnoov fenomen posljedica?
**Odgovor (postojeći):** Prekomjerne vazokonstrikcije vena i venula prstiju.
**Zašto:** Pogrešan odgovor — Rejnoov fenomen nastaje zbog vazospazma arteriola (terminalnih arterija), a ne vena/venula.
**Alternativa:** Žena s lupusa na hladnoći dobije bijelo-plave prste koji bole i trnu, pa crvene pri zagrijavanju — koji tip krvnih sudova spazmira i zašto prsti prvo pobijele? (Vazospazam arteriola prstiju → ishemija/bijeljenje, zatim cijanoza i reaktivna hiperemija)# Evaluacija – batch 05

### #251 [patologija] NIJE OKEJ
**Pitanje:** Kako se naziva infarkt mozga?
**Odgovor (postojeći):** Encefalomalacija.
**Zašto:** Čista trivija – traži samo naziv za infarkt mozga, bez razumijevanja patologije.
**Alternativa:** Kod infarkta mozga srednje cerebralne arterije, dio mozga prvo pokazuje crvene neurone i neutrofilnu infiltraciju, a nakon sedmicu dana likvefaktivnu nekrozu s makrofagima; zašto moždano tkivo nakon ishemije omekšava umjesto da ostane čvrsto kao kod infarkta bubrega? (mozak ima visok sadržaj lipida i vode pa ishemijska nekroza postaje likvefaktivna, tj. encefalomalacija, za razliku od koagulacione nekroze u većini tkiva)

### #252 [patologija] OKEJ
**Pitanje:** Koja oboljenja dovode do razvoja cor pulmonale?
**Odgovor (postojeći):** Primarna plućna hipertenzija, cistična fibroza i kifoskolioza.

### #253 [patologija] NIJE OKEJ
**Pitanje:** Postoji li genetička predispozicija za aneurizmu i da li je disekcija aorte uvijek povezana sa dilatacijom lumena?
**Odgovor (postojeći):** Postoji genetička predispozicija za aneurizmu, a disekcija aorte nije uvijek povezana sa dilatacijom lumena.
**Zašto:** Višedijelno pitanje koje spaja dvije različite teme (genetika aneurizme i disekcija aorte) u jedan upit.
**Alternativa:** Kod muškarca s Marfanovim sindromom CT pokazuje razdvajanje intime i medije aorte s lažnim lumenom, ali bez proširenja vanjskog promjera; zašto je disekcija aorte opasna i po čemu se razlikuje od aneurizme? (krv se probija kroz intimalnu razderotinu u mediju i stvara lažni lumen koji može rupturirati, a zid može ostati normalnog promjera za razliku od aneurizme s dilatacijom svih slojeva)

### #254 [patologija] OKEJ
**Pitanje:** Šta je Krukenbergov tumor?
**Odgovor (postojeći):** Metastaza mucinoznog tumora gastrointestinalnog trakta u jajnik.

### #255 [patologija] OKEJ
**Pitanje:** Koje su plućne komplikacije lobarne pneumonije?
**Odgovor (postojeći):** Gangrena pluća, empijem pleure i apsces.

### #256 [patologija] NIJE OKEJ
**Pitanje:** Šta je karakteristika primarne tuberkuloze pluća?
**Odgovor (postojeći):** Šupljina kao posljedica kazeozne nekroze.
**Zašto:** Pogrešan odgovor – kaverna je karakteristika sekundarne (reaktivacione) tuberkuloze, a primarna se tipično javlja kao Ghonov fokus bez kaverne.
**Alternativa:** Muškarac od 60 godina s reaktivacijom TB ima kaverne u vrhovima pluća, dok dijete s primarnom infekcijom ima subpleuralni fokus i hilusnu limfadenopatiju bez kaverne; zašto kaverne nastaju tek u sekundarnoj tuberkulozi? (kaverna nastaje kazeoznom nekrozom i izbacivanjem nekrotičnog sadržaja kroz bronh nakon razvijenog ćelijskog imuniteta i preosjetljivosti, što primarna infekcija još nema)

### #257 [patologija] NIJE OKEJ
**Pitanje:** Šta je empijem?
**Odgovor (postojeći):** Empijem je nakupljanje gnoja u pleuralnoj duplji.
**Zašto:** Čista trivija – definicija jednog termina bez kliničkog konteksta ili razumijevanja.
**Alternativa:** Bolesnik s pneumonijom ima pleuralni izljev koji je mutan, pH <7,2, niska glukoza i na Gramu mnogo neutrofila i bakterija; zašto se ovaj izljev mora drenirati kateterom, a ne liječiti samo antibioticima? (to je empijem – gnoj u pleuralnoj šupljini iz parapneumoničkog izljeva; bez drenaže nastaju lokulacije, organizacija i fibrothoraks)

### #258 [patologija] NIJE OKEJ
**Pitanje:** Koje se promjene javljaju u okviru sistemskog lupus eritematodesa?
**Odgovor (postojeći):** Javljaju se artritis i glomerulonefritis.
**Zašto:** Neprecizno – odgovor navodi samo dvije manifestacije i izostavlja ključne sistemske, kožne i hematološke promjene SLE-a.
**Alternativa:** Žena s SLE-om ima proteinuriju 3 g/dan, aktivan sediment i sniženi komplement; biopsija bubrega pokazuje žičane petlje (wire-loop) i proliferaciju; šta wire-loop nalaz znači i zašto nastaje? (masivne subendotelne depozicije imunih kompleksa u glomerulima – difuzni proliferativni lupusni nefritis klase IV, najteži oblik)

### #259 [patologija] OKEJ
**Pitanje:** Koje su morfološke promjene karakteristične za akutni pankreatitis?
**Odgovor (postojeći):** Masna nekroza izazvana lipazama, proteolitička destrukcija parenhima pankreasa i destrukcija krvnih sudova.

### #260 [patologija] NIJE OKEJ
**Pitanje:** Šta je karakteristično za maligne tumore testisa?
**Odgovor (postojeći):** Najčešći su mješoviti maligni tumori germinativnih ćelija; seminomi su histološki identični disgerminomima jajnika; krupne nediferentovane ćelije su karakteristika embrionalnog karcinoma.
**Zašto:** Višedijelno/pretrpano – tri nepovezane činjenice o različitim podtipovima tumora testisa u jednom pitanju.
**Alternativa:** Mladić s tumorom testisa ima povišen AFP i metastaze u pluća; seminom i disgerminom imaju isti histološki izgled, ali AFP kod seminoma nikad nije povišen; zašto povišen AFP isključuje čisti seminom? (AFP proizvode elemente neseminomskih tumora – žumanjčane vrećice/embrionalni karcinom – pa povišen AFP znači da tumor sadrži neseminomsku komponentu)

### #261 [patologija] OKEJ
**Pitanje:** Koje su osobine malignih tumora prostate?
**Odgovor (postojeći):** Najčešće su adenokarcinomi, gradiraju se po Gleasonovom sistemu i daju osteoblastične metastaze.

### #262 [patologija] OKEJ
**Pitanje:** Šta karakteriše adenomiozu?
**Odgovor (postojeći):** Uрастanje bazalnog sloja endometrijuma u miometrijum, prisustvo endometrijalne strome i žlijezda u miometrijumu.

### #263 [patologija] OKEJ
**Pitanje:** Šta karakteriše serozne karcinome ovarijuma?
**Odgovor (postojeći):** Sadrže psamomatozna tjelešca, najčešći su maligni tumori jajnika, mikropapilarna varijanta ima lošiju prognozu.

### #264 [patologija] NIJE OKEJ
**Pitanje:** Koje su osobine tumora dojke?
**Odgovor (postojeći):** Opsežan pregled benignih lezija (fibroadenom, filoidni tumor, intraduktalni papilom) i karcinoma dojke s faktorima rizika, klasama i metastazama.
**Zašto:** Pretrpano višedijelno pitanje – obuhvata više različitih bolesti i podtema, uz dodatak reference na dokument u odgovoru.
**Alternativa:** Žena od 28 godina ima dobro ograničen, pokretan tumor dojke koji na histologiji pokazuje kompresovane duktuse u proliferirajućoj stromi bez atipije; zašto ovaj tumor ne metastazira i kako se razlikuje od filoidnog tumora? (fibroadenom je benigna bipitelno-stromalna lezija bez listastog rasta i bez stromalne atipije/mitoza kakve ima maligni filoidni tumor)

### #265 [patologija] NIJE OKEJ
**Pitanje:** Koje su karakteristike karcinoma štitaste žlijezde?
**Odgovor (postojeći):** Papilarni imaju psamomatozna tjelašca, anaplastični tačkaste mutacije p53, medularni stvaranje amiloida u stromi.
**Zašto:** Višedijelno pitanje – tri različita tipa karcinoma štitaste žlijezde s različitim obilježjima u jednom upitu.
**Alternativa:** Bolesnik s čvorom na štitastoj žlijezdi ima kalcitonin 800 pg/ml i proljev, a biopsija pokazuje amiloid u stromi; zašto je amiloid prisutan i iz kojih ćelija tumor nastaje? (medularni karcinom nastaje iz parafolikularnih C ćelija koje luče kalcitonin, a amiloid je od taloženog produkta hormona)

### #266 [patologija] NIJE OKEJ
**Pitanje:** Koje bolesti spadaju u leukodistrofije (urođene dismijelinizacione bolesti)?
**Odgovor (postojeći):** Krabeova (Krabbe) bolest i adrenoleukodistrofija.
**Zašto:** Trivija – nabrajanje opskurnih naziva bolesti bez testiranja razumijevanja.
**Alternativa:** Roditelji dovode dojenče s iritabilnošću, odbijanjem hrane i zaostajanjem u razvoju; MR pokazuje demijelinizaciju bijele mase zbog nedostatka galaktocerebrozidaze; šta će se morfološki naći u mozgu i zašto dolazi do demijelinizacije? (globoidne ćelije i nedostatak mijelina jer bez galaktocerebrozidaze oligodendrociti ne mogu stvarati mijelin – Krabbeova bolest)

### #267 [patologija] NIJE OKEJ
**Pitanje:** Čime se karakteriše hiperplastična arterioskleoza?
**Odgovor (postojeći):** Koncentrično zadebljanje zida arteriola.
**Zašto:** Trivija opskurnog termina – čista definicija rijetkog patološkog oblika bez kliničkog konteksta.
**Alternativa:** Bolesnik s krvnim pritiskom 230/140 mmHg ima u bubregu koncentrično slojevito (onion-skin) zadebljanje arteriola i fibrinoidnu nekrozu; zašto maligna hipertenzija dovodi baš do ovog slojevitog zida, a ne do hijaline arterioskleroze? (teško oštećenje endotela uz taloženje plazmatskih proteina i proliferaciju intimalnih ćelija u slojevima – hiperplastična arterioskleroza maligne hipertenzije)

### #269 [patologija] OKEJ
**Pitanje:** Koja je najučestalija kongenitalna malformacija srca?
**Odgovor (postojeći):** Ventrikularni septalni defekt.

### #270 [patologija] NIJE OKEJ
**Pitanje:** Koja dešavanja nastaju pri okluziji koronarne arterije kod tipičnog infarkta miokarda?
**Odgovor (postojeći):** Vazospazam, destrukcija plaka nakon krvarenja unutar plaka, erozija/ruptura plaka, formiranje tromba nakon adhezije i aktivacije trombocita te aktivacija spoljašnjeg puta koagulacije s uvećavanjem tromba.
**Zašto:** Pretrpano višedijelno pitanje – dug niz mehanizama u jednom upitu, više za nabrajanje nego razumijevanje.
**Alternativa:** Bolesnik s infarktom miokarda primljen je 3 sata od boli i na koronarografiji ima okluziju LAD-a trombom na rupturi plaka; zašto tromb nastaje baš na puknutom plaku i zašto je važno da lumen bude >70% stenoziran? (ruptura izlaže kolagen i lipidno jezgro krvi, trombociti se adhezivno vežu i aktiviraju koagulaciju; prethodna stenoza smanjuje protok i olakšava okluziju)

### #271 [patologija] OKEJ
**Pitanje:** Kod koje kardiomiopatije poremećaj kontraktilnosti sa sistolnom disfunkcijom stoji u osnovi srčane insuficijencije?
**Odgovor (postojeći):** Kod dilatacione kardiomiopatije.

### #272 [patologija] OKEJ
**Pitanje:** Kod koje bolesti se pojavljuju Malorijeva tjelašca?
**Odgovor (postojeći):** Kod alkoholnog hepatitisa.

### #273 [patologija] NIJE OKEJ
**Pitanje:** Uslijed čega nastaju megaloblastne anemije?
**Odgovor (postojeći):** Uslijed nedostatka gvožđa.
**Zašto:** Pogrešan odgovor – megaloblastne anemije nastaju zbog nedostatka vitamina B12 ili folata, a ne gvožđa (nedostatak gvožđa izaziva mikrocitnu anemiju).
**Alternativa:** Bolesnik s makrocitnom anemijom ima hipersegmentirane neutrofile, gladak jezik i parestezije u nogama, uz nizak B12; zašto nedostatak B12 izaziva megaloblastnu anemiju i neurološke simptome, dok nedostatak gvožđa izaziva suprotan – mikrocitni – nalaz? (B12/folat su potrebni za sintezu DNK, pa eritroidni prekursori ne mogu sazreti i postaju megaloblasti; gvožđe je potrebno za hemoglobin, pa nastaju mikrociti)

### #274 [patologija] NIJE OKEJ
**Pitanje:** Šta zahvata Parkinsonova bolest?
**Odgovor (postojeći):** Zahvata substantia nigru i locus coeruleus (bljedilo), dovodi do gubitka pigmentovanih kateholamičnih neurona, a zahvata i gyrus cinguli.
**Zašto:** Neprecizno i višedijelno – pitanje je neodređeno, a odgovor spaja više struktura bez jasnog fokusa.
**Alternativa:** Bolesnik s Parkinsonovom bolešću ima tremor u miru i Lewyjeva tjelešca u substantia nigri; zašto gubitak neurona u ovom dijelu izaziva motorne simptome, a levodopa pomaže? (smrt dopaminergičkih neurona pars compacta smanjuje dopamin u strijatumu i remeti motorni krug; levodopa nadomješta dopamin)

### #275 [patologija] OKEJ
**Pitanje:** U kojem dijelu probavnog trakta se MALT limfom najčešće javlja?
**Odgovor (postojeći):** U želucu.

### #276 [patologija] OKEJ
**Pitanje:** Kod koje bolesti se javlja poremećaj metabolizma željeza?
**Odgovor (postojeći):** Kod hemohromatoze.

### #279 [patologija] NIJE OKEJ
**Pitanje:** Koji tumori imaju bifazičnu diferencijaciju?
**Odgovor (postojeći):** Sinovijalni sarkom i mezoteliom.
**Zašto:** Trivija – opskurna histološka činjenica bez kliničkog konteksta.
**Alternativa:** Tumor mekog tkiva raste blizu koljena i histološki ima ćelije u žljezdastim strukturama uz vretenaste ćelije i kalcifikacije; zašto bifazična građa pomaže da se razlikuje od drugih sarkoma mekog tkiva? (sinovijalni sarkom ima i epitelnornu i vretenastu komponentu – bifazična diferencijacija – za razliku od monofazičnih sarkoma)

### #280 [patologija] OKEJ
**Pitanje:** Koje su histološke osobine membranoproliferativnog glomerulonefritisa?
**Odgovor (postojeći):** Lobularan izgled glomerula, proliferacija mezangijskih i endotelnih ćelija te leukocitna infiltracija.

### #281 [patologija] NIJE OKEJ
**Pitanje:** Šta je karakteristično za sarkoidozu?
**Odgovor (postojeći):** Kod više od petine bolesnika zahvaćene su oči i suzne žlijezde; najčešće se granulomatozne lezije razvijaju u intersticijumu pluća i hilusnim/parahilarnim čvorovima; može imati progresivan hroničan tok ili smjenu aktivnosti i remisije.
**Zašto:** Neprecizno/višedijelno – odgovor nabraja statistike i tok bolesti umjesto jedne ključne karakteristike (nekazeozni granulomi).
**Alternativa:** Žena s kašljem i bilateralnom hilusnom limfadenopatijom ima biopsiju pluća s dobro formiranim granulomima bez kazeozne nekroze i negativnim AFB; kako se ovaj nalaz razlikuje od granuloma kod tuberkuloze i zašto je važno odsustvo nekroze? (sarkoidni granulomi su nekazeozni (bez siraste nekroze i bez bacila), dok tuberkulozni imaju kazeoznu nekrozu s acidorezistentnim bacilima)

### #282 [patologija] NIJE OKEJ
**Pitanje:** Koje su neoplazme dva i više puta češće kod muškaraca nego kod žena?
**Odgovor (postojeći):** Karcinom bubrežnih ćelija i karcinom jednjaka.
**Zašto:** Trivija – izolovana epidemiološka statistika bez testiranja razumijevanja bolesti.
**Alternativa:** Muškarac pušač i alkoholičar ima disfagiju i ulceraciju srednje trećine jednjaka; biopsija pokazuje skvamozni karcinom; koji faktori objašnjavaju zašto se ovaj tumor češće javlja kod muškaraca i razlikuje od adenokarcinoma distalnog dijela? (skvamozni karcinom jednjaka povezan je s pušenjem/alkoholom i toplim napicima, češći kod muškaraca; adenokarcinom nastaje iz Barrettovog jednjaka kod GERB-a)

### #283 [patologija] OKEJ
**Pitanje:** Koji su faktori rizika za razvoj CIN i invazivnog karcinoma grlića materice?
**Odgovor (postojeći):** Perzistentna infekcija visokorizičnim papilomavirusima, veći broj seksualnih partnera, rani početak seksualne aktivnosti i pušenje cigareta.

### #284 [patologija] NIJE OKEJ
**Pitanje:** Šta ne spada u neoplazme mekih tkiva?
**Odgovor (postojeći):** Myositis ossificans i nodularni fascitis.
**Zašto:** Zbunjujuće negativno pitanje – traži dvije stvari koje „ne spadaju“ bez jasnog konteksta, uz latinske nazive koji zbunjuju studente.
**Alternativa:** Lezija na podlaktici brzo raste nakon traume i biopsija pokazuje fibroblaste u miksiodnom matriksu bez atipije i bez pravog kapsuliranog tumora; zašto ova lezija, iako tumorska izgleda, ne pripada pravim neoplazmama mekih tkiva? (nodularni fascitis je reaktivna pseudotumorska proliferacija fibroblasta miofibroblasta nakon traume, bez neoplastičnih ćelija i bez metastatskog potencijala)

### #285 [patologija] NIJE OKEJ
**Pitanje:** Šta karakteriše ependimome u pogledu lokalizacije, širenja i mikroskopske građe?
**Odgovor (postojeći):** U dječjem dobu najčešće smješteni oko četvrte moždane komore, skloni diseminaciji putem likvora, mikroskopski često perivaskularne pseudorozete.
**Zašto:** Višedijelno pitanje – eksplicitno spaja tri različita aspekta (lokalizacija, širenje, mikroskopija) u jedan upit.
**Alternativa:** Dijete s glavoboljom i povraćanjem ima tumor IV komore koji se širi likvorom do kičmene moždine; biopsija pokazuje ćelije oko krvnih sudova; zašto ovaj tumor daje metastaze u likvor, a ne hematogeno kao karcinomi? (ependimom nastaje iz ependimskih ćelija komora i širi se kontaktno kroz likvorne prostore, uz perivaskularne pseudorozete tipične za ependimom)

### #286 [patologija] OKEJ
**Pitanje:** Čime je uzrokovana hiperplazija endometrijuma produženom stimulacijom?
**Odgovor (postojeći):** Produženom stimulacijom estrogenom.

### #288 [patologija] NIJE OKEJ
**Pitanje:** Koje su autoimune demijelinizirajuće bolesti?
**Odgovor (postojeći):** Multipla skleroza, centralna pontina mijelinoliza i akutni diseminovani encefalomijelitis.
**Zašto:** Pogrešan/neprecizan odgovor – centralna pontina mijelinoliza nije primarno autoimuna bolest, već posljedica metaboličkih poremećaja (brza korekcija natrijuma).
**Alternativa:** Bolesnik kojem je zbog hiponatremije prebrzo korigovan natrijum razvije dizartriju i kvadriparezu, a MR pokazuje simetričnu leziju centralnog dijela ponsa; zašto ovo stanje nije autoimuna demijelinizacija kao multipla skleroza? (centralna pontina mijelinoliza nastaje osmotskim oštećenjem oligodendrocita pri brzoj korekciji natrijuma, bez autoimune upale i bez perivenskog plakova)

### #289 [patologija] NIJE OKEJ
**Pitanje:** Kakva je veza Baretovog jednjaka s rizikom od epitelne displazije i predstavlja li on uzdužne rascjepe sluznice jednjaka u području ezofagogastričnog spoja?
**Odgovor (postojeći):** Baretov jednjak povezan je s rizikom od epitelne displazije, dok uzdužni rascjepi sluznice u području ezofagogastričnog spoja nisu njegova karakteristika.
**Zašto:** Zbunjujuće pitanje – dvodijelni upit s negativnom formulacijom i nejasnim drugim dijelom (rascjepi pripadaju Mallory-Weiss sindromu).
**Alternativa:** Bolesnik s dugogodišnjim GERB-om ima na endoskopiji salmon-boju sluznicu iznad GE spoja i biopsiju s intestinalnom metaplazijom; zašto ova promjena nastaje i koji je njen značaj za karcinom? (hronični refluks kiseline dovodi do zamjene skvamoznog epitela cilindričnim intestinalnim epitelom – Barrettov jednjak – koji je prekanceroza za adenokarcinom, za razliku od Mallory-Weiss rascjepa)

### #290 [patologija] OKEJ
**Pitanje:** Kako raste adenokarcinom debelog crijeva i iz čega najčešće nastaje?
**Odgovor (postojeći):** Raste infiltrativno kroz sve slojeve zida, nakon dužeg vremena izbija na seroznu površinu; egzofitne, polipoidne i prstenaste mase, najčešće iz adenomatoznih polipa.

### #291 [patologija] OKEJ
**Pitanje:** U sklopu koje hronične bolesti sluznice se razvija intestinalna metaplazija?
**Odgovor (postojeći):** U sklopu hroničnog gastritisa.

### #292 [patologija] OKEJ
**Pitanje:** Od čega su građeni teratomi testisa i šta mogu sadržavati?
**Odgovor (postojeći):** Od različitih zrelih histoloških tkiva, ali mogu sadržavati masno tkivo ili veću količinu histološki nezrelog tkiva.
