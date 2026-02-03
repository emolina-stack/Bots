from camoufox.sync_api import Camoufox
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from pathlib import Path
import cv2
import numpy as np

URL_PATH="https://transfiriendotest.ec/IFacturaEcuadorPanamericanLifeII/"
#F:\Bots\NavegadorCamoufox\anulados_emitidos_20260130_1421.csv
URL_EMITIDOS=Path(r"F:\\Bots\NavegadorCamoufox\anulados_emitidos.csv")    
URL_RECIBIDOS=Path(r"F:\\Bots\NavegadorCamoufox\anulados_recibidos.csv")  

def subir_anulaciones_files():
    with Camoufox(window=(1366, 768), headless=True) as browser:  # headless=True si no quieres verlo
        page = browser.new_page()
        page.goto(URL_PATH)
        page.wait_for_timeout(3000) 

        print("CARGA DE DOCUMENTOS ANULADOS" )
        print("LOGIN")
        usuario="usrBotRecepcion"
        page.type("#UserName", usuario, delay=400)
        print('INGRESO DE USERNAME: ', usuario)

        page.keyboard.press("Tab")
        #Password
        password="3#URfv]759M*"
        page.type("#Password", password, delay=400)
        print('INGRESO DE PASSWORD: *******')
        page.keyboard.press("Enter")

        page.wait_for_timeout(5000)
        print("MENU")
        page.get_by_role("link", name="Carga Masiva Documentos Anulados", exact=True).click()
    #   SUBIDA DE EMITIDOS
        print("SUBIDA DE DOCUMENTOS EMITIDOS ANULADOS")
        page.wait_for_selector('input[type="file"]', timeout=20000)
        page.wait_for_timeout(3000)
        page.set_input_files(
                'input[type="file"]',
                files=str(URL_EMITIDOS)
            )
        print("Archivo de emitidos subido!")
        print("GUARDAR DOCUMENTOS EMITIDOS")
        page.wait_for_timeout(3000)
        page.locator("#cpCol1_btnAceptar").click()

    #   SUBIDA DE RECIBIDOS
        page.wait_for_timeout(3000)
        print("SUBIDA DE DOCUMENTOS RECIBIDOS ANULADOS")
        page.wait_for_selector('input[type="file"]', timeout=20000)
        page.wait_for_timeout(3000)
        page.set_input_files(
                'input[type="file"]',
                files=str(URL_RECIBIDOS)
        )
        print("Archivo de recibidos subido!")
        print("GUARDAR DOCUMENTOS RECIBIDOS")
        page.wait_for_timeout(3000)
        page.locator("#cpCol1_btnAceptar").click()


        input("Inicia sesión y presiona Enter para continuar...")