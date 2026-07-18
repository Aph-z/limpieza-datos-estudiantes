import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import logging

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "alumnos.csv"
OUTPUT_FILE = BASE_DIR / "data" / "alumnos_clean.csv"

logging.basicConfig(level=logging.INFO,format="%(asctime)s - %(levelname)s - %(message)s")

logger = logging.getLogger(__name__)

def load_dataset(file_path):
    """
    Carga el DataSet desde un archivo CSV.

    Parámetros:
        file_path (str o Path): Ruta del archivo CSV.

    Retorna:
        pandas.DataFrame: DataFrame cargado.
    """
    return pd.read_csv(file_path)

def transform_variables(df):
    """
    Transforma las variables del DataFrame a los tipos de datos adecuados.

    Parámetros:
        df (pandas.DataFrame): DataFrame original.

    Retorna:
        pandas.DataFrame: DataFrame con las variables transformadas.
    """

    df = df.copy()

    df["horas_estudio"] = pd.to_numeric(df["horas_estudio"], errors = "coerce")

    df["asistencia"] = pd.Categorical(df["asistencia"],categories = ["baja", "media", "alta"],ordered = True)

    return df

def handle_missing_values(df):
    """
    Imputa los valores nulos de horas_estudio con la mediana
    y elimina las filas con calificacion nula.

    Parámetros:
        df (pandas.DataFrame): DataFrame con valores nulos.

    Retorna:
        pandas.DataFrame: DataFrame sin valores nulos relevantes.
    """
    df = df.copy()

    mediana_horas = df["horas_estudio"].median()

    df["horas_estudio"] = (df["horas_estudio"].fillna(mediana_horas))

    df = df.dropna(subset=["calificacion"])

    return df

def riesgo_desercion(horas, calificacion):
    """
    Determina si un estudiante presenta riesgo de deserción.

    Parámetros:
        horas (float): Número de horas de estudio.
        calificacion (float): Calificación del estudiante.

    Retorna:
        bool: True si existe riesgo de deserción;
              False en caso contrario.
    """
    return (horas < 5) or (calificacion < 60)

def create_features(df):
    """
    Realiza operaciones vectorizadas y crea nuevas variables.

    Parámetros:
        df (pandas.DataFrame): DataFrame limpio.

    Retorna:
        pandas.DataFrame: DataFrame con las nuevas variables.
    """
    df = df.copy()

    df["horas_estudio"] = df["horas_estudio"] + 1

    df["rendimiento"] = (df["calificacion"] / (df["horas_estudio"] + 1))

    df["riesgo"] = df.apply(lambda fila: riesgo_desercion(fila["horas_estudio"],fila["calificacion"]),axis = 1)

    return df

def create_sample(df, sample_size=20, seed=42):
    """
    Obtiene una muestra aleatoria reproducible del DataFrame.

    Parámetros:
        df (pandas.DataFrame): DataFrame del cual se obtiene la muestra.
        sample_size (int): Número de filas de la muestra.
        seed (int): Semilla utilizada para reproducir el resultado.

    Retorna:
        pandas.DataFrame: Muestra aleatoria del DataFrame.
    """
    if sample_size > len(df):raise ValueError("El tamaño de la muestra no puede superar " "el número de filas del DataFrame.")

    np.random.seed(seed)

    return df.sample(n=sample_size,random_state=seed)

def validate_dataset(df):
    """
    Valida que el DataFrame limpio cumpla con las condiciones esperadas.

    Parámetros:
        df (pandas.DataFrame): DataFrame procesado.

    Retorna:
        bool: True si el DataFrame supera las validaciones.

    Excepciones:
        ValueError: Si el DataFrame está vacío, faltan columnas
                    o existen valores nulos relevantes.
    """
    columnas_requeridas = {"id","horas_estudio","asistencia","calificacion","rendimiento","riesgo"}

    if df.empty:
        raise ValueError("El DataFrame está vacío.")

    columnas_faltantes = columnas_requeridas - set(df.columns)

    if columnas_faltantes:
        raise ValueError(f"Faltan columnas requeridas: {columnas_faltantes}")

    columnas_sin_nulos = ["horas_estudio","asistencia","calificacion"]

    if df[columnas_sin_nulos].isna().any().any():
        raise ValueError("Existen valores nulos en columnas relevantes.")

    return True

def save_dataset(df, file_path):
    """
    Guarda el DataFrame limpio en un archivo CSV.

    Parámetros:
        df (pandas.DataFrame): DataFrame que se desea guardar.
        file_path (str o Path): Ruta del archivo de salida.
    """
    df.to_csv(file_path,index=False)

def main():
    """
    Ejecuta el proceso completo de carga, limpieza,
    validación y almacenamiento del DataSet.
    """
    try:
        logger.info("Iniciando proceso de limpieza.")

        df_est = load_dataset(INPUT_FILE)

        logger.info(
            "Datos cargados correctamente: %s filas y %s columnas.",df_est.shape[0],df_est.shape[1])

        df_est = transform_variables(df_est)
        df_est = handle_missing_values(df_est)
        df_est = create_features(df_est)

        validate_dataset(df_est)

        save_dataset(df_est, OUTPUT_FILE)

        logger.info("Proceso completado correctamente.")

    except Exception:
        logger.exception("Ocurrió un error inesperado.")


if __name__ == "__main__":
    main()