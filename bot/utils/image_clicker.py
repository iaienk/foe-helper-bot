import time
import pyautogui
from pyautogui import ImageNotFoundException

def click_image(
    path: str,
    confidence: float = 0.8,
    timeout: float = 5,
    click_delay: float = 1.0
) -> bool:
    """
    Cerca l'immagine sullo schermo entro `timeout` secondi e, se la trova, ci clicca sopra.
    :param path: percorso assoluto al file immagine
    :param confidence: soglia di matching (0-1)
    :param timeout: tempo massimo in secondi per tentativi
    :param click_delay: attesa dopo il click
    :return: True se cliccato, False altrimenti
    """
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            pos = pyautogui.locateOnScreen(path, confidence=confidence)
        except ImageNotFoundException:
            pos = None
        except Exception as e:
            print(f"⚠️ Errore in locateOnScreen('{path}'): {e}")
            pos = None

        if pos:
            pyautogui.click(pos.left + pos.width // 2, pos.top + pos.height // 2)
            time.sleep(click_delay)
            return True

        time.sleep(0.3)

    return False