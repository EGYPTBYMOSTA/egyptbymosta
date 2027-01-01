import json, pathlib
S = json.load(open('stage2/source/post-nubian-villages.json', encoding='utf-8'))
SS = json.load(open('stage2/source/post-siwa-place-by-place.json', encoding='utf-8'))
fr_siwa = json.load(open('stage2/fr/post-siwa-place-by-place.json', encoding='utf-8'))
fr_lux = json.load(open('stage2/fr/post-luxor-in-two-days.json', encoding='utf-8'))

fr = {
0: "Les villages nubiens près d'Assouan : la couleur, l'eau et une langue à eux | Egypt By Mosta",
13: "BLOG · 1 JANVIER 2027",
14: "Les villages nubiens près d'Assouan : la couleur, l'eau et une langue à eux",
15: "1 JANVIER 2027 · 6 min de lecture",
16: "De l'autre côté du Nil, face à Assouan, il y a des villages où les maisons sont peintes, où la langue n'est pas l'arabe et où l'eau est au centre de tout. Faciles à visiter mal, ils méritent d'être visités bien.",
17: "Photo : Alberto-g-rovi, CC BY-SA 3.0, via Wikimedia Commons.",
18: "Où ils sont",
19: "Les villages occupent les deux rives à Assouan et suivent le fleuve vers le sud. Ceux que presque tout le monde voit sont sur la rive ouest, à un court trajet de barque depuis la corniche : Gharb Soheil et les villages autour, et Siou sur l'île Éléphantine, au milieu du fleuve.",
20: "Ce n'est ni un musée ni un club de vacances. Des gens y vivent, travaillent à Assouan, prennent la barque pour l'école et gardent des chèvres dans les ruelles. Les façades peintes pour lesquelles vous êtes venu sont le mur de la maison de quelqu'un.",
21: "Les maisons, et la couleur",
22: "La maison nubienne s'organise autour d'une cour, avec de hauts murs, des toits en coupole et de petites fenêtres qui tiennent la chaleur dehors. La couleur est la couche plus récente : bleu, turquoise, ocre et rose sur les murs extérieurs, avec des motifs autour des portes et parfois un crocodile au-dessus.",
23: "Une partie est une décoration pour les visiteurs, une autre est simplement le goût des gens pour leur rue. Les deux sont vrais. Marchez une ruelle au-delà de l'embarcadère et la couleur s'éteint en maisons ordinaires, qui sont de toute façon la moitié la plus intéressante du village.",
24: "La langue, et le déplacement",
25: "Les Nubiens parlent nubien à la maison, pas arabe. Deux branches se parlent encore autour d'Assouan, et les deux sont plus anciennes que l'arabe qui les entoure. Les salutations, les blagues et les chansons passent par elle, et les enfants changent de langue à la porte.",
26: "Le vingtième siècle a été dur pour ce tronçon du fleuve. Quand le haut barrage a été construit et que le lac Nasser s'est rempli dans les années 1960, des dizaines de milliers de Nubiens ont quitté des terres que leurs familles cultivaient depuis des siècles, certains vers les villages autour d'Assouan et d'autres bien plus au sud. Les villages où vous marchez sont, en partie, le résultat de ce déplacement. Cela vaut la peine de le savoir avant de photographier les jolies maisons.",
27: "Quoi faire sur place",
28: "Traversez en barque, en fin d'après-midi si vous pouvez, et marchez. Buvez un thé dans une cour. Regardez le henné, les paniers et les étals d'épices, et achetez quelque chose de petit à la personne qui l'a fait.",
29: "Les maisons aux crocodiles sont réelles et étranges : certaines familles gardent un crocodile du Nil dans un bac au salon, une habitude qui remonte à l'ancienne vénération de l'animal. Demandez avant d'entrer, et payez ce qu'on demande, ou n'entrez pas.",
30: "Demandez avant de photographier les gens, et acceptez le non. Les enfants poseront puis demanderont de l'argent ; décidez de ce qui est juste avant de lever l'appareil, pas après.",
31: "Quand y aller, et ce qu'il faut savoir",
32: "Le matin et les deux dernières heures de lumière sont les meilleures. À midi il fait chaud et les ruelles ont peu d'ombre. La barque est la façon d'arriver ; convenez du prix et de l'attente avant de monter, et reprenez le même batelier si vous l'avez aimé.",
33: "Habillez-vous comme à Assouan, qui couvre plus qu'au Caire. Prenez du liquide, car tous les étals ne prennent pas la carte, et partez avec le temps de vous asseoir plutôt qu'avec une liste à cocher.",
34: "Photo : Fariza Radin, CC BY-SA 4.0, via Wikimedia Commons.",
35: "OÙ ÇA SE SITUE",
36: "La page d'Assouan",
37: "La page d'Assouan couvre la ville et le fleuve autour : combien de temps rester, quoi voir et à quel voyage cela convient.",
38: "Ouvrir la page d'Assouan",
43: "À LIRE AUSSI",
44: "Articles",
45: "liés",
49: "Lire l'article",
56: "← Tous les articles",
46: "3 décembre 2026",
47: "Assouan et Abou Simbel",
48: "Assouan et Abou Simbel : les villages nubiens, les temples du trajet et combien de temps prévoir.",
50: "1 janvier 2027",
51: fr_siwa[SS[14]],
52: fr_siwa[SS[73]],
53: "18 décembre 2026",
54: fr_lux[S[54]],
55: fr_lux[S[55]],
63: "Toits en coupole blancs d'un village nubien au bord du Nil à Assouan, avec des barques amarrées en dessous",
64: "Une rue d'un village nubien près d'Assouan, un cavalier sur un chameau passant devant des maisons peintes à coupole",
65: "Colonnes du temple d'Esna au bord du Nil",
66: "Palmiers et eau dans une oasis égyptienne",
67: "Le Nil à Louxor avec les colonnes du temple au premier plan",
70: "Les villages nubiens de l'autre côté du Nil, face à Assouan : les maisons peintes, la langue, ce que le déplacement des années 1960 a fait, et comment les visiter sans en faire un spectacle.",
71: "Esna : le temple sous la rue",
72: "Neuf mètres sous la ville, avec la moitié encore enterrée.",
}

for lang, d in (("fr", fr),):
    m = {S[i]: v for i, v in d.items()}
    pathlib.Path(f"stage2/{lang}/post-nubian-villages.json").write_text(
        json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    post = m
    b = json.loads(pathlib.Path(f"stage2/{lang}/blog.json").read_text(encoding="utf-8"))
    b[S[14]] = m[S[14]]
    b[S[70]] = m[S[70]]
    pathlib.Path(f"stage2/{lang}/blog.json").write_text(
        json.dumps(b, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(lang, len(m))
