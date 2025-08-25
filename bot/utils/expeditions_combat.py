import time
import pyautogui
from bot.image_utils import ensure_image_available, click_immagine
from pyautogui import ImageNotFoundException

def wait_and_click_image(name, confidence=0.77, timeout=2, delay=1):
    from pyautogui import ImageNotFoundException
    path = ensure_image_available(f"expeditions/{name}")
    print(f"🔍 Cerco '{name}' con timeout {timeout}s...")
    start_time = time.time()

    while time.time() - start_time < timeout:
        try:
            pos = pyautogui.locateOnScreen(path, confidence=confidence)
            if pos:
                pyautogui.moveTo(pos.left + pos.width // 2, pos.top + pos.height // 2)
                pyautogui.click()
                time.sleep(delay)
                print(f"✅ '{name}' cliccato.")
                return True
        except ImageNotFoundException:
            pass
        except Exception as e:
            print(f"⚠️ Errore durante ricerca '{name}': {e}")
        time.sleep(0.3)

    print(f"❌ '{name}' non trovato entro il timeout.")
    return False

def leggi_esito_battaglia(
    timeout: float = 5.0,
    confidence: float = 0.9,
    region: tuple = None
) -> str:
    """
    Ritorna 'vittoria', 'sconfitta' o None se non riconosciuto entro timeout.
    Usa le immagini img/expeditions/vittoria.png e img/expeditions/sconfitta.png.
    """
    vittoria_path = ensure_image_available("expeditions/vittoria.png")
    sconfitta_path = ensure_image_available("expeditions/sconfitta.png")
    start = time.time()

    while time.time() - start < timeout:
        try:
            if pyautogui.locateOnScreen(vittoria_path, confidence=confidence, region=region):
                return "vittoria"
        except ImageNotFoundException:
            pass
        except Exception as e:
            # ignora eventuali errori di PyAutoGUI
            print(f"⚠️ Errore in leggi_esito_battaglia (vittoria): {e}")

        try:
            if pyautogui.locateOnScreen(sconfitta_path, confidence=confidence, region=region):
                return "sconfitta"
        except ImageNotFoundException:
            pass
        except Exception as e:
            print(f"⚠️ Errore in leggi_esito_battaglia (sconfitta): {e}")

        time.sleep(0.2)

    return None

def esegui_combattimento(
    confidence: float = 0.9,
    timeout_auto: float = 5.0,
    timeout_ok: float = 5.0,
    region_esito: tuple = None
) -> str:
    """
    Esegue il flow di combattimento e restituisce l'esito:
      - 'vittoria' | 'sconfitta' | None
    Gestisce sia 1 che 2 fasi di battaglia automatica.
    """
    print("⚔️ Inizio flusso di combattimento...")

    # 1) Attacca o difendi
    if click_immagine("expeditions/attacca.png", confidence=confidence, timeout=2):
        print("✅ Attacco selezionato.")
    elif click_immagine("expeditions/difendi.png", confidence=confidence, timeout=2):
        print("✅ Difesa selezionata.")
    else:
        print("❌ Né 'attacca' né 'difendi' trovati.")
        return None

    # 2) Sostituisci unità
    if not click_immagine("expeditions/sostituisci_unita.png", confidence=confidence, timeout=2):
        print("❌ 'Sostituisci unità' non trovato.")
        return None

    # 3) Primo click su "battaglia automatica"
    print("▶️ Avvio 'battaglia automatica'…")
    if not click_immagine("expeditions/battaglia_automatica.png", confidence=confidence, timeout=timeout_auto):
        print("❌ 'Battaglia automatica' non trovata.")
        return None

    # dammi il tempo per completare la prima fase
    time.sleep(1.5)

    # 4) Verifico se c'è una seconda fase
    print("▶️ Controllo seconda fase di 'battaglia automatica'…")
    if click_immagine("expeditions/battaglia_automatica.png", confidence=confidence, timeout=2):
        # → Ho cliccato la seconda battaglia
        print("🔁 Seconda battaglia automatica cliccata.")
        # do un altro po' di tempo per finire la seconda fase
        time.sleep(1.5)

        # 5a) Leggo esito **prima** dell'OK finale
        print("🔍 Leggo esito dopo seconda fase…")
        esito = leggi_esito_battaglia(timeout=timeout_ok, confidence=confidence, region=region_esito)
        if esito == "vittoria":
            print("🏆 Vittoria!")
        elif esito == "sconfitta":
            print("💀 Sconfitta…")
        else:
            print("❓ Esito non riconosciuto o timeout scaduto.")

        # 6a) Click OK finale
        if click_immagine("expeditions/ok.png", confidence=confidence, timeout=timeout_ok):
            print("✅ Popup finale chiuso (dopo 2 fasi).")
        else:
            print("⚠️ OK finale non trovato (dopo 2 fasi).")

    else:
        # → Nessuna seconda fase: single-battle
        print("ℹ️ Solo una fase di battaglia, leggo esito…")
        time.sleep(1)  # lascia comparire il risultato

        # 5b) Leggo esito **prima** del click su OK
        esito = leggi_esito_battaglia(timeout=timeout_ok, confidence=confidence, region=region_esito)
        if esito == "vittoria":
            print("🏆 Vittoria!")
        elif esito == "sconfitta":
            print("💀 Sconfitta…")
        else:
            print("❓ Esito non riconosciuto o timeout scaduto.")

        # 6b) Click OK finale
        if click_immagine("expeditions/ok.png", confidence=confidence, timeout=timeout_ok):
            print("✅ Popup finale chiuso (single fase).")
        else:
            print("⚠️ OK finale non trovato (single fase).")

    print("🏁 Flusso di battaglia terminato.")
    return esito