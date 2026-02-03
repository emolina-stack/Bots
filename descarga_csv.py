import csv
import time

def guardar_como_csv(
    datos,
    prefijo_nombre,
    delimiter='\t',
    encoding='utf-8',
    quoting=csv.QUOTE_NONE,
    escapechar='\\'
):
    if not datos:
        print("No se encontraron datos para guardar.")
        return

    #timestamp = time.strftime('%Y%m%d_%H%M')
    filename = f"{prefijo_nombre}.csv"

    with open(filename, 'w', newline='', encoding=encoding) as f:
        if not datos:  # doble chequeo por seguridad
            return
        fieldnames = datos[0].keys()
        writer = csv.DictWriter(
            f,
            fieldnames=fieldnames,
            delimiter=delimiter,
            quoting=quoting,
            escapechar=escapechar
        )
        writer.writeheader()
        writer.writerows(datos)
        print(f"✅ Archivo guardado: {filename} ({len(datos)} filas)")