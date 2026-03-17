import sqlalchemy

def conexion_warehouse():

    username = "root"
    password = "123456789"
    hostname = "localhost"
    database = "WAREHOUSE"

    con = sqlalchemy.create_engine(
        f"mysql+mysqlconnector://{username}:{password}@{hostname}/{database}"
    )

    return con