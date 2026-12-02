# -*- coding: utf-8 -*-
INTRO = ("Bienvenue dans votre guide de voyage en Turquie ! Du lundi 26 juillet au jeudi 12 août 2027, "
         "dix-huit jours entre Istanbul, le lac de Sapanca et Bursa. Pour chaque journée, je vous donne les lieux à visiter, "
         "les meilleurs horaires, et surtout les jours de fermeture à ne pas oublier. C'est parti !")

DAYS = {
    1: "Jour 1, lundi 26 juillet : arrivée à l'Aven Hotel, à Beyoğlu. Achetez votre Istanbulkart, puis promenez-vous sur la place Taksim "
       "et l'avenue İstiklal avec son tramway rouge. En fin de journée, montez à la tour de Galata pour le coucher du soleil, "
       "et terminez par un dîner à Karaköy et une balade sur Galataport.",
    2: "Jour 2, mardi 27 juillet : la vieille ville, Sultanahmet. Attention, le palais de Topkapı est fermé le mardi, on le garde pour demain. "
       "Commencez à neuf heures par Sainte-Sophie, puis la Mosquée Bleue, l'Hippodrome et la Citerne Basilique avec ses têtes de Méduse. "
       "L'après-midi, le Grand Bazar, et le coucher du soleil depuis la mosquée Süleymaniye.",
    3: "Jour 3, mercredi 28 juillet : le palais de Topkapı dès l'ouverture, avec le Harem et le Trésor. Pause au parc de Gülhane, "
       "puis la mosquée Rüstem Paşa et le Bazar aux épices. Goûtez le sandwich au poisson à Eminönü, "
       "et finissez la journée par une croisière sur le Bosphore au coucher du soleil.",
    4: "Jour 4, jeudi 29 juillet : le palais de Dolmabahçe, fermé le lundi, donc parfait aujourd'hui. Ensuite, la mosquée d'Ortaköy "
       "au pied du pont du Bosphore, avec un kumpir. Continuez vers Arnavutköy et Bebek, puis la forteresse de Rumeli Hisarı, "
       "et un dîner de poisson au bord de l'eau.",
    5: "Jour 5, vendredi 30 juillet : les îles des Princes. Ferry depuis Kabataş vers Büyükada, l'île sans voitures. "
       "Faites le tour à vélo, montez au monastère Saint-Georges, déjeunez au port et baignez-vous. "
       "Retour en ferry au coucher du soleil.",
    6: "Jour 6, samedi 31 juillet : la rive asiatique. Ferry vers Üsküdar, visite de la tour de Léandre au milieu du Bosphore, "
       "puis la grande mosquée de Çamlıca et sa vue panoramique. L'après-midi, le village coloré de Kuzguncuk, "
       "le marché de Kadıköy, et le coucher du soleil à Moda.",
    7: "Jour 7, dimanche 1er août : le Grand Bazar est fermé le dimanche, c'est donc le jour des quartiers. Les maisons colorées de Balat, "
       "le lycée grec de Fener, les mosaïques de Chora, la mosquée d'Eyüp Sultan, puis le téléphérique jusqu'à la colline Pierre Loti. "
       "Ce soir, préparez les valises.",
    8: "Jour 8, lundi 2 août : départ pour Sapanca, à environ deux heures de route. Je vous conseille de louer une voiture à partir d'aujourd'hui. "
       "Check-in au Best Western Plus Sapanca, puis promenade au bord du lac et dîner avec vue.",
    9: "Jour 9, mardi 3 août : journée nature. Petit-déjeuner de village à Maşukiye, cascades, tyrolienne et balançoire géante. "
       "Déjeuner de truite au bord de la rivière, puis le téléphérique de Kartepe avec sa vue sur le lac. "
       "En option, le parc animalier Ormanya.",
    10: "Jour 10, mercredi 4 août : route vers Bursa, la première capitale ottomane. Check-in au Kayhan City Hotel, "
        "déjeuner d'İskender kebab dans la maison d'origine, puis la Grande Mosquée, le caravansérail de la soie Koza Han, "
        "le bazar couvert, et les tombeaux d'Osman et Orhan au coucher du soleil.",
    11: "Jour 11, jeudi 5 août : le téléphérique d'Uludağ, l'un des plus longs du monde, un jour de semaine pour éviter la foule. "
        "Pique-nique et barbecue dans les prairies de Sarıalan, au frais. Prenez un pull ! "
        "En fin d'après-midi, la Mosquée Verte et le Tombeau Vert.",
    12: "Jour 12, vendredi 6 août : petit-déjeuner au village ottoman de Cumalıkızık, classé à l'UNESCO. "
        "Puis le pont-bazar d'Irgandı, le musée de la Ville, fermé le lundi, et le complexe de Muradiye. "
        "Attention, vendredi midi, les mosquées sont fermées aux visiteurs pendant la grande prière.",
    13: "Jour 13, samedi 7 août : la mer de Marmara. Le village de Tirilye, puis déjeuner de poisson à Mudanya. "
        "En fin de journée, Gölyazı, la presqu'île sur le lac d'Uluabat, pour une balade en barque au coucher du soleil. Magique !",
    14: "Jour 14, dimanche 8 août : retour à Istanbul, en voiture ou en ferry rapide depuis Mudanya. "
        "Check-in à l'Inntel Hotel à Taksim, puis promenade à Galataport, et un rooftop pour le coucher du soleil.",
    15: "Jour 15, lundi 9 août : beaucoup de musées sont fermés le lundi, alors on part sur l'eau ! "
        "Le grand tour du Bosphore en ferry public depuis Eminönü jusqu'à Anadolu Kavağı, à l'entrée de la mer Noire. "
        "Montée au château de Yoros, puis baklava chez Hafız Mustafa.",
    16: "Jour 16, mardi 10 août : le Pera Museum et sa célèbre toile du dresseur de tortues, le quartier chic de Nişantaşı, "
        "puis un vrai hammam turc pour se détendre. Soirée sur İstiklal.",
    17: "Jour 17, mercredi 11 août : derniers achats au Grand Bazar et au Bazar aux épices. En option, Miniatürk. "
        "Et pour finir en beauté : un dîner-croisière d'adieu sur le Bosphore illuminé.",
    18: "Jour 18, jeudi 12 août : dernier simit et dernier thé. Check-out avant midi, et transfert vers l'aéroport. "
        "Comptez une heure à une heure trente, et arrivez trois heures avant votre vol.",
}

OUTRO = ("Pour résumer les fermetures : Topkapı, le mardi. Dolmabahçe, Rumeli Hisarı et la plupart des musées, le lundi. "
         "Le Grand Bazar, le dimanche. Et les mosquées pendant les prières, surtout le vendredi midi. "
         "Vérifiez toujours les horaires la veille. Tout le détail est dans votre guide PDF. Bon voyage en Turquie !")
