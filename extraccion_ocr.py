import os
import re
import cv2
import pytesseract
import pandas as pd




def extract_tables():

    print("Extrayendo datos con OCR...")

    # ruta de tesseract
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

    folder = "detalle_filtrado"   #Aca antes era imagenes(original)


    # carpeta donde se guardarán los CSV
    output_folder = "csv_resultados"
    os.makedirs(output_folder, exist_ok=True)

    meses = [
    "Ene","Feb","Mar","Abr","May","Jun",
    "Jul","Ago","Sep","Oct","Nov","Dic"
    ]

    data = {}

    # -----------------------------
    # PREPROCESAR IMAGEN
    # -----------------------------

    def preprocess(path):

        img = cv2.imread(path)

        h, w = img.shape[:2]

        # recortar solo la zona central donde está la tabla
        top = int(h * 0.18)
        bottom = int(h * 0.90)

        table = img[top:bottom, 0:w]

        gray = cv2.cvtColor(table, cv2.COLOR_BGR2GRAY)

        gray = cv2.resize(gray, None, fx=2, fy=2)

        blur = cv2.GaussianBlur(gray,(5,5),0)

        thresh = cv2.threshold(
            blur,
            0,
            255,
            cv2.THRESH_BINARY + cv2.THRESH_OTSU
        )[1]

        return thresh


    # -----------------------------
    # OCR
    # -----------------------------

    def get_text(path):

        img = preprocess(path)

        text = pytesseract.image_to_string(
            img,
            lang="spa",
            config="--oem 3 --psm 6"
        )

        return text


    # -----------------------------
    # EXTRAER NUMEROS
    # -----------------------------

    def extract_numbers(line):

        nums = re.findall(r"\d[\d,]*", line)

        nums = [n.replace(",","") for n in nums]

        nums = [int(n) for n in nums]

        while len(nums) < 4:
            nums.append(0)

        return nums[:4]


    # -----------------------------
    # PROCESAR IMAGENES
    # -----------------------------

    for file in os.listdir(folder):

        if not file.lower().endswith(".png"):
            continue

        print("Procesando:",file)

        path = os.path.join(folder,file)

        text = get_text(path)

        lines = text.split("\n")

        # detectar año y puerto
        match = re.match(r"(\d{4})_([A-Z_-]+)_2", file)

        if not match:
            continue

        year = match.group(1)
        puerto = match.group(2)

        key = f"{year}_{puerto}"

        if key not in data:
            data[key] = []

        for line in lines:

            for mes in meses:

                if mes.lower() in line.lower():

                    nums = extract_numbers(line)

                    row = {
                        "Mes": mes,
                        "Alto_Bordo": nums[0],
                        "Menores": nums[1],
                        "Carga_TM": nums[2],
                        "TEU": nums[3],
                        "Puerto": puerto,
                        "Año": year
                    }

                    data[key].append(row)


    # -----------------------------
    # GUARDAR CSV
    # -----------------------------

    for key in data:

        df = pd.DataFrame(data[key])

        year, puerto = key.split("_", 1)

        filename = os.path.join(output_folder, f"{year}_{puerto}.csv")

        df.to_csv(filename,index=False)

        print("CSV creado:",filename)

    #print("Proceso terminado")

    print("CSV generados")