import os
import requests
import pyautogui
from pyautogui import ImageNotFoundException
import time
from bot.utils.image_clicker import click_image

IMG_FOLDER = os.path.join(os.getcwd(), "img")

def ensure_image_available(relative_path: str, url: str = "") -> str:
    filepath = os.path.join(IMG_FOLDER, relative_path)
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    if not os.path.exists(filepath):
        if url:
            print(f"📥 Scarico {relative_path} da {url}")
            with open(filepath, "wb") as f:
                f.write(requests.get(url).content)
        else:
            raise FileNotFoundError(f"❌ Immagine '{relative_path}' non trovata in locale e nessun URL fornito.")
    else:
        print(f"✅ Immagine '{relative_path}' già disponibile")

    return filepath

def locate_and_click_image(relative_path: str, url: str = "", confidence: float = 0.85, region: tuple = None):
    path = ensure_image_available(relative_path, url)
    print(f"🔍 Cerco immagine: {relative_path}")

    try:
        location = pyautogui.locateOnScreen(path, confidence=confidence, region=region)

        if location:
            pyautogui.moveTo(location.left + location.width // 2, location.top + location.height // 2)
            pyautogui.click()
            print("🖱️ Click eseguito!")
            return True
        else:
            print("❌ Immagine non trovata a schermo.")
            return False
    except Exception as e:
        print(f"⚠️ Errore durante la ricerca dell'immagine: {e}")
        return False

def click_immagine(nome: str, confidence: float = 0.9, timeout: float = 5) -> bool:
    """
    Wrapper che scarica (se serve) e clicca un'immagine in img/...
    """
    path = ensure_image_available(nome)
    return click_image(path, confidence=confidence, timeout=timeout)

def bottom_click(
    relative_path: str,
    confidence: float = 0.9,
    timeout: float = 5,
    vertical_fraction: float = 0.8,
    click_delay: float = 0.3
) -> bool:
    """
    Cerca l'immagine in img/<relative_path> e, se trovata, clicca in bottom-center,
    posizionandosi al `vertical_fraction` dell'altezza (es. 0.8 = 4/5).
    """
    from .image_utils import ensure_image_available
    path = ensure_image_available(relative_path)

    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            pos = pyautogui.locateOnScreen(path, confidence=confidence)
        except ImageNotFoundException:
            pos = None
        except Exception:
            pos = None

        if pos:
            # centro orizzontale
            x = pos.left + pos.width // 2
            # 4/5 verticale
            y = pos.top + int(pos.height * vertical_fraction)
            pyautogui.click(x, y)
            time.sleep(click_delay)
            return True

        time.sleep(0.2)

    return False