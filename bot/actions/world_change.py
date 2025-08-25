import time
from urllib.parse import urlparse
from bot.utils.scroll_utils import scroll
from bot.image_utils import click_immagine

IMG_FOLDER = "login"
MONDI = [
    "arvahall", "brisgard", "cirgard", "dinegu", "east-nagach",
    "fel-dranghyr", "greifental", "houndsmoor", "jaims", "korch", "langendorn"
]

_browser = None

def set_browser(browser):
    """Deve essere chiamato da main() dopo init_browser()"""
    global _browser
    _browser = browser

def get_browser():
    if _browser is None:
        raise RuntimeError("Browser non inizializzato: ricordati di chiamare set_browser()")
    return _browser

def get_current_index_from_url(browser):
    """
    Estrae l'indice del mondo dall'hostname 'itN.forgeofempires.com'.
    Ritorna N-1 (0-based) o None se non riesce a interpretarlo.
    """
    current = browser.current_url
    try:
        hostname = urlparse(current).hostname
    except Exception as e:
        print(f"⚠️ Errore nel parsing di URL '{current}': {e}")
        return None

    if not hostname:
        print(f"⚠️ hostname non disponibile per URL '{current}'")
        return None

    # es. hostname = 'it3.forgeofempires.com'
    sub = hostname.split(".", 1)[0]  # → 'it3'
    if not sub.startswith("it") or not sub[2:].isdigit():
        print(f"❌ '{sub}' non è nel formato itN")
        return None

    idx = int(sub[2:]) - 1
    # MONDI deve essere importato nel modulo
    if 0 <= idx < len(MONDI):
        return idx
    else:
        print(f"❌ Indice {idx} fuori range per MONDI")
        return None


def passa_al_prossimo_mondo():
    browser = get_browser()
    
    print("⏳ Metti in primo piano FoE… attendo 5s")
    time.sleep(5)

    # logout e apertura menu
    if not click_immagine(f"{IMG_FOLDER}/logout.png"):
        print("❌ Logout fallito.")
        return False
    if not click_immagine(f"{IMG_FOLDER}/world_change.png"):
        print("❌ Menu cambio mondo non aperto.")
        return False

    # indice corrente da URL
    idx = get_current_index_from_url(browser)
    if idx is None:
        print(f"❌ Non posso leggere itN da {browser.current_url}")
        return False
    print(f"✅ Mondo corrente: {MONDI[idx]} (it{idx+1})")

    # prossimo indice
    next_idx = (idx + 1) % len(MONDI)
    next_world = MONDI[next_idx]
    print(f"🔁 Passo a: {next_world} (it{next_idx+1})")

    # scroll solo se serve
    if 6 <= next_idx <= 8:
        scroll(IMG_FOLDER, "down", 1)
    elif next_idx >= 9:
        scroll(IMG_FOLDER, "down", 2)

    # click sul mondo successivo
    if not click_immagine(f"{IMG_FOLDER}/{next_world}.png"):
        print(f"❌ Icona '{next_world}.png' non trovata.")
        return False

    # attendi caricamento e chiudi popup OK se presente
    print("⏳ Attendo il caricamento del nuovo mondo…")
    time.sleep(4)
    print("🔍 Cerco pulsante OK nel mondo appena caricato…")
    if click_immagine(f"{IMG_FOLDER}/ok.png", timeout=2):
        print("✅ Ho chiuso il popup di benvenuto con OK.")
    else:
        print("ℹ️ Nessun popup OK trovato, continuo il flusso.")

    print("✅ Mondo cambiato con successo.")
    return True


def vai_a_mondo(browser, mondo_target):
    """
    Apre il menu cambio mondo e seleziona direttamente `mondo_target`.
    Es: vai_a_mondo(browser, "brisgard")
    """
    mondo = mondo_target.lower().strip().replace(" ", "-")
    if mondo not in MONDI:
        print(f"❌ Mondo `{mondo_target}` non valido.")
        return False

    print(f"🚪 Cambio diretto a: {mondo}")

    # logout + apri menu
    click_immagine(f"{IMG_FOLDER}/logout.png")
    click_immagine(f"{IMG_FOLDER}/world_change.png")

    # scroll necessario in base all'indice
    idx = MONDI.index(mondo)
    passi_down = 0
    if 6 <= idx <= 8:
        passi_down = 1
    elif idx >= 9:
        passi_down = 2

    if passi_down:
        print(f"🔽 Scroll down {passi_down} volte")
        scroll(IMG_FOLDER, "down", passi_down)

    # click sul mondo target
    if click_immagine(f"{IMG_FOLDER}/{mondo}.png"):
        print(f"✅ Selezionato `{mondo}`")
    else:
        print(f"❌ Icona `{mondo}.png` non trovata.")
        return False

    # chiudi popup OK se presente
    time.sleep(5)
    if click_immagine(f"{IMG_FOLDER}/ok.png", timeout=3):
        print("✅ Popup OK chiuso.")
    else:
        print("ℹ️ Nessun popup OK.")

    print("🏁 Cambio mondo completato.")
    return True

def vai_a_mondo_gui(mondo_target: str) -> bool:
    """
    Seleziona direttamente un mondo qualsiasi, usando solo PyAutoGUI.
    Non serve Selenium: il browser deve essere in foreground.
    :param mondo_target: nome del mondo, es. "korch"
    :return: True se cliccato, False altrimenti
    """
    mondo = mondo_target.lower().strip().replace(" ", "-")
    if mondo not in MONDI:
        print(f"❌ Mondo `{mondo_target}` non valido.")
        return False

    print(f"🚪 Cambio diretto a: {mondo}")

    # 1) Logout + apri menu cambio mondo
    click_immagine(f"{IMG_FOLDER}/logout.png")
    click_immagine(f"{IMG_FOLDER}/world_change.png")

    # 2) Scroll in base all’indice
    idx = MONDI.index(mondo)
    passi_down = 0
    if   6 <= idx <=  8: passi_down = 1
    elif  idx >=  9:     passi_down = 2

    if passi_down:
        print(f"🔽 Scroll down {passi_down} volte")
        # scroll_utils.scroll accetta (img_folder, direz, volte,…)
        from bot.utils.scroll_utils import scroll
        scroll(IMG_FOLDER, "down", passi_down, click_delay=0.0, interval=0.0)

    # 3) Click sull’icona del mondo
    if not click_immagine(f"{IMG_FOLDER}/{mondo}.png"):
        print(f"❌ Icona `{mondo}.png` non trovata.")
        return False

    # 4) Chiudi eventuale popup “OK”
    time.sleep(3)
    if click_immagine(f"{IMG_FOLDER}/ok.png", timeout=2):
        print("✅ Popup OK chiuso.")
    else:
        print("ℹ️ Nessun popup OK.")

    print("🏁 Cambio mondo completato.")
    return True
