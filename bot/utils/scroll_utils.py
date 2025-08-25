import time
from bot.image_utils import ensure_image_available
from bot.utils.image_clicker import click_image

def scroll(
    img_folder: str,
    direz: str = "down",
    volte: int = 1,
    confidence: float = 0.9,
    timeout: float = 2,
    click_delay: float = 0.0,
    interval: float = 0.0
):
    """
    Scorre il menu dei mondi (o qualsiasi lista di icone) cliccando
    sulla freccia up/down ripetutamente, con pochi ritardi.
    
    :param img_folder: sottocartella dentro img/ dove si trovano scroll_down.png / scroll_up.png
    :param direz: "down" o "up"
    :param volte: quante volte cliccare
    :param confidence: soglia per il matching dell'immagine
    :param timeout: timeout in secondi per ciascun click
    :param click_delay: delay dopo ciascun click (in secondi)
    :param interval: pausa fra un click e l'altro (in secondi)
    """
    nome = "scroll_down.png" if direz == "down" else "scroll_up.png"
    path = ensure_image_available(f"{img_folder}/{nome}")

    for _ in range(volte):
        click_image(
            path,
            confidence=confidence,
            timeout=timeout,
            click_delay=click_delay
        )
        if interval > 0:
            time.sleep(interval)