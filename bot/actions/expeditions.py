import time
from bot.image_utils import locate_and_click_image, click_immagine
from bot.utils.combat_locator import trova_punto_combattimento
from bot.utils.expeditions_combat import esegui_combattimento
from bot.utils.ritira_ricompense import ritira_baule, ritira_tutte_le_reliquie

EXP_REGION = (0, 0, 6119, 3398)  

def avvia_spedizione(browser=None):
    print("🚪 Avvio spedizione di Gilda...")

    # Se vogliamo essere sicuri che il gioco sia pronto
    print("⏳ Attendi 5 secondi per mettere in primo piano la finestra di Forge of Empires...")
    time.sleep(5)

    success = locate_and_click_image(
        relative_path="expeditions/icon_spedizione.png",
        url="",  # immagine locale
        confidence=0.92
    )

    if success:
        print("✅ Spedizione aperta con successo.")
    else:
        print("⚠️ Icona spedizione non trovata. Assicurati che la finestra sia in primo piano e l’immagine corretta.")

    time.sleep(1)
    
    # contatore di sconfitte consecutive
    sconfitte_consecutive = 0

    # 2) Ciclo finché ci sono tentativi
    while True:
        # 2a) Verifico se ho finito i tentativi
        if locate_and_click_image(
            relative_path="expeditions/tentativi_zero.png",
            url="",
            confidence=0.93
        ):
            print("🛑 Nessun tentativo rimasto, esco dal ciclo.")
            break

        print("✅ Tentativi disponibili, procedo al combattimento…")

        # 2b) Trovo il punto di combattimento
        print("⚔️ Trovando punto di combattimento…")
        if not trova_punto_combattimento(region=EXP_REGION):
            print("❌ Punto combattimento non trovato, esco dal ciclo.")
            break

        # 2c) Eseguo il combattimento
        esito = esegui_combattimento(region_esito=EXP_REGION)

        # 2d) Gestisco eventuale popup intermedio
        if click_immagine("expeditions/brown_ok.png", confidence=0.9, timeout=2):
            print("✅ Popup intermediario chiuso.")

        # 2e) Se vittoria, ritiro baule e reliquie
        if esito == "vittoria":
            print("🎉 Vittoria! Ritiro premi…")
            ok_baule = ritira_baule(region=EXP_REGION)
            if not ok_baule:
                print("⚠️ Freccia per il baule non trovata — interrompo il ciclo.")
                break
            
        else:
            print(f"💀 Sconfitta ({sconfitte_consecutive+1}° consecutiva).")
            sconfitte_consecutive += 1

        # 2f) Se due sconfitte di fila, esco anticipatamente
        if sconfitte_consecutive >= 2:
            print("❌ 2 sconfitte consecutive: termino il ciclo e torno in città.")
            break

        # 2f) Piccola pausa prima del prossimo ciclo
        time.sleep(1)

        # 3) Ritiro TUTTE le reliquie **prima** di tornare in città
    print("🔍 Controllo e ritiro eventuali reliquie residue…")
    ritira_tutte_le_reliquie(region=EXP_REGION)
    
    # 4) Alla fine, torno alla città solo una volta
    print("↩️ Torno alla città…")
    locate_and_click_image(
        relative_path="expeditions/torna_citta.png",
        url="",
        confidence=0.95
    )

    print("✅ Flusso spedizione completato.")