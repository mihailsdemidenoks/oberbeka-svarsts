# Oberbeka iekārta: inerces momenta noteikšana un analīze ar Python

Kursa darbs studiju kursā BM0175

## Projekta apraksts un mērķis

Projekta pamatā ir fizikas laboratorijas darbs 1.5 «Rotācijas kustības pētīšana ar Oberbeka iekārtu». Atsvars ar masu m₀ krīt no augstuma h un griež krustveida stieņus, uz kuriem attālumā R no ass var novietot četrus atsvarus. No krišanas laika t aprēķina sistēmas inerces momentu I.

Mērķis ir ar Python:

1. aprēķināt sistēmas inerces momentu I₀ un tā kļūdu divos veidos (parciālie atvasinājumi un Monte Karlo metode);
2. noteikt inerces momenta atkarību no atsvaru novietojuma un pārbaudīt Šteinera teorēmu (I = f(R²) ir taisne);
3. noteikt, kurš mērījums visvairāk ietekmē rezultāta kļūdu;
4. izveidot animāciju, kas parāda, kā atsvaru novietojums maina rotācijas kustību.

## Autori

- Mihails Demidenoks
- Kārlis Vancāns

## Dalībnieku ieguldījums

**Mihails Demidenoks**

- teorētiskais pamatojums: formulas, pieņēmumi un pētījuma jautājumi;
- kļūdu aprēķina metodika pēc «Mērījumu rezultātu matemātiskās apstrādes pamatiem» un aprēķinu funkcijas failā `code/oberbeka_funkcijas.py` (inerces moments, tiešo un netiešo mērījumu kļūdas);
- pētījuma jautājums: I₀ un tā kļūda, Monte Karlo metode, grafiks 1;
- Šteinera teorēmas pārbaude ar lineāro regresiju, grafiks 2b;
- rezultātu pārbaude (Jupyter Notebook 7. sadaļa) un automātiskais rezultātu un secinājumu kopsavilkums (8. sadaļa);
- LaTeX ziņojuma saturs: teorija, aprēķinu metodika, rezultātu analīze un secinājumi.

**Kārlis Vancāns**

- mērījumu datu ievade CSV failos (`data/`), datu failu izvēle un nolasīšana programmā;
- I(R) un I_k(R) aprēķins, grafiki 2a un 2c;
- pētījuma jautājums: lielumu ieguldījums kļūdā, grafiks 3;
- animācija (Jupyter Notebook 6. sadaļa, `results/animations/`);
- README, `requirements.txt`, GitHub repozitorijs un LaTeX ziņojuma noformējums (attēli, tabulas, pielikumi).

## Projekta struktūra

```
oberbeka-svarsts/
├── README.md                      - šis fails
├── requirements.txt               - nepieciešamās Python bibliotēkas
├── code/
│   ├── oberbeka.ipynb             - galvenais Jupyter Notebook: aprēķini, grafiki, animācija, secinājumi
│   └── oberbeka_funkcijas.py      - aprēķinu funkcijas (formulas, kļūdas)
├── data/
│   ├── merijumi.csv               - laboratorijas darba mērījumi (reāli)
│   ├── konstantes.csv             - h, skriemeļa diametrs, m₀, mērinstrumentu kļūdas (reāli)
│   ├── testa_merijumi.csv         - testa dati (izdomāti)
│   └── testa_konstantes.csv       - testa konstantes (izdomātas)
├── results/
│   ├── inerces_momenti.csv        - I, ΔI, I_k, ΔI_k katrai sērijai
│   ├── rezultati_un_secinajumi.md - rezultātu kopsavilkums, ko izveido notebook
│   ├── plots/                     - grafiki (PNG)
│   └── animations/                - animācija (GIF)
└── report/
    ├── projekta_zinojums/         - LaTeX ziņojuma avots (Overleaf)
    ├── avoti/                     - izmantotie avoti: laboratorijas darba apraksts un «Mērījumu rezultātu matemātiskās apstrādes pamati» (PDF)
    └── projekta_zinojums.pdf      - gatavais ziņojums
```

### Reālie un testa dati

Laboratorijas darbā izmērītas tikai divas sērijas pa 5 mērījumiem ar m₀ = 94,69 g: bez atsvariem (R = 0) un ar atsvariem R = 14,3 cm. Tie ir faili `data/merijumi.csv` un `data/konstantes.csv`.

Faili `data/testa_merijumi.csv` un `data/testa_konstantes.csv` nav mērījumi. Tie ir izdomāti testa dati, kas izveidoti programmas pārbaudei: sērijas R = 6,3-12,3 cm, otrā masa m₀ = 147,69 g un atsvara izmēri. Ar tiem var pārbaudīt tās programmas daļas, kurām vajag vairāk par divām sērijām (Šteinera taisne).

Datu formāts: mērījumiem kolonnas `m0_g, R_cm, nr, t_s` (masa gramos, attālums centimetros, mērījuma numurs, laiks sekundēs); konstantēm kolonnas `lielums, vertiba, kluda, merviens, piezime`.

## Nepieciešamā programmatūra

- Python 3.12 (projekts izstrādāts Anaconda vidē);
- bibliotēkas no `requirements.txt`: NumPy, Matplotlib, Pillow (GIF saglabāšanai), IPython, JupyterLab.

Instalēšana ar conda:

```bash
conda create -n bm0175 python=3.12
conda activate bm0175
pip install -r requirements.txt
```

vai bez conda:

```bash
pip install -r requirements.txt
```

## Kā palaist projektu

1. Atvērt termināli projekta mapē un aktivizēt vidi: `conda activate bm0175`.
2. Palaist JupyterLab: `jupyter lab`.
3. Atvērt `code/oberbeka.ipynb` un izpildīt visas šūnas (Run → Run All Cells).
4. Notebook 0. sadaļā programma pajautā mērījumu un konstanšu failu nosaukumus. Nospiežot Enter, tiek izmantoti noklusētie faili (reālie + testa dati). Lai izmantotu tikai reālos datus, ievadīt `merijumi.csv` un `konstantes.csv`.
5. Grafiki tiek saglabāti mapē `results/plots/`, animācija mapē `results/animations/`, tabula `results/inerces_momenti.csv` un kopsavilkums `results/rezultati_un_secinajumi.md`.

Notebook jāpalaiž no mapes `code/`, jo datu ceļi ir relatīvi (`../data`).

**Savi dati.** Ielieciet CSV failu ar tādām pašām kolonnām mapē `data/` un 0. sadaļā ievadiet tā nosaukumu. Katrai masai m₀ vajag sēriju ar R = 0, citādi tai nevar aprēķināt I₀.

**LaTeX ziņojums.** Mapi `report/projekta_zinojums/` var augšupielādēt Overleaf kā ZIP failu un kompilēt ar pdfLaTeX (galvenais fails `main.tex`).

## Rezultātu un secinājumu kopsavilkums

- Sistēmas inerces moments bez atsvariem: I₀ = (2,475 ± 0,035)·10⁻³ kg·m², ε = 1,4 % pie β = 0,95.
- Kļūda ar Monte Karlo metodi atšķiras no kļūdas ar parciālajiem atvasinājumiem tikai par 2,3 %.
- Atsvari attālumā R = 14,3 cm palielina inerces momentu aptuveni 4 reizes. Sakarība I = f(R²) ir taisne (R² ≥ 0,998), kā paredz Šteinera teorēma (pārbaudīts ar testa datiem).
- Lielāko daļu kļūdas (96,6 %) dod laika mērījums, tāpēc precizitāti visvairāk uzlabotu vairāk atkārtotu laika mērījumu.

Pilns rezultātu apraksts ir ziņojumā `report/projekta_zinojums.pdf`.