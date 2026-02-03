from camoufox.sync_api import Camoufox
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from subir_anulaciones import subir_anulaciones_files
import cv2
import numpy as np
import time
import random
from descarga_csv import guardar_como_csv

datos_anulados_emitidos = []
datos_anulados_recibidos = []
with Camoufox(window=(1366, 768), headless=True) as browser:  # headless=True si no quieres verlo
    page = browser.new_page()
    
    page.goto("https://srienlinea.sri.gob.ec/auth/realms/Internet/protocol/openid-connect/auth?client_id=app-sri-claves-angular&redirect_uri=https%3A%2F%2Fsrienlinea.sri.gob.ec%2Fsri-en-linea%2F%2Fcontribuyente%2Fperfil&state=04b7b077-e0ef-489f-81df-fa7e8b371002&nonce=79d20507-d1a2-4f75-843b-0f0f48e13c3a&response_mode=fragment&response_type=code&scope=openid")
    page.wait_for_timeout(5000)  # 3 segundos para que veas el resultado
    
    page.mouse.move(1115, 260, steps=20)
    ruc="1792602688001"
    page.type("#usuario", ruc, delay=400)
    print('INGRESO DE RUC: ', ruc)

    page.keyboard.press("Tab")
    cedula="1713863882"
    page.type("#ciAdicional", cedula, delay=400)
    print('INGRESO DE CEDULA: ', cedula)

    page.keyboard.press("Tab")
    page.type("#password", "G4byfer*442", delay=400)
    print('INGRESO DE CONTRASEÑA: ********')
    page.keyboard.press("Enter")

    page.wait_for_timeout(7000)
    # Opcional: visita lo que quieras scrapear
    page.mouse.move(150, 150, steps=10)


    # 1. Tomar una captura de pantalla de la página actual
    screenshot_bytes = page.screenshot()
    nparr = np.frombuffer(screenshot_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    # Carga la imagen de la plantilla que quieres encontrar
    #C:\temp\Navegador
    template = cv2.imread(r'C:\\temp\\Navegador\\facturacionElectronica.png', cv2.IMREAD_GRAYSCALE)
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Buscar la plantilla en la captura
    res = cv2.matchTemplate(gray_img, template, cv2.TM_CCOEFF_NORMED)
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)
    page.wait_for_timeout(5000)
    if max_val > 0.8: # confianza del 80%
    # 3. Calcular las coordenadas del centro del icono
        ancho, alto = template.shape[::-1]
        x_center = max_loc[0] + ancho // 2
        y_center = max_loc[1] + alto // 2
        
        # Mover y hacer clic en las coordenadas exactas con Camoufox
        page.mouse.click(x_center, y_center)
        print(f"Clic exitoso en las coordenadas: ({x_center}, {y_center})")
        page.wait_for_timeout(10000)

        # Navegar por el menú después de hacer clic en el icono
        page.get_by_role("link", name="Anulación", exact=True).click()
        page.wait_for_timeout(5000)

        page.get_by_role("link", name="Consulta comprobantes anulados", exact=True).click()
        page.wait_for_timeout(15000)

        page.get_by_role("button", name="Consultar", exact=True).click()
        page.wait_for_timeout(15000)

        # Esperar a que la tabla de resultados se cargue
        page.wait_for_selector("#frmPrincipal\\:tablaAnuladosEmitidos", timeout=5000)
        time.sleep(random.uniform(1.5, 3.5))

        #   DATOS COMPROBNATES ANULADOS EMITIDOS
        pagina = 1
        max_paginas = 20
        while pagina <= max_paginas:
            print(f"Extrayendo página {pagina}...")

            # Esperamos filas visibles
            filas = page.locator("#frmPrincipal\\:tablaAnuladosEmitidos\\:tb tr.rf-dt-r").all()

            for fila in filas:
                celdas = fila.locator("td.rf-dt-c").all_inner_texts()
                if len(celdas) >= 5:
                    datos_anulados_emitidos.append({
                        "Identificacion": celdas[0].strip(),
                        "Razon_Social": celdas[1].strip(),
                        "Tipo_Comprobante": celdas[2].strip(),
                        "Serie": celdas[3].strip(),
                        "Clave_Acceso": celdas[4].strip()
                    })
            #pagina += 1
            # Intentamos ir a la siguiente página
            try:
                next_selector = "#frmPrincipal\\:tablaAnuladosEmitidos\\:j_idt49_ds_next"
                next_button = page.locator(next_selector)

                # Verificamos si está deshabilitado
                clases = next_button.get_attribute("class") or ""

                if "rf-ds-dis" in clases:
                    print("No hay más páginas (botón siguiente deshabilitado).")
                    print("Descarga de CSV de anulados emitidos")
                    guardar_como_csv(datos_anulados_emitidos, "anulados_emitidos")
                    break

                # Click humano con espera si esta habilitado hacemos click
                try:
                    next_button.click(delay=random.randint(100, 300))  # simula presión humana
                except Exception as e:
                    print(f"Error al hacer click en siguiente: {e}")
                    break
                # Esperamos a que la página siguiente se cargue datos AJAX
                try:
                    page.wait_for_function(
                        """(expected) => {
                            const active = document.querySelector('.rf-ds-nmb-btn.rf-ds-act');
                            return active && parseInt(active.textContent.trim()) === expected;
                        }""",
                        arg=pagina + 1,
                        timeout=25000   
                    )  # Espera que aparezca el número de la página siguiente como activo
                    print(f"→ Página {pagina + 1} cargada correctamente")

                except PlaywrightTimeoutError:
                    try:
                        # Alternativa: esperar network idle o cambio en filas
                        page.wait_for_load_state("networkidle", timeout=20000)
                        page.wait_for_timeout(2000)  # extra por si acaso
                        print('A la espera de carga de tablas') 
                    except :
                        print("Timeout esperando que la siguiente página cargue.")
                        break
                pagina += 1
            except Exception as e:
                print(f"Error al intentar pasar a la siguiente página: {e}")
                break
        
        #   DATOS COMPROBNATES ANULADOS RECIBIDOS
        pagina_recibidos = 1
        max_paginas_recibidos = 50
        while pagina_recibidos <= max_paginas_recibidos:
            print(f"Extrayendo página {pagina_recibidos} de recibidos...")

            # Esperamos filas visibles
            filas_recibidos = page.locator("#frmPrincipal\\:tablaAnuladosRecibidos\\:tb tr.rf-dt-r").all()
            #frmPrincipal:tablaAnuladosRecibidos

            for fila in filas_recibidos:
                celdas = fila.locator("td.rf-dt-c").all_inner_texts()
                if len(celdas) >= 5:
                    datos_anulados_recibidos.append({
                        "Ruc": celdas[0].strip(),
                        "Razon_Social": celdas[1].strip(),
                        "Tipo_Comprobante": celdas[2].strip(),
                        "Serie": celdas[3].strip(),
                        "Clave_Acceso": celdas[4].strip()
                    })
            #pagina_recibidos += 1
            # Intentamos ir a la siguiente página
            try:
                page.wait_for_timeout(2000) 
                next_selector_recibidos = "#frmPrincipal\\:tablaAnuladosRecibidos\\:j_idt68_ds_next"
                #frmPrincipal:tablaAnuladosRecibidos:j_idt68_ds_next
                next_button_recibidos = page.locator(next_selector_recibidos)

                # Verificamos si está deshabilitado
                clases = next_button_recibidos.get_attribute("class") or ""

                if "rf-ds-dis" in clases:
                    print("No hay más páginas de recibidos (botón siguiente deshabilitado).")
                    print("Descarga de CSV de anulados recibidos")
                    guardar_como_csv(datos_anulados_recibidos, "anulados_recibidos")
                    break

                # Click humano con espera si esta habilitado hacemos click
                try:
                    next_button_recibidos.click(delay=random.randint(100, 300))  # simula presión humana
                except Exception as e:
                    print(f"Error al hacer click en siguiente de recibidos: {e}")
                    break
                # Esperamos a que la página siguiente se cargue datos AJAX
                try:
                    page.wait_for_function(
                        """(expected) => {
                            const active = document.querySelector('.rf-ds-nmb-btn.rf-ds-act');
                            return active && parseInt(active.textContent.trim()) === expected;
                        }""",
                        arg=pagina_recibidos + 1,
                        timeout=50000   
                    )  # Espera que aparezca el número de la página siguiente como activo
                    print(f"→ Página {pagina_recibidos + 1} de recibidos")
                except PlaywrightTimeoutError:
                    try:
                        # Alternativa: esperar network idle o cambio en filas
                        page.wait_for_load_state("networkidle", timeout=20000)
                        page.wait_for_timeout(3000)  # extra por si acaso
                        print('A la espera de carga de tablas') 
                    except :
                        print("Timeout esperando que la siguiente página cargue.")
                        break
                pagina_recibidos += 1
            except Exception as e:
                print(f"Error al intentar pasar a la siguiente página: {e}")
                break
        
        print(f"Total de comprobantes anulados emitidos: {len(datos_anulados_emitidos)}")
        print(f"Total de comprobantes anulados recibidos: {len(datos_anulados_recibidos)}")
    else:
        print("No se encontró el icono en la pantalla.")

#input("Presiona ENTER para cerrar el navegador...")
print("***************************************")
subir_anulaciones_files()
print("Proceso finalizado.")