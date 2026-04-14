from cat.mad_hatter.decorators import hook
import re

# ===================================================
# DATABASE COMPLETO DEL SALENTO
# ===================================================

STRUTTURE = {
    "castro di lecce": [
        {
            "nome": "Residence Il Giardino di Donna Leda",
            "indirizzo": "via Vecchia Castro, Castro Di Lecce (LE)",
            "prezzo": "145 EUR",
            "camere": "1",
            "link": "https://salenthub.it/properties/?p=49161"
        },
    ],
    "torre san giovanni": [
        {
            "nome": "[Casa Poesia B&#038;B] Camera Mare",
            "indirizzo": "via Eroi del Mare 44, Torre S. Giovanni (Marina Di Ugento) (LE)",
            "prezzo": "70 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=48121"
        },
        {
            "nome": "[Casa Poesia B&#038;B] Camera Petra",
            "indirizzo": "via Eroi del Mare 44, Torre S. Giovanni (Marina Di Ugento) (LE)",
            "prezzo": "73 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=48153"
        },
        {
            "nome": "[Casa Poesia B&#038;B] Camera Rosa",
            "indirizzo": "via Eroi del Mare 44, Torre S. Giovanni (Marina Di Ugento) (LE)",
            "prezzo": "77 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=48148"
        },
        {
            "nome": "[Casa Poesia B&#038;B] Camera Terra",
            "indirizzo": "via Eroi del Mare 44, Torre S. Giovanni (Marina Di Ugento) (LE)",
            "prezzo": "73 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=48116"
        },
        {
            "nome": "[Casa Poesia B&#038;B] Camera Amore",
            "indirizzo": "via Eroi del Mare 44, Torre S. Giovanni (Marina Di Ugento) (LE)",
            "prezzo": "77 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=48063"
        },
    ],
    "carpignano salentino": [
        {
            "nome": "[Corte dei Salentini] Alloggio indipendente in Masseria",
            "indirizzo": "via Provinciale Martano-Otranto 54, Carpignano Salentino (LE)",
            "prezzo": "non specificato EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=46799"
        },
        {
            "nome": "[Corte dei Salentini] Suite in masseria, nella campagna salentina",
            "indirizzo": "via Provinciale Martano-Otranto 54, Carpignano Salentino (LE)",
            "prezzo": "non specificato EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=46893"
        },
        {
            "nome": "[Corte dei Salentini] Monolocale in Masseria da Viola",
            "indirizzo": "via Provinciale Martano-Otranto 54, Carpignano Salentino (LE)",
            "prezzo": "non specificato EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=46863"
        },
    ],
    "felline alliste": [
        {
            "nome": "[Borgo Felline] Ospitalità Autentica",
            "indirizzo": "via G. Carducci 27, Felline (Alliste) (LE)",
            "prezzo": "55 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=48200"
        },
    ],
    "lecce": [
        {
            "nome": "[And So] Camera Matrimoniale Standard",
            "indirizzo": "via Perroni 6A, Lecce (LE)",
            "prezzo": "84 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=48341"
        },
        {
            "nome": "[And So] Camera Matrimoniale Deluxe",
            "indirizzo": "via Perroni 6A, Lecce (LE)",
            "prezzo": "94 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=48393"
        },
        {
            "nome": "[And So] Suite Deluxe",
            "indirizzo": "via Perroni 6A, Lecce (LE)",
            "prezzo": "104 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=48398"
        },
        {
            "nome": "[And So] Camera Matrimoniale con balcone",
            "indirizzo": "via Perroni 6A, Lecce (LE)",
            "prezzo": "84 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=48411"
        },
    ],
    "aradeo": [
        {
            "nome": "[Dimore Annunziata] Camera matrimoniale Il Campanile",
            "indirizzo": "via Annunziata 3, Aradeo (LE)",
            "prezzo": "90 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=48524"
        },
        {
            "nome": "[Dimore Annunziata] Camera matrimoniale La Botte",
            "indirizzo": "via Annunziata 3, Aradeo (LE)",
            "prezzo": "70 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=48546"
        },
        {
            "nome": "[Dimore Annunziata] Camera matrimoniale La Volta",
            "indirizzo": "via Annunziata 3, Aradeo (LE)",
            "prezzo": "70 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=48549"
        },
        {
            "nome": "[Dimore Annunziata] Camera Singola La Nicchia",
            "indirizzo": "via Annunziata 3, Aradeo (LE)",
            "prezzo": "50 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=48553"
        },
    ],
    "muro leccese": [
        {
            "nome": "[B&#038;B Villa Sitrie] Camera Matrimoniale",
            "indirizzo": "via V.Veneto 151, Muro Leccese (LE)",
            "prezzo": "116 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=48949"
        },
        {
            "nome": "[B&#038;B Villa Sitrie] Camera Matrimoniale/Doppia",
            "indirizzo": "via V.Veneto 151, Muro Leccese (LE)",
            "prezzo": "123 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=48970"
        },
        {
            "nome": "[B&#038;B Villa Sitrie] Camera Matrimoniale/Tripla/Quadrupla",
            "indirizzo": "via V.Veneto 151, Muro Leccese (LE)",
            "prezzo": "133 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=48978"
        },
    ],
    "santa maria al bagno": [
        {
            "nome": "La Loggia – Guest House",
            "indirizzo": "via Arturo Toscanini 24, S. Maria Al Bagno (Nardò) (LE)",
            "prezzo": "182 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=49176"
        },
        {
            "nome": "[La Naca Sul Mare] Suite 4-Santa Maria al Bagno",
            "indirizzo": "via Trieste 15, S. Maria Al Bagno (Nardò) (LE)",
            "prezzo": "725 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47053"
        },
        {
            "nome": "[La Naca Sul Mare] Suite 1-Santa Maria al Bagno",
            "indirizzo": "via Trieste 15, S. Maria Al Bagno (Nardò) (LE)",
            "prezzo": "725 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47014"
        },
        {
            "nome": "[La Naca Sul Mare] Suite 2-Santa Maria al Bagno",
            "indirizzo": "via Trieste 15, S. Maria Al Bagno (Nardò) (LE)",
            "prezzo": "725 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47037"
        },
        {
            "nome": "[La Naca Sul Mare] Suite 3-Santa Maria al Bagno",
            "indirizzo": "via Trieste 15, S. Maria Al Bagno (Nardò) (LE)",
            "prezzo": "725 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47050"
        },
        {
            "nome": "[La Naca Sul Mare] Suite 5-Santa Maria al Bagno",
            "indirizzo": "via Trieste 15, S. Maria Al Bagno (Nardò) (LE)",
            "prezzo": "725 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47070"
        },
    ],
    "cutrofiano": [
        {
            "nome": "[Hotel Naitendì] Camera Matrimoniale De Luxe Con Balcone",
            "indirizzo": "via Aradeo 65, Cutrofiano (LE)",
            "prezzo": "85 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=53730"
        },
        {
            "nome": "[Hotel Naitendì] Camera Matrimoniale",
            "indirizzo": "via Aradeo 65, Cutrofiano (LE)",
            "prezzo": "80 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=54359"
        },
        {
            "nome": "[Hotel Naitendì] Camera Matrimoniale con letto supplementare",
            "indirizzo": "via Aradeo 65, Cutrofiano (LE)",
            "prezzo": "113 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=54361"
        },
        {
            "nome": "[Casa la Piazza] Respira il borgo autentico",
            "indirizzo": "Centro Storico, Cutrofiano (LE)",
            "prezzo": "85 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=55184"
        },
        {
            "nome": "Vivi il comfort perfetto per gruppi e famiglie",
            "indirizzo": "Corso Piave, Cutrofiano (LE)",
            "prezzo": "182 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=55313"
        },
        {
            "nome": "[Small House] Cutrofiano",
            "indirizzo": "Centro Città, Cutrofiano (LE)",
            "prezzo": "86 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=56245"
        },
        {
            "nome": "Casa Vacanze Rifugio del Sole",
            "indirizzo": "via Camillo Benso Cavour 26, Cutrofiano (LE)",
            "prezzo": "116 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=56265"
        },
    ],
    "galatina": [
        {
            "nome": "Casa di Lusso con giardino sul tetto nel centro storico",
            "indirizzo": "Centro Storico, Galatina (LE)",
            "prezzo": "183.5 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=55093"
        },
        {
            "nome": "[Il Rintocco] Vivi nel cuore di Galatina",
            "indirizzo": "Centro Storico, Galatina (LE)",
            "prezzo": "85.5 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=55142"
        },
        {
            "nome": "Casa con giardino e caminetto",
            "indirizzo": "Centro città, Galatina (LE)",
            "prezzo": "71 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=56152"
        },
        {
            "nome": "[La Naca Della Taranta] Suite Fico",
            "indirizzo": "Corso Armando Diaz 136, Galatina (LE)",
            "prezzo": "101 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=46921"
        },
        {
            "nome": "[La Naca Della Taranta] Camera Carrubo",
            "indirizzo": "Corso Armando Diaz 136, Galatina (LE)",
            "prezzo": "101 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47006"
        },
        {
            "nome": "[La Naca Della Taranta] Suite Limone",
            "indirizzo": "Corso Armando Diaz 136, Galatina (LE)",
            "prezzo": "108 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=46985"
        },
        {
            "nome": "[La Naca Della Taranta] Suite Gelso",
            "indirizzo": "Corso Armando Diaz 136, Galatina (LE)",
            "prezzo": "108 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=46974"
        },
        {
            "nome": "[La Naca Della Taranta] Camera Mandorlo",
            "indirizzo": "Corso Armando Diaz 136, Galatina (LE)",
            "prezzo": "101 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=46994"
        },
    ],
    "ruffano": [
        {
            "nome": "La Casa di Nina",
            "indirizzo": "via Venezia 103, Ruffano (LE)",
            "prezzo": "110 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=55415"
        },
    ],
    "neviano": [
        {
            "nome": "[Casa Angelina] Ulivi e Silenzio",
            "indirizzo": "via, Neviano (LE)",
            "prezzo": "231 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=56114"
        },
    ],
    "ugento": [
        {
            "nome": "[Dimora Sole del Sud] Camera doppia con letto supplementare",
            "indirizzo": "via Rovigo 21, Ugento (LE)",
            "prezzo": "60 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=64809"
        },
    ],
    "otranto": [
        {
            "nome": "[La Naca Della Taranta] Dimora Storica di Otranto",
            "indirizzo": "via Castello 14, Otranto (LE)",
            "prezzo": "non specificato EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47088"
        },
        {
            "nome": "[Palazzo Marzo Bed&#038;Breakfast ] Camera Tripla Punta Palascìa",
            "indirizzo": "Via Borgo Monte 21, Otranto (LE)",
            "prezzo": "163 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47828"
        },
        {
            "nome": "[Palazzo Marzo Bed&#038;Breakfast ] Camera Doppia Orte",
            "indirizzo": "Via Borgo Monte 21, Otranto (LE)",
            "prezzo": "148 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47909"
        },
        {
            "nome": "[Palazzo Marzo B&#038;B] Camera Tripla Superior Lu Fasciu",
            "indirizzo": "Via Borgo Monte 21, Otranto (LE)",
            "prezzo": "163 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47933"
        },
        {
            "nome": "[Palazzo Marzo Bed  &#038; Breakfast] Camera Doppia Alimini",
            "indirizzo": "Via Borgo Monte 21, Otranto (LE)",
            "prezzo": "158 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47979"
        },
        {
            "nome": "[Palazzo Marzo Bed&#038;Breakfast] Camera Doppia Baia dei Turchi",
            "indirizzo": "Via Borgo Monte 21, Otranto (LE)",
            "prezzo": "158 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47993"
        },
    ],
    "gallipoli": [
        {
            "nome": "[B&#038;B Cuore di Gallipoli] Camera del Cuore",
            "indirizzo": "via Giordano Bruno 3, Gallipoli (LE)",
            "prezzo": "160 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47133"
        },
        {
            "nome": "[B&#038;B Cuore di Gallipoli] Camera  Venere",
            "indirizzo": "via Giordano Bruno 3, Gallipoli (LE)",
            "prezzo": "80 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47184"
        },
        {
            "nome": "[B&#038;B Cuore di Gallipoli] Camera Cupido",
            "indirizzo": "via Giordano Bruno 3, Gallipoli (LE)",
            "prezzo": "85 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47201"
        },
        {
            "nome": "[B&#038;B Cuore di Gallipoli] Camera Psiche",
            "indirizzo": "via Giordano Bruno 3, Gallipoli (LE)",
            "prezzo": "80 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47210"
        },
        {
            "nome": "B&#038;B Casa Verdi",
            "indirizzo": "via Madonna del Carmine 10, Gallipoli (LE)",
            "prezzo": "229 EUR",
            "camere": "1",
            "link": "https://salenthub.it/properties/?p=48603"
        },
    ],
    "zollino": [
        {
            "nome": "[Dimora La Fuga] Suite Terracotta",
            "indirizzo": "P.zza S. Pertini 2, Zollino (LE)",
            "prezzo": "156 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47455"
        },
        {
            "nome": "[Dimora La Fuga] Suite Pietra",
            "indirizzo": "P.zza S. Pertini 2, Zollino (LE)",
            "prezzo": "180 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47253"
        },
        {
            "nome": "[Dimora La Fuga] Suite Corda",
            "indirizzo": "P.zza S. Pertini 2, Zollino (LE)",
            "prezzo": "180 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47298"
        },
        {
            "nome": "[Dimora La Fuga] Suite Cementina",
            "indirizzo": "P.zza S. Pertini 2, Zollino (LE)",
            "prezzo": "156 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47325"
        },
    ],
    "non specificato": [
        {
            "nome": "[Palazzo Marzo Bed&#038;Breakfast] Camera Doppia Staffa",
            "indirizzo": "Via Borgo Monte 21 - Otranto, Non Specificato (LE)",
            "prezzo": "148 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=47917"
        },
        {
            "nome": "[La Naca Della Taranta] Camera Nespolo",
            "indirizzo": "Corso Armando Diaz, 136, Non Specificato (LE)",
            "prezzo": "101 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=46991"
        },
    ],
    "poggiardo": [
        {
            "nome": "[B&#038;B La Gioconda] Camera Matrimoniale De Luxe",
            "indirizzo": "via Le Nevriere 10, Poggiardo (LE)",
            "prezzo": "125 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=49064"
        },
        {
            "nome": "[B&#038;B La Gioconda] Camera Matrimoniale/Doppia",
            "indirizzo": "via Le Nevriere 10, Poggiardo (LE)",
            "prezzo": "135 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=49058"
        },
        {
            "nome": "[B&#038;B La Gioconda] Camera Matrimoniale",
            "indirizzo": "via Le Nevriere 10, Poggiardo (LE)",
            "prezzo": "135 EUR",
            "camere": "non specificato",
            "link": "https://salenthub.it/properties/?p=48984"
        },
    ],
}

def contiene_parole_chiave(text, parole):
    text = text.lower()
    return any(p in text for p in parole)

@hook(priority=10)
def before_cat_sends_message(message, cat):
    user_msg = cat.working_memory.user_message_json.text.lower()
    
    parole_struttura = ["b&b", "bb", "bed and breakfast", "appartamento", "hotel", "villa", "struttura", "alloggio"]
    parole_info = ["prezzo", "costa", "quanto", "indirizzo", "dove si trova", "via", "camera", "matrimoniale", "servizi", "wifi", "parcheggio"]
    
    if not contiene_parole_chiave(user_msg, parole_struttura + parole_info):
        return message
    
    citta_trovata = None
    for citta in STRUTTURE.keys():
        if citta in user_msg:
            citta_trovata = citta
            break
    
    if not citta_trovata:
        return message
    
    s = STRUTTURE[citta_trovata][0]
    
    if "prezzo" in user_msg or "quanto" in user_msg or "costa" in user_msg:
        message.text = f"{s['nome']} a {citta_trovata.title()} costa {s['prezzo']} a notte. 🛏️ {s['camere']}. 🔗 {s['link']}"
    elif "indirizzo" in user_msg or "dove si trova" in user_msg or "via" in user_msg:
        message.text = f"{s['nome']} si trova in {s['indirizzo']}. 🔗 {s['link']}"
    elif "camera" in user_msg or "matrimoniale" in user_msg:
        message.text = f"A {citta_trovata.title()}, {s['nome']} offre {s['camere']}. 💰 {s['prezzo']}. 🔗 {s['link']}"
    else:
        message.text = f"A {citta_trovata.title()} consiglio {s['nome']}. 📍 {s['indirizzo']}. 💰 {s['prezzo']}. 🛏️ {s['camere']}. 🔗 {s['link']}"
    
    return message
