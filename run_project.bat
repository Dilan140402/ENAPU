@echo off

echo =============================
echo CREANDO ENTORNO VIRTUAL
echo =============================

python -m venv venv

echo =============================
echo ACTIVANDO ENTORNO
echo =============================

call venv\Scripts\activate

echo =============================
echo ACTUALIZANDO PIP
echo =============================

python -m pip install --upgrade pip

echo =============================
echo INSTALANDO DEPENDENCIAS
echo =============================

pip install -r requirements.txt

echo =============================
echo CREANDO BASE DE DATOS MYSQL
echo =============================

mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS WAREHOUSE;"

echo =============================
echo CREANDO TABLAS
echo =============================

mysql -u root -p WAREHOUSE -e "
CREATE TABLE IF NOT EXISTS PUERTO (
ID_PUERTO INT PRIMARY KEY AUTO_INCREMENT,
NOMBRE_PUERTO VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS DETALLE_CARGA (
ID INT PRIMARY KEY AUTO_INCREMENT,
MES VARCHAR(10),
ALTO INT,
MENORES INT,
CARGA_TM INT,
TEU INT,
ANIO INT,
ID_PUERTO INT,
FOREIGN KEY (ID_PUERTO) REFERENCES PUERTO(ID_PUERTO)
);
"

echo =============================
echo EJECUTANDO ETL
echo =============================

python flow_etl.py

echo =============================
echo PROCESO TERMINADO
echo =============================

pause