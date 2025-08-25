import time
import pyautogui
import os
from bot.utils.combat_locator import trova_punto_combattimento
from bot.image_utils import click_immagine, ensure_image_available

REL_TYPES_FOLDER = "reliquia_types"  # sotto img/
EXP_REGION = (0, 0, 6119, 4398)  

def ritira_baule(
    region: tuple = EXP_REGION,
    confidence: float = 0.75,
    timeout_per_freccia: float = 0.1,
    timeout_totale: float = 30.0,
    cycles: int = 3,
    timeout_ok: float = 3.0
) -> bool:
    """
    Dopo una vittoria, cerca la freccia gialla che indica il baule e clicca sotto.
    Usa la stessa logica di expediton_arrows:
      - cicla fino a `cycles` volte sulle immagini di freccia
      - per ogni freccia ci prova `timeout_per_freccia` secondi
      - se trova il match, clicca 50% sotto il bottom della freccia
    :param region: area (x,y,w,h) per limitare la ricerca
    :param confidence: soglia matching
    :param timeout_per_freccia: tempo di ricerca per ciascuna freccia
    :param timeout_totale: tempo massimo complessivo
    :param cycles: numero di cicli completi
    :return: True se clicca, False altrimenti
    """
    print("🎁 Ritiro baule: cerco la freccia gialla…")
    # piccolo delay per permettere al baule di comparire
    time.sleep(1)

    success = trova_punto_combattimento(
        confidence=confidence,
        timeout_per_freccia=timeout_per_freccia,
        timeout_totale=timeout_totale,
        region=region,
        cycles=cycles
    )

    if success:
        print("✅ Baule ritirato cliccando sotto la freccia!")
    else:
        print("⚠️ Non ho trovato la freccia per il baule, salto il ritiro.")
        
        time.sleep(1)

    # 3) Clicca su OK
    print("🔍 Cerco pulsante OK del popup baule…")
    if click_immagine("expeditions/brown_ok.png", confidence=confidence, timeout=timeout_ok):
        print("✅ Popup OK del baule chiuso.")
    else:
        print("⚠️ OK del popup baule non trovato, proseguo comunque.")

    return success

def ritira_reliquie(
    region: tuple = EXP_REGION,
    confidence: float = 0.75,
    timeout_per_reliquia: float = 0.1,
    timeout_totale: float = 30.0,
    cycles: int = 3,
    inter_cycle_delay: float = 0.3,
    timeout_ok: float = 3.0
) -> bool:
    """
    Cicla fino a `cycles` volte tutte le immagini in img/reliquia_types/:
      - per ciascuna prova `timeout_per_reliquia` secondi
      - se trovata, clicca al centro e poi chiude il popup OK
    Ritorna True se almeno una reliquia è stata ritirata, False altrimenti.
    """
    base_dir = os.path.join("img", REL_TYPES_FOLDER)
    start = time.time()

    print("🗺️ Ritiro reliquie: inizio ricerca…")
    # breve attesa per far comparire eventuali iconcine
    time.sleep(1)

    for cycle in range(1, cycles + 1):
        print(f"🔄 Ciclo reliquie {cycle}/{cycles}")
        for fname in sorted(os.listdir(base_dir)):
            if not fname.lower().endswith(".png"):
                continue

            rel_path = f"{REL_TYPES_FOLDER}/{fname}"
            prova_start = time.time()
            print(f"  🔎 Provo reliquia '{fname}'…", end=" ")

            pos = None
            while time.time() - prova_start < timeout_per_reliquia:
                try:
                    pos = pyautogui.locateOnScreen(
                        ensure_image_available(rel_path),
                        confidence=confidence,
                        region=region,
                        grayscale=True
                    )
                except Exception:
                    pos = None

                if pos:
                    print("trovata!")
                    break
                time.sleep(0.1)
            else:
                print("no.")
                continue

            # clicco al centro della reliquia
            x = pos.left + pos.width // 2
            y = pos.top  + pos.height // 2
            print(f"    🖱️ Click su reliquia in ({x},{y})")
            pyautogui.click(x, y)
            time.sleep(0.5)

            # chiudo l'OK del popup reliquie
            print("    🔍 Cerco e clicco OK reliquie…")
            if click_immagine("expeditions/brown_ok.png", confidence=confidence, timeout=timeout_ok):
                print("    ✅ Popup OK reliquie chiuso.")
            else:
                print("    ⚠️ OK reliquie non trovato.")

            return True

        # controlla timeout totale
        if time.time() - start > timeout_totale:
            print("⏳ Timeout totale reliquie raggiunto, esco.")
            return False

        # attesa prima del ciclo successivo
        time.sleep(inter_cycle_delay)

    print("❌ Nessuna reliquia trovata dopo tutti i cicli.")
    return False

def ritira_tutte_le_reliquie(region):
    """Chiama ritira_reliquie in loop finché trova reliquie."""
    count = 0
    while True:
        found = ritira_reliquie(region=region)
        if not found:
            break
        count += 1
        time.sleep(0.5)
    print(f"✅ Reliquie totali ritirate: {count}")