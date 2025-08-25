from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def init_browser():
    opts = Options()
    # 1) Attaccati a Chrome già aperto con --remote-debugging-port=9222
    opts.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

    # 2) Disabilita notifiche via flag (non prefs)
    opts.add_argument("--disable-notifications")

    # Nessun window-size o start-maximized: prendi la finestra già aperta
    driver = webdriver.Chrome(options=opts)
    driver.implicitly_wait(5)
    return driver