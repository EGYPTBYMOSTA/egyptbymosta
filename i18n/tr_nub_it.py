import json, pathlib
S = json.load(open('stage2/source/post-nubian-villages.json', encoding='utf-8'))
SS = json.load(open('stage2/source/post-siwa-place-by-place.json', encoding='utf-8'))
it_siwa = json.load(open('stage2/it/post-siwa-place-by-place.json', encoding='utf-8'))
it_lux = json.load(open('stage2/it/post-luxor-in-two-days.json', encoding='utf-8'))

it = {
0: "I villaggi nubiani vicino ad Assuan: colore, acqua e una lingua propria | Egypt By Mosta",
13: "BLOG · 1 GENNAIO 2027",
14: "I villaggi nubiani vicino ad Assuan: colore, acqua e una lingua propria",
15: "1 GENNAIO 2027 · 6 min di lettura",
16: "Dall'altra parte del Nilo, di fronte ad Assuan, ci sono villaggi dove le case sono dipinte, la lingua non è l'arabo e l'acqua è al centro di tutto. Facili da visitare male, meritano di essere visitati bene.",
17: "Foto: Alberto-g-rovi, CC BY-SA 3.0, tramite Wikimedia Commons.",
18: "Dove sono",
19: "I villaggi stanno su entrambe le rive ad Assuan e lungo il fiume verso sud. Quelli che quasi tutti vedono sono sulla riva ovest, a una breve traversata in barca dalla cornice: Gharb Soheil e i villaggi intorno, e Siou sull'isola Elefantina, in mezzo al fiume.",
20: "Non sono un museo e non sono un resort. Ci vive gente, che lavora ad Assuan, prende la barca per la scuola e tiene le capre nei vicoli. Le facciate dipinte per cui sei venuto sono il muro di casa di qualcuno.",
21: "Le case, e il colore",
22: "La casa nubiana si organizza intorno a un cortile, con muri alti, tetti a cupola e finestre piccole che tengono fuori il caldo. Il colore è lo strato più recente: blu, turchese, ocra e rosa sui muri esterni, con disegni intorno alle porte e a volte un coccodrillo sopra.",
23: "Una parte è decorazione per i visitatori e una parte è semplicemente come alla gente piace la propria strada. Sono vere entrambe. Cammina un vicolo oltre l'imbarcadero e il colore si spegne in case normali, che sono comunque la metà più interessante del villaggio.",
24: "La lingua, e lo spostamento",
25: "I nubiani parlano nubiano a casa, non arabo. Intorno ad Assuan si parlano ancora due rami, ed entrambi sono più antichi dell'arabo che li circonda. Saluti, battute e canzoni passano da lì, e i bambini cambiano lingua sulla porta.",
26: "Il Novecento è stato duro su questo tratto di fiume. Quando fu costruita l'Alta Diga e negli anni Sessanta si riempì il lago Nasser, decine di migliaia di nubiani lasciarono terre che le loro famiglie coltivavano da secoli, alcuni verso i villaggi intorno ad Assuan e altri molto più a sud. I villaggi in cui cammini sono, in parte, il risultato di quello spostamento. Vale la pena saperlo prima di fotografare le case belle.",
27: "Cosa fare lì",
28: "Attraversa in barca, nel tardo pomeriggio se puoi, e cammina. Bevi un tè in un cortile. Guarda l'henné, i cesti e i banchi delle spezie, e compra qualcosa di piccolo da chi l'ha fatto.",
29: "Le case dei coccodrilli sono reali e strane: alcune famiglie tengono un coccodrillo del Nilo in una vasca in salotto, un'abitudine che viene dall'antica venerazione dell'animale. Chiedi prima di entrare e paga quello che chiedono, o non entrare.",
30: "Chiedi prima di fotografare le persone e accetta il no. I bambini poseranno e poi chiederanno soldi; decidi cosa ti sembra giusto prima di alzare la macchina, non dopo.",
31: "Quando andare, e cosa sapere",
32: "Le mattine e le ultime due ore di luce sono le migliori. A mezzogiorno fa caldo e i vicoli hanno poca ombra. La barca è il modo di arrivare; concorda prezzo e attesa prima di salire, e torna con lo stesso barcaiolo se ti è piaciuto.",
33: "Vestiti come ad Assuan, che copre più del Cairo. Porta contanti, perché non tutti i banchi prendono la carta, e vai con il tempo di sederti invece che con una lista da smaltire.",
34: "Foto: Fariza Radin, CC BY-SA 4.0, tramite Wikimedia Commons.",
35: "DOVE SI COLLOCA",
36: "La pagina di Assuan",
37: "La pagina di Assuan racconta la città e il fiume intorno: quanto restare, cosa vedere e a che viaggio si adatta.",
38: "Aprire la pagina di Assuan",
43: "LEGGI ANCHE",
44: "Articoli",
45: "correlati",
49: "Leggi l'articolo",
56: "← Tutti gli articoli",
46: "3 dicembre 2026",
47: "Assuan e Abu Simbel",
48: "Assuan e Abu Simbel: i villaggi nubiani, i templi lungo la strada e quanto tempo serve.",
50: "1 gennaio 2027",
51: it_siwa[SS[14]],
52: it_siwa[SS[73]],
53: "18 dicembre 2026",
54: it_lux[S[54]],
55: it_lux[S[55]],
63: "Tetti a cupola bianchi di un villaggio nubiano sulla riva del Nilo ad Assuan, con barche ormeggiate sotto",
64: "Una strada di un villaggio nubiano vicino ad Assuan, un uomo su un cammello che passa davanti a case dipinte a cupola",
65: "Colonne del tempio di Esna sul Nilo",
66: "Palme e acqua in un'oasi egiziana",
67: "Il Nilo a Luxor con le colonne del tempio in primo piano",
70: "I villaggi nubiani dall'altra parte del Nilo, di fronte ad Assuan: le case dipinte, la lingua, cosa ha fatto lo spostamento degli anni Sessanta e come visitarli senza trasformarli in uno spettacolo.",
71: "Esna: il tempio sotto la strada",
72: "Nove metri sotto il paese, con metà ancora sepolta.",
}

for lang, d in (("it", it),):
    m = {S[i]: v for i, v in d.items()}
    pathlib.Path(f"stage2/{lang}/post-nubian-villages.json").write_text(
        json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    b = json.loads(pathlib.Path(f"stage2/{lang}/blog.json").read_text(encoding="utf-8"))
    b[S[14]] = m[S[14]]
    b[S[70]] = m[S[70]]
    pathlib.Path(f"stage2/{lang}/blog.json").write_text(
        json.dumps(b, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(lang, len(m))
