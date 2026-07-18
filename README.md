# Limpieza y Transformación de Datos de Estudiantes

## Descripción

Este proyecto desarrolla un proceso de limpieza y transformación de un conjunto de datos de estudiantes utilizando Python y la biblioteca Pandas.

El proceso incluye la carga del archivo CSV, la transformación de variables, el tratamiento de valores faltantes, la creación de nuevas variables, la validación del conjunto de datos y la exportación del resultado a un nuevo archivo CSV.

---

## Objetivo

Desarrollar un flujo de procesamiento de datos que permita obtener un conjunto de datos limpio y preparado para futuros análisis.

---

## Estructura del proyecto

```text
LAB_2/
│
├── data/
│   ├── alumnos.csv
│   └── alumnos_clean.csv
│
├── notebooks/
│   └── est_pr.ipynb
│
├── src/
│   └── est_clean.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## Funcionalidades implementadas

El proyecto realiza las siguientes tareas:

- Carga del conjunto de datos.
- Conversión de variables al tipo de dato adecuado.
- Tratamiento de valores faltantes.
- Eliminación de registros incompletos cuando es necesario.
- Creación de nuevas variables mediante operaciones vectorizadas.
- Identificación de estudiantes con alto rendimiento.
- Generación de un resumen estadístico por nivel de asistencia.
- Identificación de estudiantes con posible riesgo académico.
- Validación del conjunto de datos.
- Exportación del conjunto de datos limpio a un archivo CSV.

---

## Requisitos

El proyecto utiliza las siguientes bibliotecas:

```text
numpy==2.5.1
pandas==3.0.3
```

---

## Instalación

Crear un entorno virtual:

```bash
python -m venv .venv
```

Activar el entorno virtual (Windows):

```bash
.venv\Scripts\activate
```

Instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

---

## Ejecución

Desde la carpeta principal del proyecto ejecutar:

```bash
python src/est_clean.py
```

---

## Salida

El programa genera el archivo:

```text
data/alumnos_clean.csv
```

que contiene el conjunto de datos limpio y transformado.

---

## Tecnologías utilizadas

- Python
- Pandas
- NumPy
- Git
- GitHub

---

## Autor

Andrés Parada Hernández