import json, pathlib
S = json.load(open('stage2/source/post-nubian-villages.json', encoding='utf-8'))
SS = json.load(open('stage2/source/post-siwa-place-by-place.json', encoding='utf-8'))

def rel(lang):
    siwa = json.load(open(f'stage2/{lang}/post-siwa-place-by-place.json', encoding='utf-8'))
    lux = json.load(open(f'stage2/{lang}/post-luxor-in-two-days.json', encoding='utf-8'))
    return siwa[SS[14]], siwa[SS[73]], lux[S[54]], lux[S[55]]

de_s, de_sd, de_l, de_ld = rel('de')
zh_s, zh_sd, zh_l, zh_ld = rel('zh')

de = {
0: "Die nubischen Dörfer bei Assuan: Farbe, Wasser und eine eigene Sprache | Egypt By Mosta",
13: "BLOG · 1. JANUAR 2027",
14: "Die nubischen Dörfer bei Assuan: Farbe, Wasser und eine eigene Sprache",
15: "1. Januar 2027 · 6 Min. Lesezeit",
16: "Auf der anderen Seite des Nils, gegenüber von Assuan, liegen Dörfer, in denen die Häuser bemalt sind, die Sprache nicht Arabisch ist und das Wasser in der Mitte von allem steht. Man kann sie leicht schlecht besuchen, und sie verdienen einen guten Besuch.",
17: "Foto: Alberto-g-rovi, CC BY-SA 3.0, über Wikimedia Commons.",
18: "Wo sie liegen",
19: "Die Dörfer liegen an beiden Ufern in Assuan und ziehen sich flussabwärts nach Süden. Die, die fast alle sehen, liegen am Westufer, eine kurze Bootsfahrt von der Corniche entfernt: Gharb Soheil und die Dörfer darum, und Siou auf der Insel Elephantine mitten im Fluss.",
20: "Sie sind kein Museum und kein Resort. Es wohnen Menschen dort, sie arbeiten in Assuan, fahren mit dem Boot zur Schule und halten Ziegen in den Gassen. Die bemalten Fassaden, für die du gekommen bist, sind die Wand von jemandes Haus.",
21: "Die Häuser, und die Farbe",
22: "Das nubische Haus ist um einen Hof gebaut, mit hohen Mauern, Kuppeldächern und kleinen Fenstern, die die Hitze draußen halten. Die Farbe ist die neuere Schicht: Blau, Türkis, Ocker und Rosa auf den Außenmauern, mit Mustern um die Türen und manchmal einem Krokodil darüber.",
23: "Ein Teil ist Dekoration für Besucher, ein anderer ist einfach der Geschmack der Leute für ihre Straße. Beides ist echt. Geh eine Gasse weiter weg vom Anleger und die Farbe verblasst zu gewöhnlichen Häusern, die sowieso die interessantere Hälfte des Dorfes sind.",
24: "Die Sprache, und die Umsiedlung",
25: "Nubier sprechen zu Hause Nubisch, nicht Arabisch. Rund um Assuan werden noch zwei Zweige gesprochen, und beide sind älter als das Arabisch um sie herum. Begrüßungen, Witze und Lieder laufen darin, und die Kinder wechseln die Sprache an der Tür.",
26: "Das zwanzigste Jahrhundert war hart für diesen Flussabschnitt. Als der Assuan-Staudamm gebaut wurde und der Nasser-See in den 1960er Jahren volllief, wurden Zehntausende Nubier von Land vertrieben, das ihre Familien jahrhundertelang bestellt hatten, einige in die Dörfer um Assuan, andere viel weiter nach Süden. Die Dörfer, durch die du gehst, sind zum Teil das Ergebnis dieser Umsiedlung. Das lohnt sich zu wissen, bevor du die hübschen Häuser fotografierst.",
27: "Was man dort macht",
28: "Fahr mit dem Boot hinüber, am späten Nachmittag wenn es geht, und geh zu Fuß. Trink Tee in einem Hof. Schau dir das Henna an, die Körbe und die Gewürzstände, und kauf etwas Kleines bei dem, der es gemacht hat.",
29: "Die Krokodilhäuser sind echt und seltsam: manche Familien halten ein Nilkrokodil in einem Becken im Wohnzimmer, ein Brauch aus der alten Verehrung des Tieres. Frag, bevor du hineingehst, und zahl, was verlangt wird, oder geh nicht hinein.",
30: "Frag, bevor du Menschen fotografierst, und nimm das Nein an. Kinder stellen sich hin und fragen danach nach Geld; entscheide, was fair ist, bevor du die Kamera hebst, nicht danach.",
31: "Wann man fährt, und was man wissen sollte",
32: "Am besten morgens und in den letzten zwei Stunden Licht. Mittags ist es heiß und die Gassen haben wenig Schatten. Das Boot ist der Weg hinüber; kläre Preis und Wartezeit, bevor du einsteigst, und fahr mit demselben Bootsmann zurück, wenn er dir gefallen hat.",
33: "Zieh dich an wie in Assuan, wo mehr bedeckt ist als in Kairo. Nimm Bargeld mit, denn nicht jeder Stand nimmt Karte, und geh mit Zeit zum Sitzen hin, nicht mit einer Liste zum Abarbeiten.",
34: "Foto: Fariza Radin, CC BY-SA 4.0, über Wikimedia Commons.",
35: "WO DAS HINPASST",
36: "Die Assuan-Seite",
37: "Die Assuan-Seite beschreibt die Stadt und den Fluss darum: wie lange bleiben, was sehen und für welche Reise es passt.",
38: "Assuan-Seite öffnen",
43: "WEITERLESEN",
44: "Ähnliche",
45: "Beiträge",
49: "Beitrag lesen",
56: "← Alle Beiträge",
46: "3. Dezember 2026",
47: "Assuan und Abu Simbel",
48: "Assuan und Abu Simbel: die nubischen Dörfer, die Tempel dazwischen und wie viel Zeit man braucht.",
50: "1. Januar 2027",
51: de_s,
52: de_sd,
53: "18. Dezember 2026",
54: de_l,
55: de_ld,
63: "Weiße Kuppeldächer eines nubischen Dorfes am Nilufer in Assuan, mit Booten darunter",
64: "Eine Straße in einem nubischen Dorf bei Assuan, ein Reiter auf einem Kamel vor bemalten Kuppelhäusern",
65: "Säulen des Tempels von Esna am Nil",
66: "Palmen und Wasser in einer ägyptischen Oase",
67: "Der Nil bei Luxor mit den Tempelsäulen im Vordergrund",
70: "Die nubischen Dörfer auf der anderen Seite des Nils, gegenüber von Assuan: die bemalten Häuser, die Sprache, was die Umsiedlung der 1960er Jahre bewirkt hat und wie man sie besucht, ohne sie zur Show zu machen.",
71: "Esna: der Tempel unter der Straße",
72: "Neun Meter unter dem Dorf, zur Hälfte noch verschüttet.",
}

zh = {
0: "阿斯旺对岸的努比亚村庄：颜色、水，和他们自己的语言 | Egypt By Mosta",
13: "博客 · 2027年1月1日",
14: "阿斯旺对岸的努比亚村庄：颜色、水，和他们自己的语言",
15: "2027年1月1日 · 6 分钟阅读",
16: "尼罗河对岸、阿斯旺的正对面，有一些村庄：房子刷了颜色，说的不是阿拉伯语，水在一切的中心。很容易看得潦草，也很值得看得认真。",
17: "图片：Alberto-g-rovi，CC BY-SA 3.0，来自维基共享资源。",
18: "它们在哪里",
19: "村子分布在阿斯旺两岸，并沿着河往南延伸。大多数人看到的那几个在西岸，从滨河大道坐一小段船就到：加尔布·苏海尔和它周围的村子，以及河中央象岛上的西乌。",
20: "这里不是博物馆，也不是度假村。有人住在这里，去阿斯旺上班，坐船上学，在巷子里养羊。你为了那些彩绘立面而来，而那是某个人家的外墙。",
21: "房子，和颜色",
22: "努比亚的房子围着院子建，高墙、圆顶、小窗，把热气挡在外面。颜色是较新的一层：外墙上的蓝、绿松石、赭黄和粉色，门周围画着图案，有时门上方还画一条鳄鱼。",
23: "一部分是给访客看的装饰，一部分只是人们喜欢自己的街这样。两者都是真的。从码头往里多走一条巷子，颜色就淡成普通人家，而那才是村子更有意思的一半。",
24: "语言，和迁离",
25: "努比亚人在家里说努比亚语，不说阿拉伯语。阿斯旺周边还有两支在用，两支都比周围的阿拉伯语更早。问好、开玩笑、唱歌都用它，孩子在门口就换语言。",
26: "二十世纪对这一段河岸很不容易。高坝建成、纳赛尔湖在六十年代蓄满时，几万名努比亚人离开了家族耕种了几百年的土地，一部分搬到阿斯旺周边的村子，一部分去了更南的地方。你走过的这些村子，有一部分就是那次迁离的结果。在拍那些漂亮房子之前，值得先知道这件事。",
27: "在那里做什么",
28: "坐船过去，能赶在傍晚最好，然后走路。在院子里喝杯茶。看看海娜、篮子和香料摊，跟做东西的人买一点小东西。",
29: "养鳄鱼的房子是真的，也很奇怪：有些人家在客厅的水池里养一条尼罗鳄，这习惯来自过去对这种动物的敬畏。进去之前先问，要多少钱就付多少，不然就别进。",
30: "拍人之前先问，也要接受拒绝。小孩会摆姿势，然后要钱；在举起相机之前想清楚什么算公道，别等拍完再想。",
31: "什么时候去，要知道什么",
32: "早上和最后两个小时的光最好。中午很热，巷子里没什么阴凉。船是到达的方式；上船前谈好价钱和等候时间，喜欢那个船夫就坐他的船回来。",
33: "穿得跟在阿斯旺一样，比开罗遮得多。带现金，不是每个摊子都能刷卡，也留出坐下来的时间，别拿着一份清单赶。",
34: "图片：Fariza Radin，CC BY-SA 4.0，来自维基共享资源。",
35: "这部分归在哪",
36: "阿斯旺页面",
37: "阿斯旺页面讲这座城市和周围的河：待多久、看什么、适合什么样的旅行。",
38: "打开阿斯旺页面",
43: "继续阅读",
44: "相关",
45: "文章",
49: "读这篇文章",
56: "← 全部文章",
46: "2026年12月3日",
47: "阿斯旺与阿布辛贝",
48: "阿斯旺与阿布辛贝：努比亚村庄、路上的神庙，以及要留多少时间。",
50: "2027年1月1日",
51: zh_s,
52: zh_sd,
53: "2026年12月18日",
54: zh_l,
55: zh_ld,
63: "阿斯旺尼罗河畔努比亚村庄的白色圆顶，下面停着船",
64: "阿斯旺附近努比亚村庄的一条街，一个骑骆驼的人经过彩绘的圆顶房子",
65: "尼罗河畔伊斯纳神庙的柱子",
66: "埃及绿洲里的棕榈和水",
67: "卢克索的尼罗河，前景是神庙的柱子",
70: "尼罗河对岸、阿斯旺正对面的努比亚村庄：彩绘的房子、语言、六十年代迁离带来的改变，以及怎样去看而不把它变成表演。",
71: "伊斯纳：街道下面的神庙",
72: "在老城下面九米，一半还埋着。",
}

for lang, d in (("de", de), ("zh", zh)):
    m = {S[i]: v for i, v in d.items()}
    pathlib.Path(f"stage2/{lang}/post-nubian-villages.json").write_text(
        json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    b = json.loads(pathlib.Path(f"stage2/{lang}/blog.json").read_text(encoding="utf-8"))
    b[S[14]] = m[S[14]]
    b[S[70]] = m[S[70]]
    pathlib.Path(f"stage2/{lang}/blog.json").write_text(
        json.dumps(b, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(lang, len(m))
