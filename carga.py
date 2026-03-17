from db_credenciales import conexion_warehouse
import pandas as pd

def carga(df):

    con = conexion_warehouse()

    print("Cargando datos...")

    # --------------------
    # Cargar puertos
    # --------------------

    puertos = df["Puerto"].drop_duplicates()

    puertos_df = pd.DataFrame({
        "NOMBRE_PUERTO": puertos
    })

    puertos_df.to_sql(
        con=con,
        name="PUERTO",
        if_exists="append",
        index=False
    )

    # --------------------
    # obtener ids
    # --------------------

    puerto_db = pd.read_sql("SELECT * FROM PUERTO", con)

    df = df.merge(
        puerto_db,
        left_on="Puerto",
        right_on="NOMBRE_PUERTO"
    )

    # --------------------
    # preparar detalle
    # --------------------

    detalle = df[[
        "Mes",
        "Alto_Bordo",
        "Menores",
        "Carga_TM",
        "TEU",
        "Año",
        "ID_PUERTO"
    ]]

    detalle = detalle.rename(columns={
        "Alto_Bordo":"ALTO",
        "Menores":"MENORES",
        "Carga_TM":"CARGA_TM",
        "TEU":"TEU",
        "Año":"ANIO"
    })

    detalle.to_sql(
        con=con,
        name="DETALLE_CARGA",
        if_exists="append",
        index=False
    )

    print("Carga completada")