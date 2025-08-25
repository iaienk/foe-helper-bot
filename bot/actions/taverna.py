# bot/actions/taverna.py

import time
import pyautogui
from bot.utils.drag_utils import trascina_da_a
from bot.image_utils import locate_and_click_image

def visita_taverna():
    """
    Apre la taverna, seleziona la sala (attiva o normale),
    raccoglie le ricompense (raccogli_active o raccogli),
    e chiude il popup brown_ok.
    """
    
     # 0) Scroll della mappa: trascina verso il basso di 300px
    print("🔄 Scorro la mappa per trovare la taverna…")
    width, height = pyautogui.size()
    x1, y1 = width // 2, 220
    x2, y2 = x1, y1 + 1900
    trascina_da_a(x1, y1, x2, y2, durata=0.5, attesa=1)
    
    time.sleep(0.5)
    
    # 1) Apri la taverna
    print("🚪 Apertura taverna…")
    if locate_and_click_image("taverna/taverna_active.png", url="", confidence=0.9):
        print("✅ Taverna (active) aperta.")
    elif locate_and_click_image("taverna/taverna.png", url="", confidence=0.9):
        print("✅ Taverna aperta.")
    else:
        print("❌ Nessuna icona 'taverna_active.png' né 'taverna.png' trovata.")
        return False
    time.sleep(0.5)

    # 2) Seleziona la sala: prima sala_active, poi sala
    print("🔍 Seleziono la sala...")
    if locate_and_click_image("taverna/sala_active.png", url="", confidence=0.9):
        print("✅ Sala attiva selezionata.")
    elif locate_and_click_image("taverna/sala.png", url="", confidence=0.9):
        print("✅ Sala selezionata.")
    else:
        print("❌ Nessuna icona 'sala.png' o 'sala_active.png' trovata.")
        return False
    time.sleep(0.5)

    # 3) Raccogli le ricompense: prova raccogli_active, poi raccogli
    print("🏆 Ritiro ricompense taverna...")
    if locate_and_click_image("taverna/raccogli.png", url="", confidence=0.9):
        print("✅ 'raccogli_active.png' cliccato.")
    elif locate_and_click_image("taverna/raccogli_active.png", url="", confidence=0.9):
        print("✅ 'raccogli.png' cliccato.")
    else:
        print("❌ Nessun pulsante 'raccogli_active.png' o 'raccogli.png' trovato.")
        return False
    time.sleep(0.5)

    # 4) Chiudi il popup con brown_ok
    print("🔘 Chiudo popup di conferma...")
    if locate_and_click_image("taverna/brown_ok.png", url="", confidence=0.9):
        print("✅ Popup 'brown_ok.png' chiuso.")
    else:
        print("ℹ️ Popup 'brown_ok.png' non trovato, proseguo.")

    print("✅ Flusso taverna completato con successo.")
    return True
