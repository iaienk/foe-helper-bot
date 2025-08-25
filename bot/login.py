import time

def login(browser, world):
    browser.get(world["url"])
    time.sleep(5)
    # Oppure puoi inserire direttamente l’URL del gioco: `https://zz1.forgeofempires.com/game/index`

    # In alternativa, login manuale + wait:
    print(f"Effettua login per {world['name']}, attendo 30s...")
    time.sleep(30)
