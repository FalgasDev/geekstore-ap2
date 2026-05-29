import threading
import time
import requests

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import uvicorn
from main import app


def iniciar_servidor():

    uvicorn.run(app, host="127.0.0.1", port=8000)


def esperar_servidor():

    for _ in range(10):

        try:

            requests.get("http://127.0.0.1:8000/docs")

            return

        except:

            time.sleep(1)


def test_compra_e2e():

    servidor = threading.Thread(target=iniciar_servidor, daemon=True)

    servidor.start()

    esperar_servidor()

    options = Options()

    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)

    driver.get("http://127.0.0.1:8000")

    driver.find_element(By.ID, "input-produto").send_keys("teclado")
    driver.find_element(By.ID, "input-cartao").send_keys("1234-5678")
    driver.find_element(By.ID, "btn-comprar").click()

    WebDriverWait(driver, 15).until(
        EC.text_to_be_present_in_element((By.ID, "mensagem"), "aprovada")
    )

    mensagem = driver.find_element(By.ID, "mensagem").text

    assert "aprovada" in mensagem.lower()

    driver.quit()
