from cat.mad_hatter.decorators import hook
import json
import os

def load_services():
    json_path = os.path.join(os.path.dirname(__file__), "services.json")
    if not os.path.exists(json_path):
        print(f"❌ File servizi non trovato")
        return []
    with open(json_path, 'r', encoding='utf-8') as f:
        return json.load(f)

SERVICES = load_services()
print(f"✅ Caricati {len(SERVICES)} servizi")

def get_language(text):
    text = text.lower()
    eng_words = ['transfer', 'rent', 'boat', 'tour', 'experience', 'bike', 'wine', 'photo', 'scooter']
    ita_words = ['transfer', 'noleggio', 'barca', 'tour', 'esperienza', 'bici', 'vino', 'foto', 'scooter']
    eng_score = sum(1 for w in eng_words if w in text)
    ita_score = sum(1 for w in ita_words if w in text)
    return 'en' if eng_score > ita_score else 'it'

@hook(priority=5)
def before_cat_sends_message(message, cat):
    user_msg = cat.working_memory.user_message_json.text.lower()
    lang = get_language(user_msg)
    
    # Mappa domande -> categoria
    mappa_categorie = {
        'barca': ['barca', 'gommone', 'pedalo', 'pedalò', 'canoa', 'escursione', 'noleggio barche', 'imbarcazione', 'elite', 'jolly', 'cayman', 'ocean', 'rascala'],
        'auto': ['noleggio auto', 'auto', 'macchina', 'smart', 'supercar', 'comfort', 'renault', 'ciclomotore', 'scooter', 'motorino', '50cc'],
        'transfer': ['transfer', 'taxi', 'aeroporto', 'brindisi', 'bari', 'navetta'],
        'foto': ['fotografico', 'foto', 'shooting', 'ritratto', 'fotografia'],
        'tour': ['tour', 'guidato', 'matera', 'valle', 'itria', 'polignano'],
        'vino': ['vino', 'degustazione', 'cantina', 'wine', 'palamà', 'metiusco'],
        'capelli': ['capelli', 'parrucchiere', 'hairstylist', 'piega', 'taglio', 'colore']
    }
    
    categoria_trovata = None
    for categoria, parole in mappa_categorie.items():
        for p in parole:
            if p in user_msg:
                categoria_trovata = categoria
                break
        if categoria_trovata:
            break
    
    if not categoria_trovata:
        return message
    
    # Filtra servizi per categoria
    servizi_filtrati = []
    for s in SERVICES:
        if s.get('categoria') == categoria_trovata:
            servizi_filtrati.append(s)
    
    if not servizi_filtrati:
        return message
    
    titoli = {
        'barca': '🚤 Noleggio Barche e Imbarcazioni',
        'auto': '🚗 Noleggio Auto e Scooter',
        'transfer': '🚕 Transfer e Taxi',
        'foto': '📸 Servizio Fotografico',
        'tour': '🏛️ Tour Guidati',
        'vino': '🍷 Degustazioni Vini',
        'capelli': '💇 Hair Stylist'
    }
    
    titolo_ita = titoli.get(categoria_trovata, '🛎️ Servizi SalentHub')
    titolo_eng = {
        'barca': '🚤 Boat and Watercraft Rental',
        'auto': '🚗 Car and Scooter Rental',
        'transfer': '🚕 Transfer and Taxi',
        'foto': '📸 Photography Service',
        'tour': '🏛️ Guided Tours',
        'vino': '🍷 Wine Tastings',
        'capelli': '💇 Hair Stylist'
    }.get(categoria_trovata, '🛎️ SalentHub Services')
    
    if lang == 'en':
        response = f"{titolo_eng}:\n\n"
        for s in servizi_filtrati[:5]:
            prezzo = s.get('prezzo', 'N/A')
            nome = s.get('nome', 'Service')
            response += f"**{nome}**"
            if prezzo and prezzo != '0' and prezzo != 'su richiesta':
                response += f" – 💰 {prezzo}€"
            elif prezzo == 'su richiesta':
                response += f" – 📞 price on request"
            response += f"\n🔗 {s.get('link', '#')}\n\n"
    else:
        response = f"{titolo_ita}:\n\n"
        for s in servizi_filtrati[:5]:
            prezzo = s.get('prezzo', 'N/A')
            nome = s.get('nome', 'Servizio')
            response += f"**{nome}**"
            if prezzo and prezzo != '0' and prezzo != 'su richiesta':
                response += f" – 💰 {prezzo}€"
            elif prezzo == 'su richiesta':
                response += f" – 📞 prezzo su richiesta"
            response += f"\n🔗 {s.get('link', '#')}\n\n"
    
    message.text = response
    return message
