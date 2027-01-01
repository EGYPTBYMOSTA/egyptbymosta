import json, pathlib
S = json.load(open('stage2/source/post-nubian-villages.json', encoding='utf-8'))
SS = json.load(open('stage2/source/post-siwa-place-by-place.json', encoding='utf-8'))

es_siwa = json.load(open('stage2/es/post-siwa-place-by-place.json', encoding='utf-8'))
es_lux = json.load(open('stage2/es/post-luxor-in-two-days.json', encoding='utf-8'))

es = {
0: "Los pueblos nubios junto a Asuán: color, agua y una lengua propia | Egypt By Mosta",
13: "BLOG · 1 DE ENERO DE 2027",
14: "Los pueblos nubios junto a Asuán: color, agua y una lengua propia",
15: "1 DE ENERO DE 2027 · 6 min de lectura",
16: "Al otro lado del río, frente a Asuán, hay pueblos donde las casas están pintadas, la lengua no es árabe y el agua es el centro de todo. Son fáciles de visitar mal y merecen visitarse bien.",
17: "Foto: Alberto-g-rovi, CC BY-SA 3.0, vía Wikimedia Commons.",
18: "Dónde están",
19: "Los pueblos están en las dos orillas de Asuán y a lo largo del río al sur. Los que casi todos ven están en la orilla oeste, a un paseo corto en barca desde la cornisa: Gharb Soheil y los pueblos de alrededor, y Siou en la isla Elefantina, en medio del río.",
20: "No son un museo ni un resort. Allí vive gente, que trabaja en Asuán, cruza en barca al colegio y tiene cabras en los callejones. Las fachadas pintadas por las que has venido son la pared de la casa de alguien.",
21: "Las casas, y el color",
22: "La casa nubia se organiza alrededor de un patio, con muros altos, tejados abovedados y ventanas pequeñas que dejan fuera el calor. El color es la capa más nueva: azul, turquesa, ocre y rosa en los muros de fuera, con dibujos alrededor de las puertas y a veces un cocodrilo encima.",
23: "Una parte es decoración para el visitante y otra es simplemente cómo le gusta a la gente su calle. Las dos son reales. Camina un callejón más allá del embarcadero y el color se apaga en casas normales, que es la mitad más interesante del pueblo.",
24: "La lengua, y el traslado",
25: "Los nubios hablan nubio en casa, no árabe. Alrededor de Asuán se hablan todavía dos ramas, y las dos son más antiguas que el árabe que las rodea. Los saludos, las bromas y las canciones pasan por ella, y los niños cambian de lengua en la puerta.",
26: "El siglo XX fue duro en este tramo del río. Cuando se construyó la Presa Alta y se llenó el lago Nasser en los años sesenta, decenas de miles de nubios salieron de tierras que sus familias habían trabajado durante siglos, algunos a los pueblos alrededor de Asuán y otros mucho más al sur. Los pueblos por los que caminas son, en parte, el resultado de ese traslado. Conviene saberlo antes de fotografiar las casas bonitas.",
27: "Qué hacer allí",
28: "Cruza en barca, a última hora de la tarde si puedes, y camina. Toma un té en un patio. Mira la henna, las cestas y los puestos de especias, y compra algo pequeño a quien lo hizo.",
29: "Las casas de cocodrilos son reales y raras: algunas familias tienen un cocodrilo del Nilo en un tanque en el salón, una costumbre que viene de la vieja reverencia por el animal. Pregunta antes de entrar y paga lo que pidan, o no entres.",
30: "Pregunta antes de fotografiar a alguien y acepta el no. Los niños posarán para ti y luego pedirán dinero; decide qué te parece justo antes de levantar la cámara, no después.",
31: "Cuándo ir, y qué saber",
32: "Las mañanas y las dos últimas horas de luz son mejores. A mediodía hace calor y los callejones tienen poca sombra. La barca es la forma de llegar; acuerda el precio y la espera antes de subir, y vuelve con el mismo barquero si te gustó.",
33: "Vístete como en Asuán, que cubre más que El Cairo. Lleva efectivo, porque no todos los puestos aceptan tarjeta, y ve con tiempo para sentarte en lugar de con una lista que tachar.",
34: "Foto: Fariza Radin, CC BY-SA 4.0, vía Wikimedia Commons.",
35: "DÓNDE ENCAJA ESTO",
36: "La página de Asuán",
37: "La página de Asuán cubre la ciudad y el río alrededor: cuánto quedarse, qué ver y a qué tipo de viaje le va.",
38: "Abrir la página de Asuán",
43: "SEGUIR LEYENDO",
44: "Artículos",
45: "relacionados",
49: "Leer el artículo",
56: "← Todos los artículos",
46: "3 de diciembre de 2026",
47: "Asuán y Abu Simbel",
48: "Asuán y Abu Simbel: los pueblos nubios, los templos del camino y cuánto tiempo hace falta.",
50: "1 de enero de 2027",
51: es_siwa[SS[14]],
52: es_siwa[SS[73]],
53: "18 de diciembre de 2026",
54: es_lux[S[54]],
55: es_lux[S[55]],
63: "Tejados abovedados blancos de un pueblo nubio a la orilla del Nilo en Asuán, con barcas amarradas debajo",
64: "Una calle de un pueblo nubio junto a Asuán, un jinete en camello pasando entre casas abovedadas pintadas",
65: "Columnas del templo de Esna, junto al Nilo",
66: "Palmeras y agua en un oasis egipcio",
67: "El Nilo en Luxor con las columnas del templo en primer plano",
70: "Los pueblos nubios al otro lado del Nilo, frente a Asuán: las casas pintadas, la lengua, lo que hizo el traslado de los años sesenta y cómo visitarlos sin convertirlos en un espectáculo.",
71: "Esna: el templo bajo la calle",
72: "Nueve metros bajo el pueblo, con la mitad todavía enterrada.",
}

for lang, d in (("es", es),):
    m = {S[i]: v for i, v in d.items()}
    pathlib.Path(f"stage2/{lang}/post-nubian-villages.json").write_text(
        json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(lang, len(m))
