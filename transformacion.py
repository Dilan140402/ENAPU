import pandas as pd

def transform(df):

    print("Iniciando transformación")

    # eliminar filas completamente vacías
    df = df.dropna(how="all")

    # asegurar tipos numéricos
    cols = ["Alto_Bordo","Menores","Carga_TM","TEU"]

    for c in cols:
        df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0)

    # crear columna auxiliar con suma de actividad
    df["actividad"] = (
        df["Alto_Bordo"] +
        df["Menores"] +
        df["Carga_TM"] +
        df["TEU"]
    )

    # ordenar para que la fila con más actividad quede primero
    df = df.sort_values(
        by="actividad",
        ascending=False
    )

    # eliminar duplicados de MES por PUERTO y AÑO
    df = df.drop_duplicates(
        subset=["Puerto","Año","Mes"],
        keep="first"
    )

    # eliminar columna auxiliar
    df = df.drop(columns=["actividad"])

    print("Transformación finalizada")

    return df