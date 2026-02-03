from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import undetected_chromedriver as uc
from selenium.webdriver.support.select import Select

import time, datetime
from datetime import datetime, timedelta
import sys

CHROME_MAJOR_VERSION = 144

BRAVE_PATH = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
SRI_URL = "https://srienlinea.sri.gob.ec/auth/realms/Internet/protocol/openid-connect/auth?client_id=app-sri-claves-angular&redirect_uri=https%3A%2F%2Fsrienlinea.sri.gob.ec%2Fsri-en-linea%2F%2Fcontribuyente%2Fperfil&state=04b7b077-e0ef-489f-81df-fa7e8b371002&nonce=79d20507-d1a2-4f75-843b-0f0f48e13c3a&response_mode=fragment&response_type=code&scope=openid"

options = uc.ChromeOptions()

# Prueba A: Sin binary_location → suele eliminar la ventana extra (recomendado para empezar)
options.binary_location = BRAVE_PATH  # Comenta esta línea primero

# Flags para estabilidad y menos procesos
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--no-first-run")
options.add_argument("--no-default-browser-check")
options.add_argument("--process-per-site")  # reduce procesos auxiliares
options.add_argument("--disable-background-networking")
options.add_argument("--disable-gpu")  # a veces ayuda en Windows

driver = None

try:
    wait = WebDriverWait(driver, 20)
    print(f"Intentando con major version {CHROME_MAJOR_VERSION}...")
    driver = uc.Chrome(
        options=options,
        version_main=CHROME_MAJOR_VERSION,
        use_subprocess=True,
        suppress_welcome=True
    )
    driver.maximize_window()

    print("¡Driver iniciado OK!")
    driver.set_page_load_timeout(60)

    # Carga SRI directamente
    driver.get(SRI_URL)
    time.sleep(10)  # Dale tiempo para redirects y carga
    print("SRI cargó → URL final:")
    print("Título de la página:")

    # Aquí agrega tu login cuando funcione la carga
    # Ejemplo básico (ajusta selectores si cambian)
    time.sleep(3)
    driver.find_element("id", "usuario").send_keys("1792602688001")
    driver.find_element("id", "ciAdicional").send_keys("1713863882")
    driver.find_element("id", "password").send_keys("G4byfer*442")

    time.sleep(3)
    driver.find_element("id", "kc-login").click()
    time.sleep(10)  
    
    #//*[@id="mySidebar2"]/div[3]/div/button
    time.sleep(10)  
    print("MENU")
    fe=driver.find_element(By.XPATH, '//button[@title="Facturación Electrónica"]')
    fe.click()
    time.sleep(5)

    #//*[@id="consultaDocumentoForm:pgNat"]/li/a
#//*[@id="mySidebar"]/p-panelmenu/div/div[2]/div[2]/div/p-panelmenusub/ul/li/p-panelmenusub/ul/li[1]/a
#//*[@id="mySidebar"]/p-panelmenu/div/div[2]/div[2]/div/p-panelmenusub/ul/li/p-panelmenusub/ul/li[1]
    print("Comprobantes electronicos recibidos")
    cer=driver.find_element(By.XPATH, '//*[@id="mySidebar"]/p-panelmenu/div/div[2]/div[2]/div/p-panelmenusub/ul/li/p-panelmenusub/ul/li[1]')
    cer.click()
    time.sleep(10)
    #//*[@id="mySidebar"]/p-panelmenu/div/div[2]/div[2]/div/p-panelmenusub/ul/li/p-panelmenusub/ul/li[1]/a/span
    # link_consultas = wait.until(
    #     EC.element_to_be_clickable(
    #         (By.XPATH, '/*[@id="mySidebar"]/p-panelmenu/div/div[2]/div[2]/div/p-panelmenusub/ul/li/p-panelmenusub/ul/li[1]/a/span')
    #     )
    # )
    # link_consultas.click()

    #//*[@id="mySidebar"]/p-panelmenu/div/div[2]/div[2]/div/p-panelmenusub/ul/li/p-panelmenusub/ul/li[1]/a
    #//*[@id="mySidebar"]/p-panelmenu/div/div[2]/div[2]/div/p-panelmenusub/ul/li/p-panelmenusub/ul/li[1]/a
    #//*[@id="consultaDocumentoForm:pgNat"]/li/a
    time.sleep(10)
    print("SUBMENU")
    consultas = driver.find_element(By.XPATH, '//*[@id="consultaDocumentoForm:pgNat"]/li/a')
    consultas.click()

    time.sleep(10)
    print("Inicio Captcha")
    select_elem = driver.find_element(By.ID, "frmPrincipal:dia")
    dia_select = Select(select_elem)
    now = datetime.now()
    last_date=(now-timedelta(days=1)).day
    day_str=str(last_date)
    print('dia anterior: ', day_str)
    dia_select.select_by_visible_text(day_str)

    #//*[@id="frmPrincipal:btnBuscar"]
    print("Consultar")
    time.sleep(3)
    fe=driver.find_element(By.ID, "frmPrincipal:btnBuscar")
    fe.click()
    time.sleep(5)

#     <form id="formMessages" name="formMessages" method="post" action="/comprobantes-electronicos-internet/pages/consultas/recibidos/comprobantesRecibidos.jsf" enctype="application/x-www-form-urlencoded">
# <input type="hidden" name="formMessages" value="formMessages">
# <div id="formMessages:messages" class="ui-messages ui-widget"><div class="ui-messages-warn ui-corner-all"><a href="#" class="ui-messages-close" onclick="$(this).parent().slideUp();return false;"><span class="ui-icon ui-icon-close"></span></a><span class="ui-messages-warn-icon"></span><ul><li><span class="ui-messages-warn-summary">Captcha incorrecta</span></li></ul></div></div><input type="hidden" name="javax.faces.ViewState" id="javax.faces.ViewState" value="4572845646409019626:5216583341237387163" autocomplete="off">
# </form>
    #//*[@id="formMessages"]

    print("Seleccionado por texto visible")



    # Intento 1: click normal
    
    input("Presiona Enter para continuar...")  

except Exception as e:
    print("Error principal:", str(e))
    print("\nFixes rápidos:")
    print("- Borra %APPDATA%\\undetected_chromedriver")
    print("- Prueba version_main=143 o 145")
    print("- pip install --upgrade undetected-chromedriver selenium")
    sys.exit(1)

finally:
    if driver is not None:
        try:
            driver.quit()
        except OSError as ose:
            if ose.winerror == 6:
                print("OSError [WinError 6] ignorado (común y sin impacto)")
            else:
                print("Otro error al cerrar:", str(ose))
        except Exception as e_close:
            print("Error al cerrar:", str(e_close))

print("Script finalizado correctamente")