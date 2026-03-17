import os
import time
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from urllib.parse import urljoin
import pytesseract
import re



def extract_images():

    print("Iniciando descarga de imágenes...")

    # ==============================
    # CONFIGURAR TESSERACT
    # ==============================
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    # ==============================
    # LINKS (usa los que ya tienes)
    # ==============================
    links = {
    2013:[
    "https://www.enapu.com.pe/tp-chimbote/",
    "https://www.enapu.com.pe/tp-huacho/",
    "https://www.enapu.com.pe/tp-ilo/",
    "https://www.enapu.com.pe/tp-iquitos/",
    "https://www.enapu.com.pe/tp-maldonado/",
    "https://www.enapu.com.pe/tp-salaverry/",
    "https://www.enapu.com.pe/tp-san-martin/",
    "https://www.enapu.com.pe/tp-supe/",
    "https://www.enapu.com.pe/tp-yurimaguas/",
    "https://www.enapu.com.pe/masp-arica-2/"
    ],

    2014:[
    "https://www.enapu.com.pe/tp-huacho-3/",
    "https://www.enapu.com.pe/tp-huacho-2014/",
    "https://www.enapu.com.pe/tp-salaverry-2014/",
    "https://www.enapu.com.pe/tp-iquitos-2014/",
    "https://www.enapu.com.pe/tp-ilo-2014/",
    "https://www.enapu.com.pe/tp-maldonado-2014/",
    "https://www.enapu.com.pe/tp-san-martin-2014/",
    "https://www.enapu.com.pe/tp-supe-2014/",
    "https://www.enapu.com.pe/tp-yurimaguas-2014/"
    ],

    2015:[
    "https://www.enapu.com.pe/tp-chicama-2015/",
    "https://www.enapu.com.pe/tp-huacho-2015/",
    "https://www.enapu.com.pe/tp-iquitos-2015/",
    "https://www.enapu.com.pe/tp-ilo-2015/",
    "https://www.enapu.com.pe/tp-maldonado-2015/",
    "https://www.enapu.com.pe/tp-salaverry-2015/",
    "https://www.enapu.com.pe/tp-supe-2015/",
    "https://www.enapu.com.pe/tp-yurimaguas-2015/",
    "https://www.enapu.com.pe/masp-arica-2015/"
    ],

    2016:[
    "https://www.enapu.com.pe/tp-huacho-2016/",
    "https://www.enapu.com.pe/tp-iquitos-2016/",
    "https://www.enapu.com.pe/tp-ilo-2016/",
    "https://www.enapu.com.pe/tp-salaverry-2016/",
    "https://www.enapu.com.pe/tp-chicama-2016/",
    "https://www.enapu.com.pe/tp-supe-2016/",
    "https://www.enapu.com.pe/tp-yurimaguas-2016/",
    "https://www.enapu.com.pe/tp-maldonado-2016/",
    "https://www.enapu.com.pe/masp-arica-2016/"
    ],

    2017:[
    "https://www.enapu.com.pe/tp-iquitos-2017/",
    "https://www.enapu.com.pe/tp-ilo-2017/",
    "https://www.enapu.com.pe/tp-salaverry-2017/",
    "https://www.enapu.com.pe/tp-supe-2017/",
    "https://www.enapu.com.pe/masp-arica-2017/",
    "https://www.enapu.com.pe/tp-chicama-2017/",
    "https://www.enapu.com.pe/tp-yurimaguas-2017/",
    "https://www.enapu.com.pe/tp-maldonado-2017/",
    "https://www.enapu.com.pe/tp-huacho-2017/",
    "https://www.enapu.com.pe/resumen-2017/"
    ],

    2018:[
    "https://www.enapu.com.pe/tp-salaverry-2018/",
    "https://www.enapu.com.pe/tp-ilo-2018/",
    "https://www.enapu.com.pe/tp-iquitos-2018/",
    "https://www.enapu.com.pe/tp-supe-2018/",
    "https://www.enapu.com.pe/tp-chicama-2018/",
    "https://www.enapu.com.pe/tp-yurimaguas-2018/",
    "https://www.enapu.com.pe/masp-arica-2018/",
    "https://www.enapu.com.pe/tp-pto-maldonado-2018/",
    "https://www.enapu.com.pe/tp-huacho-2018/",
    "https://www.enapu.com.pe/resumen-2018/"
    ],

    2019:[
    "https://www.enapu.com.pe/tp-iquitos-2019/",
    "https://www.enapu.com.pe/tp-ilo-2019/",
    "https://www.enapu.com.pe/masp-arica-2019/",
    "https://www.enapu.com.pe/tp-yurimaguas-2019/",
    "https://www.enapu.com.pe/tp-puerto-maldonado-2019/",
    "https://www.enapu.com.pe/tp-huacho-2019/",
    "https://www.enapu.com.pe/tp-supe-2019/",
    "https://www.enapu.com.pe/tp-chicama-2019/",
    "https://www.enapu.com.pe/resumen-2019/"
    ],

    2020:[
    "https://www.enapu.com.pe/tp-iquitos-2020/",
    "https://www.enapu.com.pe/tp-chicama-2020/",
    "https://www.enapu.com.pe/tp-supe-2020/",
    "https://www.enapu.com.pe/tp-huacho-2022/",
    "https://www.enapu.com.pe/tp-puerto-maldonado-2020/",
    "https://www.enapu.com.pe/masp-arica-2020/",
    "https://www.enapu.com.pe/tp-yurimaguas-2020/",
    "https://www.enapu.com.pe/tp-ilo-2020/",
    "https://www.enapu.com.pe/resumen-2020/"
    ],

    2021:[
    "https://www.enapu.com.pe/tp-chicama-2021/",
    "https://www.enapu.com.pe/tp-puerto-maldonado-2021/",
    "https://www.enapu.com.pe/tp-supe-2021/",
    "https://www.enapu.com.pe/tp-huacho-2/",
    "https://www.enapu.com.pe/masp-arica-3/",
    "https://www.enapu.com.pe/tp-yurimaguas-2/",
    "https://www.enapu.com.pe/tp-iquitos-2/",
    "https://www.enapu.com.pe/tp-ilo-2/",
    "https://www.enapu.com.pe/resumen-2/"
    ],

    2022:[
    "https://www.enapu.com.pe/tp-puerto-maldonado-2022/",
    "https://www.enapu.com.pe/tp-supe-2022/",
    "https://www.enapu.com.pe/tp-huacho-2022-2/",
    "https://www.enapu.com.pe/masp-arica-2022/",
    "https://www.enapu.com.pe/tp-yurimaguas-2022/",
    "https://www.enapu.com.pe/tp-iquitos-2022/",
    "https://www.enapu.com.pe/tp-ilo-2022/",
    "https://www.enapu.com.pe/resumen-2022/"
    ],

    2023:[
    "https://www.enapu.com.pe/tp-supe-2023/",
    "https://www.enapu.com.pe/tp-huacho-2023/",
    "https://www.enapu.com.pe/masp-arica-2023/",
    "https://www.enapu.com.pe/tp-yurimaguas-2023/",
    "https://www.enapu.com.pe/tp-iquitos-2023/",
    "https://www.enapu.com.pe/tp-ilo-2023/",
    "https://www.enapu.com.pe/resumen-2023/"
    ],

    2024:[
    "https://www.enapu.com.pe/tp-supe-2024/",
    "https://www.enapu.com.pe/tp-huacho-2024/",
    "https://www.enapu.com.pe/masp-arica-2024/",
    "https://www.enapu.com.pe/tp-yurimaguas-2024/",
    "https://www.enapu.com.pe/tp-iquitos-2024/",
    "https://www.enapu.com.pe/tp-ilo-2024/",
    "https://www.enapu.com.pe/resumen-2024/"
    ],

    2025:[
    "https://www.enapu.com.pe/tp-supe-2025/",
    "https://www.enapu.com.pe/tp-huacho-2025/",
    "https://www.enapu.com.pe/masp-arica-2025/",
    "https://www.enapu.com.pe/tp-yurimaguas-2025/",
    "https://www.enapu.com.pe/tp-iquitos-2025/",
    "https://www.enapu.com.pe/tp-ilo-2025/",
    "https://www.enapu.com.pe/resumen-2025/"
    ],

    2026:[
    "https://www.enapu.com.pe/tp-supe-2026/",
    "https://www.enapu.com.pe/tp-huacho-2026/",
    "https://www.enapu.com.pe/masp-arica-2026/",
    "https://www.enapu.com.pe/tp-yurimaguas-2026/",
    "https://www.enapu.com.pe/tp-iquitos-2026/",
    "https://www.enapu.com.pe/tp-ilo-2026/",
    "https://www.enapu.com.pe/resumen-2026/"
    ]

    }

    # ==============================
    # SELENIUM
    # ==============================

    driver = webdriver.Chrome()

    headers = {"User-Agent": "Mozilla/5.0"}

    # ==============================
    # CARPETAS
    # ==============================
    os.makedirs("imagenes_detalle", exist_ok=True)
    os.makedirs("imagenes_resumen", exist_ok=True)

    # ==============================
    # SCRAPER
    # ==============================

    for year in links:

        for url in links[year]:

            print("\nVisitando:", url)

            driver.get(url)

            time.sleep(6)

            imgs = driver.find_elements(By.TAG_NAME, "img")

            if "resumen" in url:
                folder = "imagenes_resumen"
            else:
                folder = "imagenes_detalle"

            for i, img in enumerate(imgs):

                src = img.get_attribute("src")

                if not src:
                    continue

                src = urljoin(url, src)

                if not src.lower().endswith((".png",".jpg",".jpeg",".webp")):
                    continue

                try:

                    r = requests.get(src, headers=headers, timeout=15)

                    # obtener nombre del puerto desde la url
                    slug = url.split("/")[-2].lower()

                    # quitar prefijos
                    slug = slug.replace("tp-","").replace("masp-","")

                    # separar partes
                    parts = slug.split("-")

                    # si el último elemento es número lo quitamos
                    if parts[-1].isdigit():
                        parts = parts[:-1]

                    puerto = "_".join(parts).upper()

                    # asegurar formato correcto
                    puerto = puerto.replace("-", "_")
                    puerto = re.sub(r"_+", "_", puerto)   # evita dobles _

                    # nombre de archivo según tipo
                    if folder == "imagenes_resumen":
                        filename = f"{year}_RESUMEN_{i}.png"
                    else:
                        filename = f"{year}_{puerto}_{i}.png"

                    path = os.path.join(folder, filename)

                    with open(path, "wb") as f:
                        f.write(r.content)

                    print("Imagen guardada:", path)

                except Exception as e:

                    print("Error:", e)

    driver.quit()


    #print("\nDESCARGA COMPLETA")

    print("Descarga de imágenes terminada")