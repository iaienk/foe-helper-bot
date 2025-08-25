from selenium import webdriver
from bot.browser import init_browser
from bot.actions.world_change import passa_al_prossimo_mondo, set_browser, vai_a_mondo, vai_a_mondo_gui
from bot.actions.expeditions import avvia_spedizione
from bot.utils.ritira_ricompense import ritira_reliquie, ritira_baule
from bot.actions.taverna import visita_taverna

def main():
    # 1) Avvia Chrome con la configurazione centralizzata
    browser = init_browser()
    
    # 2) Carica l’URL di FoE
    #browser.get("https://it0.forgeofempires.com/page/")

    # # 3) Login manuale
    # print("➡️ Effettua il login e poi premi Invio per continuare…")
    # input()

    set_browser(browser)

    avvia_spedizione()


if __name__ == "__main__":
    main()