# PEC 4 - Análisis Histórico de Partidos de LaLiga (1995-2025)

## Autora
Tatyana Silchenko

## Descripción
Proyecto desarrollado para la PEC 4 de Python.
Se analizan los resultados históricos de LaLiga entre las temporadas 1995-96 y 2025-26 mediante pandas, matplotlib y networkx.
## Estructura del proyecto

Activity_4/
├── src/
│   ├── data/
│   │   └── LaLiga_Matches.csv
│   ├── exercises/
│   │   ├── ex1.py
│   │   ├── ex2.py
│   │   ├── ex3.py
│   │   ├── ex4.py
│   │   ├── ex5.py
│   │   ├── ex6.py
│   │   ├── ex7.py
│   │   └── __init__.py
│   ├── img/
│   └── main.py
├── tests/
│   └── test_ex6.py
├── doc/
├── screenshots/
├── README.md
├── requirements.txt
└── LICENSE

## Instalación
Crear entorno virtual:
python -m venv .venv
Activar entorno:

Windows:
.venv\Scripts\activate
Linux:
source .venv/bin/activate
Instalar dependencias:
pip install -r requirements.txt

## Ejecución
Mostrar ayuda:
python src/main.py -h
Ejecutar todos los ejercicios:
python src/main.py -ex 7

## Linting
Instalar pylint:
pip install pylint

Ejecutar:
pylint src

## Generación de documentación

python -m pydoc -w src.exercises.ex1
python -m pydoc -w src.exercises.ex2
python -m pydoc -w src.exercises.ex3
python -m pydoc -w src.exercises.ex4
python -m pydoc -w src.exercises.ex5
python -m pydoc -w src.exercises.ex6
python -m pydoc -w src.exercises.ex7


## Screenshots
carpeta_Activity4_doc.PNG
carpeta_Activity4_screenshots.PNG
carpeta_Activity4_src_data.PNG
carpeta_Activity4_src_exercises.PNG
carpeta_Activity4_src_img.PNG
carpeta_Activity4_src.PNG
carpeta_Activity4_tests.PNG
carpeta_Activity4.PNG
screenshot_ejecución_de_proyecto.jpg
screenshot_pylint_9.68.PNG
screenshot_test_ex6.png

## Tests
python -m pytest tests/test_ex6.py -v

## GitHub
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin URL_REPOSITORIO
git push -u origin main

El proyecto subido en git personal

´https://github.com/Sity127001/Activity_4´

## Licencia

Este proyecto se distribuye bajo licencia MIT.
