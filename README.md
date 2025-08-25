# Forge of Empires Helper Bot

[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-demo-orange.svg)]()
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux-lightgrey.svg)]()

Bot helper per **Forge of Empires**, scritto in Python, che automatizza alcune azioni ripetitive nel gioco tramite Selenium e PyAutoGUI.  
Supporta spedizioni di gilda, cambio mondo, raccolta taverna e altre azioni di supporto.  

---


🇮🇹 **Descrizione (Italiano)**  
Questo progetto è un **bot helper per Forge of Empires**, scritto in Python, che automatizza alcune azioni ripetitive nel gioco tramite Selenium e PyAutoGUI.  
Include funzioni per:  
- Cambio mondo automatico o diretto  
- Gestione spedizioni di gilda (apertura, combattimenti, ritiri premi e reliquie)  
- Visita e raccolta taverna  
- Azioni demo per raccolta produzioni e visite amici  

⚠️ **Avvertenza**: questo progetto è fornito solo a scopo di studio/dimostrativo. Non è un software ufficiale di InnoGames.

---

## 🚀 Installazione

1. Clona la repository:  
   ```bash
   git clone https://github.com/iaienk/foe-helper-bot.git
   cd foe-helper-bot

Crea un ambiente virtuale e installa i requisiti:

python -m venv .venv
source .venv/bin/activate   # Linux/macOS
.venv\Scripts\activate      # Windows
pip install -r requirements.txt

Avvia Chrome con porta di debug:

chrome.exe --remote-debugging-port=9222 --user-data-dir="C:/ChromeDebug"

Copia worlds.json.example → worlds.json e inserisci le tue credenziali FoE.

⚙️ Configurazione

worlds.json → contiene i mondi FoE e le credenziali (non commitare mai questo file).

img/ → contiene screenshot per il riconoscimento (icone spedizioni, taverna, login ecc.).

.gitignore → già protegge worlds.json.

Esempio worlds.json.example:

[
  { "name": "Arvahall", "url": "https://it1.forgeofempires.com/game/index", "username": "__PUT_USERNAME__", "password": "__PUT_PASSWORD__" }
]

▶️ Utilizzo

Esegui lo script principale:

python main.py

All'interno del file main.py puoi scegliere quali azioni lanciare (spedizioni, taverna, cambio mondo, ecc.).

bot/
  actions/
    expeditions.py
    taverna.py
    world_change.py
  utils/
    drag_utils.py
    expeditions_combat.py
    combat_locator.py
    scroll_utils.py
  browser.py
  image_utils.py
img/   # screenshot
worlds.json.example
main.py

🇬🇧 Description (English)
This project is a helper bot for Forge of Empires, written in Python, automating repetitive in-game tasks via Selenium and PyAutoGUI.
It includes functions for:

Automatic or direct world change

Guild expedition management (open, battles, loot and relics collection)

Tavern visit and reward collection

Demo actions for production collection and friends' tavern visit

⚠️ Disclaimer: this project is provided for educational/demo purposes only. It is not affiliated with InnoGames.

🚀 Installation

Clone the repository:

git clone https://github.com/iaienk/foe-helper-bot.git
cd foe-helper-bot

Create a virtual environment and install requirements:

python -m venv .venv
source .venv/bin/activate   # Linux/macOS
.venv\Scripts\activate      # Windows
pip install -r requirements.txt

Start Chrome with remote debugging:

chrome.exe --remote-debugging-port=9222 --user-data-dir="C:/ChromeDebug"

⚙️ Configuration

worlds.json → contains FoE worlds and credentials (never commit this file).

img/ → contains screenshots for recognition (expeditions, tavern, login etc.).

.gitignore → already excludes worlds.json.

Example worlds.json.example:

[
  { "name": "Arvahall", "url": "https://it1.forgeofempires.com/game/index", "username": "__PUT_USERNAME__", "password": "__PUT_PASSWORD__" }
]

▶️ Usage

Run the main script:

python main.py


Inside main.py, choose which action to launch (expeditions, tavern, world change, etc.).

📂 Project structure

bot/
  actions/
    expeditions.py
    taverna.py
    world_change.py
  utils/
    drag_utils.py
    expeditions_combat.py
    combat_locator.py
    scroll_utils.py
  browser.py
  image_utils.py
img/   # screenshots
worlds.json.example
main.py