import json, pathlib
S = json.load(open('stage2/source/post-nubian-villages.json', encoding='utf-8'))
SS = json.load(open('stage2/source/post-siwa-place-by-place.json', encoding='utf-8'))

def rel(lang):
    siwa = json.load(open(f'stage2/{lang}/post-siwa-place-by-place.json', encoding='utf-8'))
    lux = json.load(open(f'stage2/{lang}/post-luxor-in-two-days.json', encoding='utf-8'))
    return siwa[SS[14]], siwa[SS[73]], lux[S[54]], lux[S[55]]

pt_s, pt_sd, pt_l, pt_ld = rel('pt')
pl_s, pl_sd, pl_l, pl_ld = rel('pl')

pt = {
0: "As aldeias núbias perto de Assuã: cor, água e uma língua própria | Egypt By Mosta",
13: "BLOG · 1 DE JANEIRO DE 2027",
14: "As aldeias núbias perto de Assuã: cor, água e uma língua própria",
15: "1 DE JANEIRO DE 2027 · 6 min de leitura",
16: "Do outro lado do Nilo, em frente a Assuã, há aldeias onde as casas são pintadas, a língua não é árabe e a água é o centro de tudo. São fáceis de visitar mal e merecem ser visitadas bem.",
17: "Foto: Alberto-g-rovi, CC BY-SA 3.0, via Wikimedia Commons.",
18: "Onde ficam",
19: "As aldeias ocupam as duas margens em Assuã e seguem o rio para sul. As que quase todos veem estão na margem oeste, a uma travessia curta de barco desde a cornice: Gharb Soheil e as aldeias em volta, e Siou na ilha Elefantina, no meio do rio.",
20: "Não são museu nem resort. Há gente a viver ali, que trabalha em Assuã, atravessa de barco para a escola e cria cabras nas vielas. As fachadas pintadas por que você veio são a parede da casa de alguém.",
21: "As casas, e a cor",
22: "A casa núbia organiza-se em volta de um pátio, com muros altos, telhados em cúpula e janelas pequenas que deixam o calor de fora. A cor é a camada mais nova: azul, turquesa, ocre e rosa nos muros exteriores, com desenhos em volta das portas e às vezes um crocodilo por cima.",
23: "Uma parte é decoração para quem visita e outra é simplesmente o gosto das pessoas pela sua rua. As duas são reais. Caminhe uma viela além do cais e a cor desaparece em casas comuns, que são de qualquer forma a metade mais interessante da aldeia.",
24: "A língua, e o deslocamento",
25: "Os núbios falam núbio em casa, não árabe. Duas vertentes ainda se falam em volta de Assuã, e as duas são mais antigas que o árabe que as rodeia. Saudações, piadas e canções passam por ela, e as crianças trocam de língua na porta.",
26: "O século XX foi duro neste trecho do rio. Quando a Barragem Alta foi construída e o lago Nasser encheu nos anos 1960, dezenas de milhares de núbios saíram de terras que as famílias cultivavam há séculos, alguns para as aldeias em volta de Assuã e outros muito mais para sul. As aldeias por onde você caminha são, em parte, resultado desse deslocamento. Vale saber antes de fotografar as casas bonitas.",
27: "O que fazer lá",
28: "Atravesse de barco, no fim da tarde se puder, e caminhe. Beba um chá num pátio. Veja a hena, os cestos e as bancas de especiarias, e compre algo pequeno a quem o fez.",
29: "As casas dos crocodilos são reais e estranhas: algumas famílias têm um crocodilo do Nilo num tanque na sala, um hábito que vem da antiga reverência pelo animal. Pergunte antes de entrar e pague o que pedirem, ou não entre.",
30: "Pergunte antes de fotografar pessoas e aceite o não. As crianças posam e depois pedem dinheiro; decida o que parece justo antes de levantar a câmera, não depois.",
31: "Quando ir, e o que saber",
32: "As manhãs e as duas últimas horas de luz são melhores. Ao meio-dia faz calor e as vielas têm pouca sombra. O barco é o modo de chegar; combine o preço e a espera antes de embarcar, e volte com o mesmo barqueiro se gostou dele.",
33: "Vista-se como em Assuã, que cobre mais que o Cairo. Leve dinheiro, porque nem toda banca aceita cartão, e vá com tempo para sentar em vez de com uma lista para cumprir.",
34: "Foto: Fariza Radin, CC BY-SA 4.0, via Wikimedia Commons.",
35: "ONDE ISSO SE ENCAIXA",
36: "A página de Assuã",
37: "A página de Assuã cobre a cidade e o rio em volta: quanto tempo ficar, o que ver e a que tipo de viagem serve.",
38: "Abrir a página de Assuã",
43: "LEIA TAMBÉM",
44: "Posts",
45: "relacionados",
49: "Ler o post",
56: "← Todos os posts",
46: "3 de dezembro de 2026",
47: "Assuã e Abu Simbel",
48: "Assuã e Abu Simbel: as aldeias núbias, os templos do caminho e quanto tempo reservar.",
50: "1 de janeiro de 2027",
51: pt_s,
52: pt_sd,
53: "18 de dezembro de 2026",
54: pt_l,
55: pt_ld,
63: "Telhados em cúpula brancos de uma aldeia núbia na margem do Nilo em Assuã, com barcos atracados abaixo",
64: "Uma rua de uma aldeia núbia perto de Assuã, um homem a cavalo de camelo passando por casas pintadas em cúpula",
65: "Colunas do templo de Esna, no Nilo",
66: "Palmeiras e água num oásis egípcio",
67: "O Nilo em Luxor com as colunas do templo em primeiro plano",
70: "As aldeias núbias do outro lado do Nilo, em frente a Assuã: as casas pintadas, a língua, o que o deslocamento dos anos 1960 fez e como visitá-las sem as transformar em espetáculo.",
71: "Esna: o templo sob a rua",
72: "Nove metros sob a vila, com metade ainda enterrada.",
}

pl = {
0: "Wioski nubijskie pod Asuanem: kolor, woda i własny język | Egypt By Mosta",
13: "BLOG · 1 STYCZNIA 2027",
14: "Wioski nubijskie pod Asuanem: kolor, woda i własny język",
15: "1 stycznia 2027 · 6 min czytania",
16: "Po drugiej stronie Nilu, naprzeciw Asuanu, są wioski, w których domy są pomalowane, język nie jest arabski, a woda jest w środku wszystkiego. Łatwo zwiedzić je źle i warto zwiedzić je dobrze.",
17: "Zdjęcie: Alberto-g-rovi, CC BY-SA 3.0, za pośrednictwem Wikimedia Commons.",
18: "Gdzie są",
19: "Wioski leżą na obu brzegach w Asuanie i ciągną się wzdłuż rzeki na południe. Te, które widzi prawie każdy, są na zachodnim brzegu, krótki rejs łodzią od promenady: Gharb Soheil i wioski wokół oraz Siou na wyspie Elefantyna, pośrodku rzeki.",
20: "To nie muzeum i nie kurort. Ludzie tam mieszkają, pracują w Asuanie, płyną łodzią do szkoły i trzymają kozy w zaułkach. Pomalowane fasady, po które przyjechałeś, to ściana czyjegoś domu.",
21: "Domy i kolor",
22: "Dom nubijski zbudowany jest wokół dziedzińca, z wysokimi murami, kopulastymi dachami i małymi oknami, które trzymają upał na zewnątrz. Kolor to nowsza warstwa: błękit, turkus, ochra i róż na murach zewnętrznych, wzory wokół drzwi, a czasem krokodyl nad nimi.",
23: "Część to dekoracja dla odwiedzających, a część to po prostu gust ludzi do własnej ulicy. Jedno i drugie jest prawdziwe. Przejdź jeden zaułek dalej od przystani i kolor gaśnie w zwykłych domach, które i tak są ciekawszą połową wioski.",
24: "Język i przesiedlenie",
25: "Nubijczycy mówią w domu po nubijsku, nie po arabsku. Wokół Asuanu mówi się jeszcze dwoma gałęziami i obie są starsze od otaczającego je arabskiego. Powitania, żarty i piosenki dzieją się w nim, a dzieci zmieniają język w progu.",
26: "Dwudziesty wiek był ciężki dla tego odcinka rzeki. Kiedy zbudowano Wielką Tamę i w latach sześćdziesiątych napełnił się Jezioro Nasera, dziesiątki tysięcy Nubijczyków opuściły ziemie, które ich rodziny uprawiały od stuleci, część do wiosek wokół Asuanu, a część znacznie dalej na południe. Wioski, po których chodzisz, są po części skutkiem tego przesiedlenia. Warto o tym wiedzieć, zanim sfotografujesz ładne domy.",
27: "Co tam robić",
28: "Przepłyń łodzią, późnym popołudniem, jeśli możesz, i idź pieszo. Wypij herbatę na dziedzińcu. Popatrz na hennę, kosze i stragany z przyprawami i kup coś małego od tego, kto to zrobił.",
29: "Domy z krokodylami są prawdziwe i dziwne: niektóre rodziny trzymają krokodyla nilowego w zbiorniku w salonie, zwyczaj sięgający dawnej czci dla tego zwierzęcia. Zapytaj, zanim wejdziesz, i zapłać, ile proszą, albo nie wchodź.",
30: "Zapytaj, zanim sfotografujesz ludzi, i przyjmij odmowę. Dzieci zapozują, a potem poproszą o pieniądze; zdecyduj, co jest uczciwe, zanim podniesiesz aparat, a nie po.",
31: "Kiedy jechać i co wiedzieć",
32: "Najlepsze są poranki i ostatnie dwie godziny światła. W południe jest gorąco, a w zaułkach mało cienia. Łódź to sposób, żeby tam dotrzeć; ustal cenę i czas czekania, zanim wsiądziesz, i wróć z tym samym przewoźnikiem, jeśli go polubiłeś.",
33: "Ubierz się jak w Asuanie, gdzie zakrywa się więcej niż w Kairze. Weź gotówkę, bo nie każdy stragan przyjmuje kartę, i jedź z czasem, żeby usiąść, a nie z listą do odhaczenia.",
34: "Zdjęcie: Fariza Radin, CC BY-SA 4.0, za pośrednictwem Wikimedia Commons.",
35: "GDZIE TO SIĘ MIEŚCI",
36: "Strona Asuanu",
37: "Strona Asuanu opisuje miasto i rzekę wokół: ile zostać, co zobaczyć i jakiemu wyjazdowi to służy.",
38: "Otwórz stronę Asuanu",
43: "CZYTAJ DALEJ",
44: "Powiązane",
45: "wpisy",
49: "Czytaj artykuł",
56: "← Wszystkie wpisy",
46: "3 grudnia 2026",
47: "Asuan i Abu Simbel",
48: "Asuan i Abu Simbel: nubijskie wioski, świątynie po drodze i ile czasu potrzeba.",
50: "1 stycznia 2027",
51: pl_s,
52: pl_sd,
53: "18 grudnia 2026",
54: pl_l,
55: pl_ld,
63: "Białe kopulaste dachy nubijskiej wioski nad Nilem w Asuanie, z łodziami zacumowanymi poniżej",
64: "Ulica nubijskiej wioski pod Asuanem, jeździec na wielbłądzie mijający pomalowane kopulaste domy",
65: "Kolumny świątyni w Esnie nad Nilem",
66: "Palmy i woda w egipskiej oazie",
67: "Nil w Luksorze z kolumnami świątyni na pierwszym planie",
70: "Nubijskie wioski po drugiej stronie Nilu, naprzeciw Asuanu: pomalowane domy, język, to co zrobiło przesiedlenie w latach sześćdziesiątych i jak je zwiedzać, nie robiąc z nich widowiska.",
71: "Esna: świątynia pod ulicą",
72: "Dziewięć metrów pod miasteczkiem, w połowie wciąż zasypana.",
}

for lang, d in (("pt", pt), ("pl", pl)):
    m = {S[i]: v for i, v in d.items()}
    pathlib.Path(f"stage2/{lang}/post-nubian-villages.json").write_text(
        json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    b = json.loads(pathlib.Path(f"stage2/{lang}/blog.json").read_text(encoding="utf-8"))
    b[S[14]] = m[S[14]]
    b[S[70]] = m[S[70]]
    pathlib.Path(f"stage2/{lang}/blog.json").write_text(
        json.dumps(b, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(lang, len(m))
