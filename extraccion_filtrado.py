import os
import cv2
import pytesseract
import shutil
import numpy as np
from PIL import Image




def filter_images():

    print("Filtrando imágenes con tablas...")

    # ==============================
    # CONFIGURAR TESSERACT
    # ==============================

    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

    # ==============================
    # CARPETAS
    # ==============================

    detalle_input = "imagenes_detalle"
    resumen_input = "imagenes_resumen"

    detalle_output = "detalle_filtrado"
    resumen_output = "resumen_filtrado"

    os.makedirs(detalle_output, exist_ok=True)
    os.makedirs(resumen_output, exist_ok=True)

    # ==============================
    # PREPROCESAMIENTO
    # ==============================

    def preprocess(img):

        img = np.array(img)

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        gray = cv2.resize(gray, None, fx=2, fy=2)

        

        thresh = cv2.threshold(
            gray,
            0,
            255,
            cv2.THRESH_BINARY + cv2.THRESH_OTSU
        )[1]

        return thresh


    # ==============================
    # OCR
    # ==============================

    def read_text(path):

        img = Image.open(path)

        processed = preprocess(img)

        text = pytesseract.image_to_string(
            processed,
            lang="spa",
            config="--oem 3 --psm 11"
        )

        return text.upper()


    # ==============================
    # PALABRAS CLAVE
    # ==============================

    detalle_keywords = [
    "MES",
    "NAVES",
    "CARGA",
    "TEU",
    "ALTO",
    "MENORES"
    ]

    resumen_keywords = [
    "MES",
    "ENE","FEB","MAR","ABR",
    "MAY","JUN","AGO",
    "SEP","OCT","NOV","DIC"
    ]


    # ==============================
    # FILTRAR DETALLE
    # ==============================

    print("\nFiltrando tablas DETALLE...")

    meses = [
    "ENE","FEB","MAR","ABR",
    "MAY","JUN","AGO",
    "SEP","OCT","NOV","DIC"
    ]

    header_words = [
    "MES","NAVES","CARGA","TEU",
    "ALTO","MENORES"
    ]

    for file in os.listdir(detalle_input):

        path = os.path.join(detalle_input, file)

        try:

            text = read_text(path)

            text = text.replace("\n"," ")

            # verificar encabezado
            header_count = sum(word in text for word in header_words)

            # verificar meses
            month_count = sum(m in text for m in meses)

            if header_count >= 4 and month_count >=1 :  #header_coun=4  month_count antes 8

                shutil.copy(path, os.path.join(detalle_output,file))

                print("TABLA DETECTADA:", file)

        except:

            print("Error leyendo:", file)


    # ==============================
    # FILTRAR RESUMEN
    # ==============================

    print("\nFiltrando tablas RESUMEN...")

    for file in os.listdir(resumen_input):

        path = os.path.join(resumen_input, file)

        try:

            text = read_text(path)

            if all(word in text for word in resumen_keywords):

                shutil.copy(path, os.path.join(resumen_output,file))

                print("COPIADA:", file)

        except:

            print("Error leyendo:", file)


    #print("\nFILTRADO TERMINADO")

    print("Filtrado terminado")