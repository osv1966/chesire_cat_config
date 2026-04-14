from cat.mad_hatter.decorators import hook
import re
import difflib
import json
import os
from collections import defaultdict

def load_strutture():
    json_path = os.path.join(os.path.dirname(__file__), "strutture.json")
    if not os.path.exists(json_path):
        print(f"❌ File non trovato: {json_path}")
        return {}
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    strutture = {}
    for item in data:
        page = item.get('pageContent', '')
        localita_match = re.search(r'LOCALITA:\s*(.+)', page)
        if not localita_match:
            continue
        citta_raw = localita_match.group(1).strip().lower()
        citta = citta_raw.replace(' (marina di ugento)', '').replace(' (alliste)', '').replace(' (nardò)', '').strip()
        titolo_match = re.search(r'Titolo:\s*(.+)', page)
        indirizzo_match = re.search(r'INDIRIZZO:\s*(.+)', page)
        prezzo_match = re.search(r'Prezzo:\s*(.+) EUR', page)
        camere_match = re.search(r'Camere:\s*(.+)', page)
        servizi_match = re.search(r'Servizi:\s*(.+)', page)
        link_match = re.search(r'🔗 LINK DIRETTO:\s*(.+)', page)
        struttura = {
            "nome": titolo_match.group(1).strip() if titolo_match else "Struttura",
            "indirizzo": indirizzo_match.group(1).strip() if indirizzo_match else "N/A",
            "prezzo": f"{prezzo_match.group(1).strip()} EUR" if prezzo_match else "non specificato",
            "camere": camere_match.group(1).strip() if camere_match else "non specificato",
            "servizi": servizi_match.group(1).strip() if servizi_match else "non specificato",
            "link": link_match.group(1).strip() if link_match else "#"
        }
        if citta not in strutture:
            strutture[citta] = []
        strutture[citta].append(struttura)
    print(f"✅ Caricate {len(strutture)} città")
    return strutture

STRUTTURE = load_strutture()

def raggruppa_automatico():
    gruppi = defaultdict(lambda: {"citta": None, "camere": []})
    for citta, elenco in STRUTTURE.items():
        for s in elenco:
            nome_camera = s['nome']
            match_parentesi = re.search(r'\[(.*?)\]', nome_camera)
            if match_parentesi:
                base = match_parentesi.group(1).strip()
            else:
                match = re.search(r'^(.*?)(?:\s+[Cc]amera|\s+[Ss]uite|\s+[Aa]ppartamento|\s+[Mm]onolocale|\s+[Vv]illa)', nome_camera)
                if match:
                    base = match.group(1).strip()
                else:
                    base = nome_camera.split(' - ')[0].split(' | ')[0]
            base = base.replace('&#038;', '&').replace('B&amp;B', 'B&B')
            base = re.sub(r'\s+', ' ', base).strip()
            if len(base) < 2:
                base = nome_camera[:30]
            if gruppi[base]["citta"] is None:
                gruppi[base]["citta"] = citta
            if s not in gruppi[base]["camere"]:
                gruppi[base]["camere"].append(s)
    print(f"✅ Raggruppate {len(gruppi)} strutture")
    return dict(gruppi)

GRUPPI = raggruppa_automatico()

def get_language(text):
    text = text.lower()
    eng_words = ['beach', 'hotel', 'bed', 'breakfast', 'price', 'address', 'room', 'services', 'accommodation']
    ita_words = ['spiaggia', 'hotel', 'bed', 'breakfast', 'prezzo', 'indirizzo', 'camera', 'servizi', 'b&b', 'struttura']
    eng_score = sum(1 for w in eng_words if w in text)
    ita_score = sum(1 for w in ita_words if w in text)
    return 'en' if eng_score > ita_score else 'it'

@hook(priority=10)
def before_cat_sends_message(message, cat):
    user_msg = cat.working_memory.user_message_json.text.lower()
    lang = get_language(user_msg)
    
    # Parole chiave per attivare il plugin (solo strutture)
    parole_struttura = ["b&b", "bb", "bed and breakfast", "appartamento", "hotel", "villa", "struttura", "alloggio", "strutture", "accommodation", "camera", "camere", "prezzo", "costi", "link", "indirizzo"]
    
    # Falsi positivi da evitare (cibo, bevande, esperienze)
    falsi_positivi = ["caffè", "caffe", "ristorante", "spiaggia", "gelato", "pizza", "panino", "birra", "vino", "aperitivo", "colazione", "pranzo", "cena"]
    
    parole_lista = ["tutte", "tutti", "elenco", "lista", "list", "all"]
    
    # Se contiene falsi positivi, passa all'AI
    if any(p in user_msg for p in falsi_positivi):
        return message
    
    contiene_nome = any(nome_base.lower() in user_msg for nome_base in GRUPPI.keys())
    
    if not any(p in user_msg for p in parole_struttura) and not contiene_nome:
        return message
    
    for nome_base, info in GRUPPI.items():
        if nome_base.lower() in user_msg:
            camere = info["camere"]
            citta = info["citta"]
            if not camere:
                continue
            if len(camere) == 1:
                s = camere[0]
                if lang == 'en':
                    message.text = f"**{s['nome']}** in {citta.title()}. 📍 {s['indirizzo']}. 💰 {s['prezzo']} per night. 🔗 {s['link']}"
                else:
                    message.text = f"**{s['nome']}** a {citta.title()}. 📍 {s['indirizzo']}. 💰 {s['prezzo']} a notte. 🔗 {s['link']}"
                return message
            else:
                if lang == 'en':
                    response = f"🏡 **{nome_base}** has {len(camere)} rooms:\n\n"
                    for i, s in enumerate(camere, 1):
                        nome_camera = s['nome'].split('] ')[-1] if '] ' in s['nome'] else s['nome']
                        response += f"{i}. **{nome_camera}**\n   💰 {s['prezzo']} per night\n   🔗 {s['link']}\n\n"
                else:
                    response = f"🏡 **{nome_base}** ha {len(camere)} camere:\n\n"
                    for i, s in enumerate(camere, 1):
                        nome_camera = s['nome'].split('] ')[-1] if '] ' in s['nome'] else s['nome']
                        response += f"{i}. **{nome_camera}**\n   💰 {s['prezzo']} a notte\n   🔗 {s['link']}\n\n"
                message.text = response
                return message
    
    for citta in STRUTTURE.keys():
        if citta in user_msg:
            strutture = STRUTTURE[citta]
            if any(p in user_msg for p in parole_lista):
                if lang == 'en':
                    response = f"🏡 Accommodations in {citta.title()}:\n\n"
                    for i, s in enumerate(strutture, 1):
                        response += f"{i}. **{s['nome']}**\n   📍 {s['indirizzo']}\n   💰 {s['prezzo']} per night\n   🔗 {s['link']}\n\n"
                else:
                    response = f"🏡 Ecco le strutture a {citta.title()}:\n\n"
                    for i, s in enumerate(strutture, 1):
                        response += f"{i}. **{s['nome']}**\n   📍 {s['indirizzo']}\n   💰 {s['prezzo']} a notte\n   🔗 {s['link']}\n\n"
                message.text = response
                return message
            s = strutture[0]
            if lang == 'en':
                message.text = f"I recommend **{s['nome']}** in {citta.title()}. 📍 {s['indirizzo']}. 💰 {s['prezzo']} per night. 🔗 {s['link']}"
            else:
                message.text = f"A {citta.title()} consiglio **{s['nome']}**. 📍 {s['indirizzo']}. 💰 {s['prezzo']} a notte. 🔗 {s['link']}"
            return message
    
    return message
