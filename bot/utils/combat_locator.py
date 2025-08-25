# bot/utils/combat_locator.py

import os
import time
import pyautogui
from bot.image_utils import ensure_image_available
from pyautogui import ImageNotFoundException

# ← Assicurati che questo corrisponda esattamente alla cartella sotto img/
ARROWS_FOLDER = "expedition_arrows"
EXP_REGION = (0, 0, 6119, 4398)  

def trova_punto_combattimento(
    confidence: float = 0.77,
    timeout_per_freccia: float = 0.1,
    timeout_totale: float = 30.0,
    region: tuple = EXP_REGION ,
    cycles: int = 3
) -> bool:
    """
    Scorre fino a `cycles` volte tutte le frecce in img/expedition_arrows/:
     - per ciascuna prova a trovarla per `timeout_per_freccia` secondi
     - appena trova un match, clicca 50% sotto la fine della freccia
       (y = top + 1.5 * height) e ritorna True
    Se non trova nulla entro `timeout_totale`, ritorna False.
    """
    base_dir = os.path.join("img", ARROWS_FOLDER)
    start = time.time()

    for cycle in range(1, cycles + 1):
        print(f"🔄 Ciclo frecce {cycle}/{cycles}")
        for fname in sorted(os.listdir(base_dir)):
            if not fname.lower().endswith(".png"):
                continue

            rel_path = f"{ARROWS_FOLDER}/{fname}"
            prova_start = time.time()
            print(f"  🔎 Provo freccia '{fname}'…", end=" ")

            pos = None
            while time.time() - prova_start < timeout_per_freccia:
                try:
                    pos = pyautogui.locateOnScreen(
                        ensure_image_available(rel_path),
                        confidence=confidence,
                        region=region,
                        grayscale=True
                    )
                except ImageNotFoundException:
                    pos = None

                if pos:
                    print("trovata!")
                    break
                time.sleep(0.2)
            else:
                print("no.")
                continue

            # appena trovata, click 50% sotto la fine
            x = pos.left + pos.width // 2
            y = pos.top + pos.height + int(pos.height * 0.5)
            print(f"    🖱️ Click a ({x},{y}) → 50% oltre il bottom")
            pyautogui.click(x, y)
            time.sleep(0.3)
            return True

        # timeout totale?
        if time.time() - start > timeout_totale:
            print("⏳ Timeout totale generale raggiunto, esco.")
            return False

        # breve attesa prima del ciclo successivo
        if cycle < cycles:
            time.sleep(0.2)

    print("❌ Nessuna freccia trovata dopo tutti i cicli.")
    return False
