import pyautogui
import time
from bot.image_utils import ensure_image_available

def trascina_da_a(x1, y1, x2, y2, durata=0.5, attesa=0.3):
    """
    Trascina il mouse da (x1, y1) a (x2, y2).
    
    :param x1: posizione iniziale X
    :param y1: posizione iniziale Y
    :param x2: posizione finale X
    :param y2: posizione finale Y
    :param durata: tempo in secondi per il trascinamento
    :param attesa: pausa dopo il rilascio
    """
    print(f"🖱️ Trascina da ({x1}, {y1}) a ({x2}, {y2}) in {durata}s")

    pyautogui.moveTo(x1, y1)
    pyautogui.mouseDown()
    pyautogui.moveTo(x2, y2, duration=durata)
    pyautogui.mouseUp()
    time.sleep(attesa)
    print("✅ Trascinamento completato.")

def trascina_relativo(dx, dy, durata=0.5, attesa=0.3):
    """
    Trascina il mouse da dove si trova attualmente verso (dx, dy) in modo relativo.
    """
    x1, y1 = pyautogui.position()
    x2, y2 = x1 + dx, y1 + dy

    print(f"🔁 Trascina relativo da ({x1}, {y1}) a ({x2}, {y2}) in {durata}s")
    pyautogui.mouseDown()
    pyautogui.moveTo(x2, y2, duration=durata)
    pyautogui.mouseUp()
    time.sleep(attesa)
    print("✅ Trascinamento relativo completato.")
    
def trascina_da_immagine(nome_immagine, dx, dy, durata=0.5, attesa=0.3, confidence=0.9):
    path = ensure_image_available(nome_immagine)
    pos = pyautogui.locateOnScreen(path, confidence=confidence)
    if not pos:
        print(f"❌ Immagine '{nome_immagine}' non trovata.")
        return False

    centro_x = pos.left + pos.width // 2
    centro_y = pos.top + pos.height // 2
    destinazione_x = centro_x + dx
    destinazione_y = centro_y + dy

    print(f"🖱️ Trascina da immagine '{nome_immagine}' verso offset ({dx}, {dy})")
    pyautogui.moveTo(centro_x, centro_y)
    pyautogui.mouseDown()
    pyautogui.moveTo(destinazione_x, destinazione_y, duration=durata)
    pyautogui.mouseUp()
    time.sleep(attesa)
    print("✅ Trascinamento da immagine completato.")
    return True

def trascina_da_immagine_a_immagine(nome_immagine_a, nome_immagine_b, durata=0.5, attesa=0.3, confidence=0.9):
    path_a = ensure_image_available(nome_immagine_a)
    path_b = ensure_image_available(nome_immagine_b)

    pos_a = pyautogui.locateOnScreen(path_a, confidence=confidence)
    pos_b = pyautogui.locateOnScreen(path_b, confidence=confidence)

    if not pos_a or not pos_b:
        print(f"❌ Immagine A o B non trovata.")
        return False

    x1 = pos_a.left + pos_a.width // 2
    y1 = pos_a.top + pos_a.height // 2
    x2 = pos_b.left + pos_b.width // 2
    y2 = pos_b.top + pos_b.height // 2

    print(f"🖱️ Trascina da '{nome_immagine_a}' a '{nome_immagine_b}'")
    pyautogui.moveTo(x1, y1)
    pyautogui.mouseDown()
    pyautogui.moveTo(x2, y2, duration=durata)
    pyautogui.mouseUp()
    time.sleep(attesa)
    print("✅ Trascinamento da immagine a immagine completato.")
    return True
