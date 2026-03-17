from prefect import flow

from extraccion_web import extract_images
from extraccion_filtrado import filter_images
from extraccion_ocr import extract_tables
from extraccion import extract_csv

from transformacion import transform
from carga import carga


@flow
def proceso_etl():

    # 1️⃣ Descargar imágenes
    extract_images()

    # 2️⃣ Filtrar imágenes con tablas
    filter_images()

    # 3️⃣ OCR → generar CSV
    extract_tables()

    # 4️⃣ Leer CSV
    df = extract_csv()

    # 5️⃣ Transformación
    df_clean = transform(df)

    # 6️⃣ Carga
    carga(df_clean)


if __name__ == "__main__":
    proceso_etl()